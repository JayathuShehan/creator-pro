# Interactive rules horror (Shorts series with viewer choices)

A second-person horror story told in vertical parts. Someone hands out a few strict rules, each part ends on a two-way choice, and the parts are then joined into one long video.

Use it for horror, "what would you do?" or choose-what-happens series. It replaces the explainer skeleton in `SKILL.md`; the voice gate, runtime check and ship-it gate still apply.

## Before writing: lock these

1. **The idea passes five questions.** All must be yes.
   - Is each rule one sentence with a time, number, object or place?
   - Does each rule suggest danger without naming it?
   - Would a kind or tired person break one?
   - Does breaking it show what the rule was for?
   - Does the setup fit in one minute?
2. **The threat.** What it wants, what it cannot do, how to spot it. Never change these to make a scare work.
3. **The keeper.** Who hands out the rules: a driver, a manager, a notice, a text.
4. **Rules.** Three to five, numbered, never explained. Two of them clash, or one is missing.
5. **The ending.** Write it before part 1, so every clue can be planted.

## The series

- Start with five parts of about 60 to 90 seconds.
- Plan at about 150 words a minute (150 to 225 words a part), then check it against the first voice take. The deadpan storyteller format in [story-structures.md](story-structures.md) is much faster; don't use its pace here.
- Cast: the narrator ("you") and two or three people, each with one clear trait and silhouette.

## One part

| Time | Beat |
|---|---|
| 0 to 3 s | The wrong thing, already on screen. No greeting or title card |
| 3 to 15 s | Where you are and what is at stake. Part 1 gives the rules here |
| 15 to 45 s | Escalate. Plant a clue an attentive viewer can use |
| 45 s to near the end | One scare at most, then one quiet line |
| Last 5 s | Two choices, each with a real cost: "A or B?" |

- Open the next part on the result of a choice. No recap.
- Both choices must be defensible, and the clues should make one of them better.
- The last part pays off the opening and shows what the rules protected. It can end on one new rule.
- Decide which choice the story takes. If comments go the other way, rewrite the next part, or don't claim viewers decided.
- Label spoken lines `NARRATOR:` so `scripts/runtime.py` can count them, and put `[ON SCREEN: …]` under every beat.

## Making it frightening

- **Dread first.** Let the viewer know something is wrong before the character does. Spend direct scares rarely.
- **One wrong detail** in something ordinary. Several at once reads as surreal, not frightening.
- **Recovery after each scare.** A quieter beat makes the next one work. Never stack two.
- **Join beats with "but" or "so"**, never "and then".
- Short present-tense sentences, mostly under 12 words. Read the rules flat, like a notice.
- Imply harm; don't show gore.

## Keep it safe to publish

Original characters only. No school violence and no children in danger. No copied settings or wording from another channel. Vary the story shape between series, because platforms can refuse to monetize templated, repetitive videos.

## Hooks

`hookscore.py` is tuned to explainer hooks (numerals, "you", loss and contrast words). In a trial, four horror openings all scored "weak" (31 to 49). For horror, use it as a hint and judge the line on this instead: is something already wrong, and can the viewer see it?

## Credit

The rule-writing method, idea test and "turn" are summarised and adapted from [rules-horror-story-skill](https://github.com/viewgum/rules-horror-story-skill) by ViewGum, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The dread, recovery and one-wrong-detail ideas draw on the horror notes in [story-skills](https://github.com/dkylepeppers-alt/story-skills).
