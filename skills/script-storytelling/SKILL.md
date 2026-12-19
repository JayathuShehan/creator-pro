---
name: script-storytelling
description: Write, rewrite or review video scripts, short-form and long-form YouTube, using retention-focused storytelling (voice profile, scored hooks, lock-in zone, re-hooks, chapters, payoff, one CTA) with a runtime check. Use when the user asks for a script, a reel/TikTok/Short script, a long YouTube video script, a story for a video, to make a script "less boring", to improve retention or watch time, or to review why a script loses viewers mid-video. Also writes interactive rules-horror series (second-person horror Shorts where viewers choose what happens next).
---

# Script & Storytelling

Short-form viewers consume content fast, so every sentence must earn the next one. Write in simple, spoken language: third-grade words and short sentences. Less is more. Speed to value beats word count.

## The script skeleton (use for any niche)

```
HOOK            – 1–2 lines (use hook-writing skill if the hook needs real work)
LOCK-IN ZONE    – 2–3 sentences that confirm the hook and make them stay
BODY BLOCK 1
RE-HOOK 1
BODY BLOCK 2
RE-HOOK 2
BODY BLOCK 3    – optional
CLOSING         – optional, one punchy line
CTA             – tied to an aligned lead magnet (see leads-conversion)
```

Output scripts in this labeled format. Under each block, add a short `[VISUAL: …]` note so the visuals match the words.

## Workflow

0. **Voice gate.** Read the creator's voice profile first: `voice.md` or `creator-profile.md` in the project root, or `~/.claude/youtube/voice.md`. If none exists, read three of the creator's own scripts or transcripts. Infer who speaks (narrator, mascot, on-camera host), how they talk, the words they never use and the claims they won't make. Write that to `voice.md` and tell the user once. A script in the wrong voice is worse than no script, because someone has to read it out loud.
1. Confirm the topic, ideal viewer, video goal (views, followers or leads), proof available, target length (default 45–75 s) and the creator's voice. If the user has past scripts, read them to match their cadence. **Never invent a number, result, quote or source.** If a figure would help and you don't have one, ask for it or write the line without it.
2. **Find the core argument (lawyer method):** the one contrarian take this video argues, plus the best evidence for it (data, proof, specific examples). If you can't state the take in one sentence, stop and fix the angle first.
3. **Choose a story lens.** List the obvious angles. Then ask: what's genuinely interesting to the creator here, and what seems obvious to them that most people miss? Gut check: will the viewer get value, and will this build trust in the creator's domain?
4. **Hook:** write five and score them with `../hook-writing/scripts/hookscore.py` (see `hook-writing`). Keep the top two.
5. Draft using the skeleton (or the long-form shape below) and the principles below.
6. **Runtime check:** run `python3 scripts/runtime.py script.md` from this skill's folder. It counts only labelled spoken lines (`NARRATOR:`, `HOST:`…) and skips `[ON SCREEN: …]` notes. Fix the length before showing the script, not after the voice render.
7. Run the **review checklist** and revise once before showing the user.

## What to hand back

