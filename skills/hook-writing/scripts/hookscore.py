#!/usr/bin/env python3
"""hookscore.py - score spoken hooks before you record them.

Six properties, each 0-100:
  specificity  numbers, named things, no hype or filler words
  address      the viewer ("you") appears, ideally in the first six words
  stakes       something is lost, risked, wasted or ends
  curiosity    an open question the hook does not answer itself
  contrast     base state vs end state ("from 0 to 100K", "but", "everyone thinks")
  brevity      sayable in one breath (12-25 words is the sweet spot)

Verdict = 60% mean + 40% weakest property, so a single dead property drags the whole hook down
(a hook leaks at its weakest point). 72+ STRONG, 58+ WORKABLE, below 58 WEAK.

    python3 hookscore.py hooks.txt              # one hook per line, ranked best first
    python3 hookscore.py --hook "one line"      # score a single hook
    python3 hookscore.py --json hooks.txt       # machine-readable output

Use it to catch weak hooks, not to crown winners. Word patterns can't hear delivery, see the
visual, or know whether a claim is true. A low score means "look again". A high score is not
a promise of views. Stdlib only. Never touches the network.
"""
import json, re, sys

FILLER = {"basically", "actually", "literally", "just", "really", "very", "so", "kind", "sort",
          "like", "guys", "hey", "welcome", "today", "video", "subscribe", "channel", "everyone's"}
HYPE = {"amazing", "incredible", "insane", "crazy", "huge", "massive", "secret", "secrets",
        "ultimate", "revolutionary", "mind-blowing", "unbelievable", "epic", "shocking", "game-changer"}

NUM = re.compile(r"(\$\d[\d,.]*|\b\d[\d,.]*\s?(%|k|m|x|km|kg|°c|°f)?\b)", re.I)
TIME = re.compile(r"\b\d+\s?(second|minute|hour|day|week|month|year)s?\b", re.I)
YOU = re.compile(r"\b(you|your|you're|youre|you'd|you'll|yourself)\b", re.I)
STAKE = re.compile(r"\b(lose|losing|lost|waste|wasting|wasted|quit|fail|failing|broke|cost|costs|"
                   r"risk|die|dies|dying|dead|death|kill|kills|never|stop|before|wrong|mistake|ruin)\b", re.I)
CURIOUS = re.compile(r"\b(why|how|what|which|who|until|but|nobody|almost|except|reason|guess|"
                     r"secretly|turns out|weird|strange)\b", re.I)
SELF_ANSWER = re.compile(r"\b(because|so that|which means|the answer is)\b", re.I)
CONTRAST = re.compile(r"(\bfrom\b.+\bto\b|\bvs\.?\b|\bversus\b|\bbut\b|\binstead\b|\beveryone (thinks|says)\b|"
                      r"\bnot\b.+\bbut\b|\bbefore\b.+\bafter\b|\bused to\b|\bturns out\b|\bactually\b|"
                      r"\bit's not\b|\bisn't\b|\bwrong\b)", re.I)

# Formula tags (see references/hook-formulas.md). First match wins the label; several can match.
FORMULAS = [
    ("Question",          r"^(why|how|what|which|when|should|can|could|do|does|is|would|where)\b"),
    ("Direct Address",    r"^if you\b|\bif you're (a|an)\b"),
    ("Statistic",         r"\b\d+(\.\d+)?\s?%|\b\d+ (out of|in) \d+\b"),
    ("Contrarian Flip",   r"\beveryone (says|thinks|tells you)\b|\bis (actually )?wrong\b|\bnobody tells you\b"),
    ("Mistake",           r"\byou('re| are) (probably |still )?(doing|making)\b|\bthe (mistake|reason) (most|everyone)\b"),
    ("Warning",           r"^(don't|do not|stop|never)\b|^before you\b|\bbefore you (post|upload|start|buy|sign|quit)\b"),
    ("Clock",             r"\bin (the next )?\d+ (seconds|minutes|hours|days)\b|\bby the end of this\b"),
    ("Experiment",        r"\bI (tried|spent|tested|let|gave|ran)\b|\bfor \d+ (days|weeks|months)\b"),
    ("Named Result",      r"\bwent from\b.+\bto\b|\bthis (channel|creator|company|guy|woman)\b"),
    ("Before / After",    r"\bbefore\b.+\bafter\b|\bthis was\b.+\bthis is\b"),
    ("Reveal",            r"\bI('m| am) going to show you\b|\bhere('s| is) (exactly|the)\b"),
    ("List",              r"^\d+ \w+|\b(here are|these are) \d+\b"),
    ("Superlative",       r"\bthe (best|worst|fastest|easiest|only|biggest|deadliest|coldest|hottest)\b"),
    ("Comparison",        r"\bvs\.?\b|\bversus\b|\bwhich (one )?(is|wins)\b"),
    ("Impossible Claim",  r"\bwithout (a|any|the)\b|\bzero\b|\bin one (day|week|take)\b"),
    ("What If",           r"^what if\b|\bimagine\b"),
]

