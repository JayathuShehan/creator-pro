#!/usr/bin/env python3
"""runtime.py - estimate the spoken runtime of a labelled script.

Counts only spoken lines, so visual notes, headings and tables don't inflate the estimate.
A spoken line is one that starts with a speaker label:

    **NARRATOR:** text        NARRATOR: text        **NOVA:** text        HOOK: text

Lines in [brackets] (for example [VISUAL: ...] or [ON SCREEN: ...]) are ignored.

    python3 runtime.py script.md                # total words, minutes at 150 and 165 wpm
    python3 runtime.py script.md --wpm 140      # use your own measured pace
    python3 runtime.py script.md --sections     # per "## heading" breakdown

Measure your real pace once (words in a finished voice file / its minutes) and pass it with
--wpm. Add pauses for chapter cards and visual holds on top. Stdlib only.
"""
import re, sys

LABEL = re.compile(r"^\s*(\*\*)?([A-Z][A-Z0-9 /&'-]{1,30}):(\*\*)?\s+(.*)$")
SKIP_LABELS = {"ON SCREEN", "VISUAL", "NOTE", "SFX", "MUSIC", "B-ROLL", "TEXT", "CAPTION"}

def spoken(line):
    m = LABEL.match(line)
    if not m:
        return None
    label = m.group(2).strip()
    if label in SKIP_LABELS:
        return None
    text = re.sub(r"\[[^\]]*\]", "", m.group(4))
    return label, text

def count(text):
    return len(re.findall(r"[A-Za-z0-9'’-]+", text))

def main(argv):
    if not argv:
        print(__doc__)
        return 1
    wpm = None
    if "--wpm" in argv:
        i = argv.index("--wpm")
        wpm = float(argv[i + 1])
        del argv[i:i + 2]
    sections = "--sections" in argv
    argv = [a for a in argv if a != "--sections"]
    with open(argv[0], encoding="utf-8") as f:
        lines = f.read().splitlines()

    total, by_speaker, by_section, current = 0, {}, [], "(top)"
    sec_words = 0
    for line in lines:
        if line.startswith("## "):
            if sec_words:
                by_section.append((current, sec_words))
            current, sec_words = line[3:].strip(), 0
            continue
        s = spoken(line)
        if not s:
            continue
        n = count(s[1])
        total += n
        sec_words += n
        by_speaker[s[0]] = by_speaker.get(s[0], 0) + n
    if sec_words:
        by_section.append((current, sec_words))

    def mmss(words, rate):
        secs = words / rate * 60
        return f"{int(secs // 60)}:{int(secs % 60):02d}"

    print(f"spoken words: {total}")
    for name, n in sorted(by_speaker.items(), key=lambda kv: -kv[1]):
        print(f"  {name:<12} {n}")
    rates = [wpm] if wpm else [150, 165]
    for r in rates:
        print(f"runtime at {r:g} wpm: {mmss(total, r)}")
    if sections:
        r = rates[0]
        print("\nper section:")
        for name, n in by_section:
            print(f"  {mmss(n, r):>6}  {n:>5}  {name}")
    if total == 0:
        print("no labelled spoken lines found - label lines like 'NARRATOR: ...'")
    return 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