- The top two hooks with their score panels, and one line naming the winning formula and why it fits this idea
- The script, beat by beat, with an `[ON SCREEN: …]` (or `[VISUAL: …]`) note on every beat
- The runtime estimate from `runtime.py` (default 150 wpm for long form; use the creator's measured pace if known)
- A short "what changed" list when revising an existing script
- The last line is always the gate: **ship it, or change it?** Nothing gets voiced, rendered or published until the creator answers.

## Horror and viewer-choice series

For rules horror, "what would you do?" or choose-what-happens Shorts, do not use the explainer skeleton above. Follow [references/interactive-horror.md](references/interactive-horror.md): idea test, fixed threat rules, ending written first, and a two-way choice at the end of each part.

## Long-form YouTube (5–15 min)

The skeleton stretches into chapters. These rules are what make a viewer finish:

1. **The first 15 seconds are the whole job.** Confirm the click the title promised, open a question that only the ending answers, and prove that payoff exists.
2. **The turn (0:15–0:45).** Say what the video will do in one sentence, then start doing it. No channel intro, no "before we get started", no subscribe pitch. Those cause the 0:30 cliff.
3. **Chapters.** One idea per chapter, each with its own mini-hook and a re-hook about every 60–90 s. Announce chapters on screen (and out loud if that's the creator's style) and list them as YouTube chapters in the description.
4. **Hold the biggest payoff for the end.** Plant it early ("hold that thought, we're coming back to it"), then name it out loud when you deliver it ("now, the one I promised").
5. **The long cut adds evidence, not padding.** If it runs short, add a real fact or a twist per chapter. Never stretch lines.
6. **One ask at the close.** Not three. Put other links (playlists, next video) on the end screen, not in the narration.

## Retention principles

- **Modern story arc:** don't start at zero. Open at 70/100 intensity (drop them mid-story). Spike to 90 within 5–10 s with a contrast, contrarian statement or shocking stat. Then repeat peak → release → peak. Stack mini-climaxes instead of one big one. Before drafting, write an **intensity map**: one row per beat with its second mark and a 0–100 score. If any stretch over about 10 s stays under 70, or the biggest peak is a number the hook already gave away, fix the map first. A hook that spends the best number then rewinds into a chronological retelling is still the traditional arc. Hold back a bigger number or twist ("and that's not even the crazy part") and pay it off late.
- **Re-hooks (the hourglass):** viewers have about 25 s of attention. A re-hook flips the hourglass. Name the interesting thing they're holding, then transition smoothly to a second interesting thing.
- **Three loop types:** *hook loop* (opens curiosity in 0–5 s), *intensifier loop* (doubles the intrigue and pulls them through about 15 s), *re-hook loop* (reopens curiosity midway as interest fades).
- **Open, hold, close:** every loop you open must close before the video ends. *Open* it with a question the viewer wants answered, *hold* it by giving real value while they wait, then *close* it by delivering the promised answer. A loop that never closes feels like a trick and costs trust on the next video.
- **Anticipation loading:** open a question, then add tension (examples, proof, subplots) before the reveal. After the reveal, open the next loop.
- **Addiction loop:** *stakes* (a character to root for, something at risk, urgency) → *big question* → *head fake* (they assume A, you reveal B) → *re-hook*.
- **Double aha:** front-load two non-obvious insights (in the hook, lock-in zone, block 1 or block 2). Two light-bulb moments in 60 s earns a follow.
- **Story flow:** every sentence builds closely on the previous one and stays on the main thread. Drifting 3+ steps away from the subject "snaps the thread".

## Comprehension principles

- **Double tap:** say a complex idea once in precise terms, then again in third-grade language or as a metaphor.
- **Anchor terms:** relate a new concept to something the viewer already knows ("the algorithm is like a matchmaker").
- **Hawk-eye narrative:** start broad (context), then dive narrow (the point). Don't jump deep too soon.
- **Visual alignment:** every line should have a matching visual. Mismatched visuals make comprehension decay.
- **Small effort, big reward:** frame solutions as low-effort ("one setting", "10 minutes, 3×/week") and the payoff as large.

## Making boring topics interesting

- **Illusion of novelty:** *new reveal* (something changed) → *contrast framing* (vs the old belief) → *urgency* (a new study, a closing window) → *bullseye proof*. The brain responds more to what feels new than to what's exciting, so a boring topic only needs a new angle. Worked example (taxes): reveal "the penalty that hurts most isn't for paying late" → contrast "you think the risk is not having the money; the bigger risk is not filing" → urgency "not filing costs 5% of what you owe every month" → proof from the primary source (the tax authority's own page), with the comparison number. Always check the proof against the original source.
- **Story pyramid:** pick a broadly known topic tied to a pain → find a novel angle (a state change or new reveal) → present it with contrast framing → anchor it to the viewer's desire.
- **Triad test:** is it Relevant (they care), Novel (new to them) and Interesting (stakes, pain or outcome)? All three need to be yes.

## Conversion storytelling (Story Diamond)

For videos that should sell, include all four transfers: **value** (a usable, non-obvious insight), **emotion** (a pain-point reminder), **curiosity** (where they are vs where they want to be) and **proof** (why your solution is true).

## Story ladder (for diagnosing a draft)

1. **Reporter:** facts in a predictable order
2. **Illusionist:** adds hooks and misdirection
3. **Champion:** adds stakes
4. **Architect:** adds tension arcs and open/close loops
5. **Translator:** adds clarity (reframes, better visuals)
6. **Maestro:** adds the creator's signature style

Tell the user which level their draft is at and what gets it to the next one.

## Review checklist

- [ ] Topic is clear in line 1. Lock-in zone confirms it with proof, contrast or a named framework.
- [ ] One core contrarian take, backed by concrete evidence
- [ ] A peak within 10 s, and a re-hook about every 20–25 s (short form: a peak every 8–10 s). The intensity map never drops under 70 for long, and the biggest peak lands late, not in the middle
- [ ] At least two aha moments, front-loaded
- [ ] No sentence drifts off the main thread
- [ ] No jargon without a double tap or anchor term
- [ ] Every block has a matching visual note
- [ ] CTA offers a specific, fast "speed saver" lead magnet
- [ ] Reads aloud naturally in the creator's voice (checked against the voice profile). Cut any word that can go.
- [ ] Hook scored with `hookscore.py`, and the top two shown
- [ ] Runtime checked with `runtime.py` and within the target length
- [ ] Every number traceable to a source in a facts note. Nothing invented.
- [ ] One ask only

To turn the script into a story-type video, see [references/story-structures.md](references/story-structures.md). For the fast, deadpan storyteller format (a kid narrator explaining an absurd world, fast and deadpan, ending on a looping twist), use the "Absurd-world storyteller" section there.