def words(t):
    return re.findall(r"[a-z0-9'%$°.\-]+", t.lower())

def clamp(x):
    return max(0, min(100, int(round(x))))

def specificity(t):
    w = words(t)
    if not w:
        return 0
    nums = len(NUM.findall(t)) + len(TIME.findall(t))
    named = sum(1 for x in t.split()[1:] if x[:1].isupper() and x.strip(".,!?").lower() not in {"i"})
    hype = sum(1 for x in w if x in HYPE)
    filler = sum(1 for x in w if x in FILLER)
    return clamp(32 + 20 * min(nums, 3) + 6 * min(named, 3) - 16 * hype - 5 * filler)

def address(t):
    n = len(YOU.findall(t))
    early = 30 if YOU.search(" ".join(t.split()[:6])) else 0
    return clamp(24 + 20 * min(n, 3) + early)

def stakes(t):
    n = len(STAKE.findall(t))
    return clamp(20 + 28 * min(n, 3) + (12 if NUM.search(t) else 0))

def curiosity(t):
    n = len(CURIOUS.findall(t))
    q = 18 if t.rstrip().endswith("?") else 0
    closed = -20 if SELF_ANSWER.search(t) else 0
    return clamp(24 + 17 * min(n, 4) + q + closed)

def contrast(t):
    n = len(CONTRAST.findall(t))
    return clamp(30 + 30 * min(n, 2))

def brevity(t):
    n = len(words(t))
    if n == 0:
        return 0
    if 12 <= n <= 25:
        return 100
    if n < 12:
        return clamp(100 - (12 - n) * 6)
    return clamp(100 - (n - 25) * 5)

ADVICE = {
    "specificity": "swap a vague word for a number, a named thing or a time frame",
    "address": "put 'you' in the first six words so the viewer is the subject",
    "stakes": "say what is lost, risked or ends if they don't keep watching",
    "curiosity": "leave the answer out; end on the open question, not the explanation",
    "contrast": "set a base state against an end state, or a belief against a reveal",
    "brevity": "cut to one breath: 12-25 words",
}

def score(hook):
    props = {
        "specificity": specificity(hook),
        "address": address(hook),
        "stakes": stakes(hook),
        "curiosity": curiosity(hook),
        "contrast": contrast(hook),
        "brevity": brevity(hook),
    }
    vals = list(props.values())
    verdict = clamp(0.6 * (sum(vals) / len(vals)) + 0.4 * min(vals))
    label = "STRONG" if verdict >= 72 else "WORKABLE" if verdict >= 58 else "WEAK"
    weakest = min(props, key=props.get)
    tags = [name for name, rx in FORMULAS if re.search(rx, hook.strip(), re.I)]
    return {"hook": hook, **props, "verdict": verdict, "label": label,
            "formulas": tags or ["Unclassified"], "weakest": weakest, "fix": ADVICE[weakest]}

def panel(r):
    out = [f"  {r['hook']}", "  " + "-" * 72]
    for k in ("specificity", "address", "stakes", "curiosity", "contrast", "brevity"):
        out.append(f"    {k.upper():<12} {r[k]:>3}  {'#' * (r[k] // 5)}")
    out.append(f"    {'VERDICT':<12} {r['verdict']:>3}  {r['label']}")
    out.append(f"    formula      {', '.join(r['formulas'])}")
    if r["formulas"] == ["Unclassified"]:
        out.append("                 (no formula matched - often a summary, not a hook)")
    out.append(f"    weakest      {r['weakest'].upper()} - {r['fix']}")
    return "\n".join(out)

def main(argv):
    as_json = "--json" in argv
    argv = [a for a in argv if a != "--json"]
    if not argv:
        print(__doc__)
        return 1
    if argv[0] == "--hook":
        hooks = [" ".join(argv[1:])]
    else:
        with open(argv[0], encoding="utf-8") as f:
            hooks = [l.strip() for l in f if l.strip() and not l.lstrip().startswith("#")]
    results = sorted((score(h) for h in hooks), key=lambda r: r["verdict"], reverse=True)
    if as_json:
        print(json.dumps(results, indent=2, ensure_ascii=False))
        return 0
    for r in results:
        print(panel(r) + "\n")
    if len(results) > 1:
        top = results[0]
        print(f"  top: {top['hook']}  ({top['verdict']}, {top['label']})")
    return 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
