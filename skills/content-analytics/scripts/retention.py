#!/usr/bin/env python3
"""retention.py - read an audience-retention export and name the biggest leak.

    python3 retention.py retention.csv --duration 58
    python3 retention.py retention.csv --duration 600 --srt captions.srt   # says what was said at each drop
    python3 retention.py retention.csv --duration 58 --json

Input: a CSV with two numbers per row, position and % still watching (YouTube Studio: a video ->
Analytics -> Engagement -> audience retention -> download). Position can be seconds, percent of the
video (0-100) or a ratio (0-1); retention can be percent or a ratio. Header rows are skipped.
Pass --duration (seconds) whenever the position isn't in seconds, or times can't be named.

Four readings, because they are four different problems with four different fixes:
  OPENING LEAK  viewers lost at the start: the first 3 s for videos up to 3 min, the first 30 s for
                longer ones. Fix the first line and first frame (hook), never the edit.
  CLIFFS        single steep drops: a moment (a slow setup, a topic change with no signpost,
                an ad read). With --srt it prints the words spoken there.
  SLIDE         the steady bleed across the middle. A steady slide is pacing: cut, don't rewrite.
  BUMPS         places where the curve rises (rewatches). Those moments are hook material.

Stdlib only. Never touches the network.
"""
import csv, json, os, re, sys


def num(c):
    c = c.strip().replace("%", "").replace(",", "")
    try:
        return float(c)
    except ValueError:
        if re.fullmatch(r"\d+:\d{2}(:\d{2})?", c):          # 1:05 or 0:01:05
            p = [int(x) for x in c.split(":")]
            return float(p[-1] + 60 * p[-2] + (3600 * p[-3] if len(p) == 3 else 0))
        return None


def load(path):
    rows = []
    with open(path, newline="", encoding="utf-8-sig", errors="replace") as fh:
        for r in csv.reader(fh):
            v = [n for n in (num(c) for c in r) if n is not None]
            if len(v) >= 2:
                rows.append((v[0], v[1]))
    return sorted(rows)


def srt(path):
    out, txt = [], open(path, encoding="utf-8-sig", errors="replace").read()
    for blk in re.split(r"\n\s*\n", txt.strip()):
        m = re.search(r"(\d+):(\d+):(\d+)[,.](\d+)\s*-->\s*(\d+):(\d+):(\d+)[,.](\d+)", blk)
        if not m:
            continue
        g = [int(x) for x in m.groups()]
        s = g[0] * 3600 + g[1] * 60 + g[2] + g[3] / 1000
        e = g[4] * 3600 + g[5] * 60 + g[6] + g[7] / 1000
        line = " ".join(l.strip() for l in blk.split(m.group(0), 1)[1].splitlines() if l.strip())
        out.append((s, e, re.sub(r"<[^>]+>", "", line)))
    return out


def said(subs, t):
    near = [x for x in subs if x[0] - 1.0 <= t <= x[1] + 1.0]
    return " / ".join(x[2] for x in near[:2]) if near else None


