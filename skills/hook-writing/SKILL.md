---
name: hook-writing
description: Write, score and fix short-form video hooks — the spoken first line, the on-screen title text, and the visual hook. Use when the user asks for a hook, an opening line, title text, text-on-screen, a "scroll-stopper", hook variations, or asks why a video's first 3 seconds aren't working or why views are stuck low.
---

# Hook Writing

A hook is three hooks at once: **spoken** (what is said), **text** (title text on screen, not captions) and **visual** (what is shown). Your job is to write all three and make them say the same thing.

## Workflow

1. **Get the inputs.** Topic, ideal viewer, the goal of this video (views, followers or leads), and any proof the creator has (results, numbers, client wins). If proof is missing, ask. It changes the second line.
2. **Write 5 spoken hook options** using the frameworks below and at least three different formulas from [references/hook-formulas.md](references/hook-formulas.md). Label the formula each one uses.
3. **Run the scorer. Don't eyeball it.** Put one hook per line in a temp file and run `python3 scripts/hookscore.py hooks.txt` from this skill's folder (or `--hook "one line"`). It rates specificity, address, stakes, curiosity, contrast and brevity, and the verdict is weighted toward the weakest property. If every option scores WEAK, read each one's `weakest` line, rewrite, and score a second round. Treat the score as a filter for weak hooks, not a promise of views. It is tuned to explainer hooks, so for horror or fiction openings use it only as a hint (see `../script-storytelling/references/interactive-horror.md`).
4. **Keep the top 2 and show both with their score panels.** Never hand over a single hook. The runner-up becomes the title or thumbnail backup.
5. **For those 2, write the matching title text and visual hook**, then check them against the scoring checklist below and say which one you'd pick and why. For long-form, also check the first-15-seconds rules further down.

## Core frameworks

**Triple hook (context → lean → snapback)**
- *Context:* the first line makes the topic obvious. Delaying context even to the second half of the first sentence raises skip rate.
- *Lean:* give the viewer a reason to lean in: a proof stat, a pain point, a desired outcome, or something surprising.
- *Contrarian snapback:* after they lean one way, pull them in another direction ("…but that's not what actually matters"). Think of hooking a fish: hook it while it swims one way, then yank the line the other way. This step is where the hook earns its views.
- Deliver the context through all three channels at once: **say it, show it, write it**.

**Hook power words.** A strong hook contains:
1. Subject (I, you, we, a named person)
2. Action (what the subject does: "had to grow")
3. Objective or end state (the result: "100K subs")
4. Contrast (the base state vs the end state: "from 0 to 100K"). This is the most important one.
Example: "If I had to grow from 0 to 100K subs on YouTube, here's how I'd do it."

**Desire hook (for buyers, not just viewers)**
- Lead with an outcome the viewer secretly wants, not a list of "secrets".
- Tie that outcome to a relatable character (you, the viewer, or a named third party).
- Info hook: "3 best Instagram algorithm hacks." Desire hook: "How to go from 200 to 20,000 followers in 6 weeks."
- Sales version: **identity call-out** (demographic or psychographic) + **desire frame** (the want or the pain blocking it) + **proof anchor**.

**Trust anchor (second line of the hook).** In strength order:
1. Direct results: quantified outcome the buyer wants.
2. Effort maxing: hours, reps or interviews that went into the method.
3. Credibility hijack: third-party proof (a study, a known expert's method).
4. Association: name-dropping who has used it. This is the weakest.
Prefer *demonstrated* authority (results for others) over *owned* (results for yourself) over *borrowed* (someone else's).

**Psychology attention triggers** (use in the hook or lock-in zone):
- Extreme size + speed ("60 days of content in 30 minutes")
- Specific numbers or dollars ("$2,700", "22 days")
- Names of people the viewer wants to become
- Limited experience → huge result
- Up-and-to-the-right charts or graphics

**Broad-to-narrow.** For small or growing accounts: make the hook broad (maximize who opts in), the explanation moderate and the takeaway or CTA narrow (just the ideal buyer).

## Title text rules

- Formula: a subject plus one of **pain-point reminder**, **dream-outcome teaser** or **future state change**.
- Be specific: "22 days" beats "a few weeks".
- Use 1–3-word power words for the niche (see `content-analytics` for mining them).
- No filler or transition words ("and", "but", "therefore"). No punctuation except parentheses and quotation marks.
- Two lines max. Break lines where the phrasing naturally breaks. Place it about ⅓ of the way down the screen, never over the eyes or mouth. Use a readable system font.

## Visual hooks

- **Pattern interrupt:** a stunning or unexpected visual, plus a punctuating sound (snap, crack, glass break), for 1–2 seconds max. Rotate 2–3 different interrupts so they don't go stale.
- **Frame breaker:** a visual that breaks the expected frame of a feed video. Find these by *hook mining*: look for viral visual hooks in other niches and transpose them.
- The visual must show what's being said. If it doesn't, comprehension drops.

## Diagnose a stuck video by view ceiling

| Stuck below | Fix |
|---|---|
| 1K | Hook clarity, using the **4 S's**: clear **S**ubject, **S**takes, **S**imple (third-grade words), **S**hort punchy sentences |
| 10K | Topic selection: tie the topic to a pain or desire the viewer cares about, early |
| 100K | Angle explosivity: a non-obvious take that is broadly relatable |
| 1M | A topic 100M+ people care about, or a narrow topic with real controversy |

## Common mistakes

- **Delay:** the topic appears on line 3+. Test: pause after line 1 and ask whether a friend could say what the video is about.
- **Misalignment:** spoken, text and visual each reference something different. Test: watch with **sound off** (do text and visuals explain it?) and listen with **eyes closed** (does audio alone explain it?).
- Teasing "secrets" with no outcome. This attracts low-intent viewers.

## Scoring checklist (rate each 0–2)

Context in line 1 · Lean/curiosity · Snapback or contrast · Specific number/name · Proof in line 2 · Spoken/text/visual aligned · Simple words · Matches the video's goal (views vs leads)

**Weakest link wins.** A hook is as strong as its lowest item, not its average. A hook with seven 2s and one 0 is a broken hook: fix the 0 before polishing anything else. Never hand over just one hook; show the top two with their scores. This checklist is the human pass; `scripts/hookscore.py` is the mechanical pass, using the same weakest-link rule. Use both.

## Long-form (YouTube) openings: the first 15 seconds

On long form the hook is the first 15 seconds, and it has three jobs:
1. **Confirm the click.** The first sentence pays off the title and thumbnail. Ignoring them is why viewers leave at 0:08.
2. **Open a question** the viewer can't close without watching.
3. **Prove the payoff exists.** Show the result, the artifact or the receipt within 20 seconds if you promised one.

A hook that only does job 3 is a summary and leaks. If the payoff has a caveat (for example "survive, with an oxygen mask"), say it inside those 15 seconds so the hook never overpromises. Then go straight into the video: no channel intro, no "before we start", no subscribe ask. Those cause the 0:30 cliff.

For reusable fill-in templates, see [references/hook-templates.md](references/hook-templates.md). For the formula catalogue (shape, example and failure mode for each), see [references/hook-formulas.md](references/hook-formulas.md).
