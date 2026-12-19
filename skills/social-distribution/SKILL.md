---
name: social-distribution
description: Package and publish finished content across platforms — platform-native captions, YouTube titles, LinkedIn and X posts, hashtags, cover frames, posting times, trial reels, and reposting winners. Use when the user has a finished video or idea and asks for captions, a LinkedIn post, an X thread, a YouTube title/description, hashtags, "post this everywhere", a posting schedule, or how to repurpose one piece of content across platforms.
---

# Social Distribution

One clip, native on every app. Never paste the same caption everywhere. Each platform gets its own packaging.

## Per-platform packaging

| Platform | Package |
|---|---|
| Instagram Reels | Hook-first caption line, 2–4 short lines of value, CTA keyword, 3–5 targeted hashtags. Consider a **trial reel** (shown to non-followers first). Pick a cover frame with readable title text. |
| TikTok | Short caption that extends the hook, 3–5 niche hashtags, keyword-rich (TikTok search). |
| YouTube Shorts | A title (≤ 60 chars, curiosity + keyword). The description's first line repeats the promise. |
| YouTube long form | A title and thumbnail designed as a unit (see below), a description with chapters. Packaging is half the game. |
| LinkedIn | Use the **10-3-1 method**: ≤ 10 words per line, emotional words in threes ("stressed, broken and burnt out"), end with one punchy quotable line. Hook in the first 2 lines before "see more". |
| X | The first line is the hook. A thread for frameworks (1 idea per post), a single post for takes. |
| Email | One high-value send weekly. The subject line uses the same desire/curiosity rules as hooks. |

## YouTube title + thumbnail (one unit)

The title and thumbnail are one pairing. Writing them separately is why packaging fails: the thumbnail repeats the title, and half the click surface says the same thing twice.

- **Length:** keep titles ≤ 60 characters (desktop search cut) and put the subject in the first 40 (what the mobile feed shows). A desktop cut loses the tail; a mobile cut can lose the subject.
- **Thumbnail text:** 3 words max (a fourth is a grey smear at feed size), and **different words from the title**: same promise, new information.
- **Specific beats big:** a number, a name or a date beats every adjective. Swap hype words (insane, ultimate, crazy) for one of them.
- **Caps:** two ALL-CAPS words is the ceiling before it reads as spam.
- **Write 10, keep 2.** Put the titles in a temp file, one per line, and run `python3 scripts/titlecheck.py titles.txt --thumb "THREE WORDS"` from this skill's folder. Show the top 3 with their scores and the specific issue on each.
- **Thumbnail brief for the winner:** the expression, the framing, the three words, and what the background does to hold contrast at feed size.
- Never invent a number or result for a title. If one would help and you don't have it, ask.

**YouTube upload settings to check every time:**
- "Made for kids" stays **off** unless the video really is for children. It turns off comments and limits notifications and recommendations.
- On every Short, set the **related video** link to a matching long video, so a Short that takes off sends viewers somewhere.
- Check **automatic chapters** by hand; delete or fix random timestamps. Messy chapters make the video look low quality.
- Write each description fresh. Copy-pasted descriptions, hashtags and upload defaults make a channel look templated, especially faceless ones.
- Tags are a minor signal. Spend the time on the title, thumbnail and first line of the description instead.
- End the package with the question: **ship it, or change it?**

## Workflow

1. Get the script or transcript, the goal (views, followers or leads), the CTA keyword and the target platforms.
2. Write each platform package in a separate labeled block, ready to paste.
3. Recommend posting times per platform. Use the user's own analytics if available; otherwise say it's a starting guess and suggest testing. Don't post everything at the same hour.
4. **Scoreboard (after about 48 h):** collect views, shares and follows per platform. Report where the clip won.
5. **Second life:** repost winners a week or more later with a new hook, caption or cover, or turn them into a carousel.

## Repurposing rules

- Ideas transfer between long and short form; full videos don't. Long form runs at a slower pace than short form, so clips usually need re-cutting or re-filming natively.
- If clipping long form (podcast, stream), pick moments with a self-contained hook in the first line and a payoff within 60 s.
- A carousel version: slide 1 = title-text hook, slides 2–8 = one point each, last slide = CTA.

## Safety

Never post, schedule or send on the user's behalf without an explicit go-ahead for that specific post. Draft everything and let the user publish, unless a connected tool and a clear instruction exist.