def main():
    a = sys.argv[1:]
    as_json = "--json" in a
    dur = float(a[a.index("--duration") + 1]) if "--duration" in a else None
    subs_path = a[a.index("--srt") + 1] if "--srt" in a else None
    files = [x for i, x in enumerate(a) if not x.startswith("--") and (i == 0 or a[i - 1] not in ("--duration", "--srt"))]
    if not files or not os.path.exists(files[0]):
        print(__doc__); sys.exit(1)
    rows = load(files[0])
    if len(rows) < 8:
        print("need at least 8 numeric rows (position, % watching)"); sys.exit(1)
    xs, ys = [r[0] for r in rows], [r[1] for r in rows]
    if max(ys) <= 3:                       # ratio -> percent (retention can pass 1.0 with rewatches)
        ys = [y * 100 for y in ys]
    hi = max(xs)
    if "--unit" in a:
        unit = a[a.index("--unit") + 1]
    elif hi <= 1.01:
        unit = "ratio"
    elif dur and hi > dur * 1.05:
        unit = "percent"                   # positions run past the video's length, so they can't be seconds
    elif dur and abs(hi - dur) <= dur * 0.1:
        unit = "seconds"
    elif hi <= 100.5:
        unit = "percent"                   # most Studio exports; times need --duration
    else:
        unit = "seconds"
    if unit == "seconds":
        dur = dur or xs[-1]
    secs = [x * dur if unit == "ratio" else x / 100 * dur if unit == "percent" else x for x in xs] if dur else None

    def t_at(i):
        return round(secs[i], 1) if secs else None

    def rel(i):                            # position as 0-1 of the video
        return xs[i] if unit == "ratio" else xs[i] / 100 if unit == "percent" else xs[i] / dur

    start = ys[0] if ys[0] > 0 else 100.0
    short = dur is not None and dur <= 180
    win = 3.0 if short else 30.0
    if secs:
        inside = [ys[i] for i in range(len(ys)) if secs[i] <= win] or [ys[0]]
    else:
        inside = [ys[i] for i in range(len(ys)) if rel(i) <= 0.10] or [ys[0]]
    open_leak = max(0.0, start - min(inside))
    good, bad = (40, 55) if short else (25, 40)
    open_verdict = "healthy" if open_leak < good else "leaking" if open_leak < bad else "severe"

    steps = []
    for i in range(1, len(ys)):
        span = (rel(i) - rel(i - 1)) or 1e-6
        steps.append(((ys[i - 1] - ys[i]) / span, i, ys[i - 1] - ys[i]))
    body = [s for s in steps if rel(s[1]) > (win / dur if dur else 0.10)]
    slopes = sorted(s[0] for s in body) or [0]
    med = slopes[len(slopes) // 2]
    steep = [s for s in body if s[0] > max(4 * med, 1e-6) and s[2] > 0]
    groups = []                            # merge back-to-back steep steps into one cliff
    for s in steep:
        if groups and s[1] == groups[-1][-1][1] + 1:
            groups[-1].append(s)
        else:
            groups.append([s])
    def after_bump(i, drop):               # a fall back down right after a rewatch bump isn't a cliff
        rise = sum(-s[2] for s in steps if i - 6 <= s[1] < i and s[2] < 0)
        return rise >= drop * 0.5
    groups = [g for g in groups if len(g) <= 4]   # a long steep stretch is a slope, not a moment
    cliffs = [(sum(x[2] for x in g) / max(1e-6, rel(g[-1][1]) - rel(g[0][1] - 1)), g[0][1], sum(x[2] for x in g))
              for g in groups if not after_bump(g[0][1], sum(x[2] for x in g))]
    cliffs = sorted([c for c in cliffs if c[2] >= 2.5], key=lambda c: -c[2])[:3]
    mid = [s for s in body if 0.2 <= rel(s[1]) <= 0.8]
    slide10 = (sum(s[2] for s in mid) / ((rel(mid[-1][1]) - rel(mid[0][1] - 1)) or 1) / 10) if mid else 0.0
    bumps = sorted([s for s in body if s[2] <= -1.0], key=lambda s: s[2])[:3]
    subs = srt(subs_path) if subs_path and os.path.exists(subs_path) else []

    def pack(s):
        i = s[1]
        d = dict(at_s=t_at(i - 1), position=round(rel(i - 1) * 100, 1), change=round(-s[2], 1))
        if subs and secs:
            d["said"] = said(subs, secs[i - 1])
        return d

    # the single biggest leak decides the advice
    cands = [("opening", open_leak if open_verdict != "healthy" else 0)]
    if cliffs:
        cands.append(("cliff", cliffs[0][2] * 1.5))
    cands.append(("slide", slide10 * 3 if slide10 > 4 else 0))
    top = max(cands, key=lambda c: c[1])
    if top[1] == 0:
        advice = ("No big leak. The opening holds, there's no cliff and the middle is steady. If views are low "
                  "the problem is packaging (title, thumbnail, cover) or topic, not the video. See social-distribution.")
    elif top[0] == "opening":
        advice = (f"Fix the opening first: {open_leak:.0f} pts gone in the " + (f"first {win:.0f} s" if secs else "first 10% of the video") + ". Rewrite the first line and "
                  "first frame (hook-writing): topic in line 1, the visual already showing it, no intro.")
    elif top[0] == "cliff":
        c = pack(cliffs[0])
        advice = (f"Fix the cliff at {c['at_s']} s ({c['position']}% in, {-c['change']:.1f} pts lost)"
                  + (f", where you say: \"{c['said']}\"" if c.get("said") else "")
                  + ". Cut that moment or add a re-hook just before it (script-storytelling).")
    else:
        advice = (f"Fix the pacing: the middle bleeds {slide10:.1f} pts per 10% of the video. Cut pauses and "
                  "repeated points, and add a visual change every 2-4 s. Cut, don't rewrite.")

    out = dict(points=len(rows), unit=unit, duration_s=dur, start=round(start, 1), end=round(ys[-1], 1),
               opening=dict(window_s=win, lost=round(open_leak, 1), verdict=open_verdict),
               cliffs=[pack(c) for c in cliffs], slide_per_10pct=round(slide10, 2),
               bumps=[pack(b) for b in bumps], biggest_leak=top[0] if top[1] else None, advice=advice)
    if as_json:
        print(json.dumps(out, indent=1)); return
    print(f"\n  {len(rows)} points, position as {unit}" + (f", {dur:.0f} s video" if dur else " (pass --duration to name times)"))
    print(f"  start {start:.0f}%  ->  end {ys[-1]:.0f}%\n")
    span = f"first {win:.0f} s" if secs else "first 10% of the video"
    print(f"  OPENING LEAK  {open_leak:.1f} pts lost in the {span}   [{open_verdict}]")
    print("  CLIFFS")
    for c in out["cliffs"]:
        where = f"{c['at_s']} s" if c["at_s"] is not None else f"{c['position']}%"
        print(f"    {where:>8}  {c['change']:+.1f} pts" + (f"   \"{c['said']}\"" if c.get("said") else ""))
    if not cliffs:
        print("    none - the loss is gradual, not a moment")
    print(f"  SLIDE         {slide10:.1f} pts per 10% of the video across the middle")
    if bumps:
        print("  BUMPS (rewatched - reuse as hooks)")
        for b in out["bumps"]:
            where = f"{b['at_s']} s" if b["at_s"] is not None else f"{b['position']}%"
            print(f"    {where:>8}  {b['change']:+.1f} pts" + (f"   \"{b['said']}\"" if b.get("said") else ""))
    print(f"\n  BIGGEST LEAK  {advice}\n")


if __name__ == "__main__":
    main()
