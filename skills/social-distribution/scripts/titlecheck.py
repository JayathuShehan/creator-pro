#!/usr/bin/env python3
"""titlecheck.py - check a YouTube title and thumbnail text as one pairing before you publish.

Checks:
  length     over 60 characters gets cut in desktop search, over 40 on the mobile home feed
  front      the subject should land in the first 40 characters (the part mobile keeps)
  vague      hype words ("insane", "ultimate") where a number, name or date should be
  shouting   more than two ALL-CAPS words reads as spam
  specific   a number, a name or a date in the title
  thumb      thumbnail text: three words max, and it must not repeat the title's words

    python3 titlecheck.py --title "..." --thumb "AI RAN IT"
    python3 titlecheck.py titles.txt [--thumb "..."]    # one title per line, ranked best first
    python3 titlecheck.py --json titles.txt

A clean score means no known packaging mistake, not a guaranteed click. Stdlib only.
"""
import json, re, sys

DESKTOP, MOBILE = 60, 40
VAGUE = {"amazing", "incredible", "insane", "crazy", "huge", "massive", "ultimate", "best", "powerful",
         "epic", "shocking", "unbelievable", "mind-blowing", "secret", "secrets", "awesome", "game-changer",
         "everything", "stuff", "things", "literally"}
STOP = {"the", "a", "an", "of", "for", "to", "in", "on", "and", "or", "is", "are", "with", "your", "you",
        "my", "i", "it", "this", "that", "how", "what", "why", "at", "by", "from", "be", "if", "was"}
MONTHS = r"(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*"


def words(t):
    return re.findall(r"\d[\d,.]*\d|[a-z0-9']+", t.lower())


def check(title, thumb=None):
    t = title.strip(); n = len(t)
    issues, good, notes = [], [], []
    if n > DESKTOP:
        issues.append(("length", f"{n} chars - desktop search cuts at {DESKTOP}: \"{t[:DESKTOP].rstrip()}...\""))
    elif n > MOBILE:
        issues.append(("mobile", f"{n} chars - mobile feed shows about {MOBILE}: \"{t[:MOBILE].rstrip()}...\""))
    else:
        good.append(f"{n} chars - fits mobile and desktop")
    caps = [w for w in t.split() if len(re.sub(r"\W", "", w)) > 2 and w.isupper()]
    if len(caps) > 2:
        issues.append(("shouting", f"{len(caps)} ALL-CAPS words - two is the ceiling"))
    v = sorted({w for w in words(t) if w in VAGUE})
    if v:
        issues.append(("vague", f"{', '.join(v)} - swap for a number, a name or a date"))
    has_num = re.search(r"\d", t)
    has_date = re.search(r"\b" + MONTHS + r"\b", t.lower()) or re.search(r"\b(19|20)\d\d\b", t)
    rest = [w for w in t.split()[1:] if w.lower() not in STOP and w[:1].isalpha()]
    title_case = bool(rest) and sum(w[:1].isupper() for w in rest) / len(rest) > 0.6
    has_name = not title_case and any(w[:1].isupper() for w in rest)
    if has_num or has_date or has_name:
        good.append("has a number, name or date")
    elif title_case or t.split()[0].lower() not in STOP:
        notes.append("no number or date found - names can't be told apart from capitals here, check by eye")
    else:
        issues.append(("generic", "no number, name or date - specific beats big"))
    if n > MOBILE:
        head = set(words(t[:MOBILE])) - STOP
        if not head:
            issues.append(("front", "the first 40 chars are filler - move the subject to the front"))
    if thumb:
        tw = words(thumb)
        if len(tw) > 3:
            issues.append(("thumb-long", f"thumbnail has {len(tw)} words - three max, a fourth is unreadable at feed size"))
        shared = (set(words(t)) - STOP) & (set(tw) - STOP)
        if shared:
            issues.append(("thumb-repeat", f"thumbnail repeats the title ({', '.join(sorted(shared))}) - same promise, different words"))
        if len(tw) <= 3 and not shared:
            good.append("thumbnail adds new words")
    score = max(0, 100 - 15 * len(issues))
    return dict(title=t, thumb=thumb, chars=n, score=score, issues=issues, good=good, notes=notes)


def show(r):
    print(f"\n[{r['score']:3d}] {r['title']}" + (f"   | thumb: {r['thumb']}" if r["thumb"] else ""))
    for k, m in r["issues"]:
        print(f"   x {k:12s} {m}")
    for m in r["notes"]:
        print(f"   ? {m}")
    for m in r["good"]:
        print(f"   + {m}")


def main():
    a = sys.argv[1:]
    as_json = "--json" in a; a = [x for x in a if x != "--json"]
    thumb = a[a.index("--thumb") + 1] if "--thumb" in a else None
    if "--title" in a:
        rows = [check(a[a.index("--title") + 1], thumb)]
    elif a and not a[0].startswith("--"):
        rows = [check(l, thumb) for l in open(a[0], encoding="utf-8").read().splitlines() if l.strip()]
    else:
        print(__doc__); sys.exit(1)
    rows.sort(key=lambda r: -r["score"])
    if as_json:
        print(json.dumps(rows, indent=1)); return
    for r in rows:
        show(r)


if __name__ == "__main__":
    main()
