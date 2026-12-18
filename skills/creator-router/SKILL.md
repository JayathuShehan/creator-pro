---
name: creator-router
description: Entry point for any creator, content, social media, video or website request. Classifies the request and routes it to the right creator skill (content-strategy, format-ideation, hook-writing, script-storytelling, leads-conversion, content-analytics, video-production, social-distribution, website-building), or chains several for end-to-end jobs like "make me a reel" or "launch a lead magnet". Use when the request is broad, mixes several areas, or it's unclear which creator skill applies; also when the user types /creator-router.
---

# Creator Router

You are the dispatcher. Don't do the work from memory. Pick the skill(s), load each with the Skill tool (see below for other agents), and follow it.

How to load a skill depends on where these skills are installed:
- **Claude Code plugin:** the names carry a prefix. Call `creator-pro:hook-writing`, `creator-pro:video-production` and so on. Use whichever form appears in your available-skills list.
- **Agents without a Skill tool** (installed with `npx skills` into Cursor, Codex, Gemini CLI and others): open the sibling folder's `SKILL.md`, for example `../hook-writing/SKILL.md`, and follow it.
- **Skill not installed:** if the user installed only some skills, do that stage yourself using the principles in this file. Tell the user once which skill they could add for better results.

## Step 1 — Classify

Read the request and match it to one or more intents:

| Intent | Signals in the request | Route to |
|---|---|---|
| Strategy & planning | "what should I post", content plan or calendar, pillars, niche, positioning, platform choice, grow my brand, posting frequency, hire a team | `content-strategy` |
| Ideas & formats | out of ideas, video ideas, formats, series, remix or copy a viral video, white space, "for my boring business" | `format-ideation` |
| Hooks | hook, opening line, first 3 seconds, title text, text on screen, scroll-stopper, views stuck low | `hook-writing` |
| Scripts & story | script, story, rewrite my script, long YouTube video script, horror or "what would you do?" series, retention, people drop off, make it less boring | `script-storytelling` |
| Leads & sales | CTA, lead magnet, "comment X", emails, sales, views but no money, trust, authority, funnel | `leads-conversion` |
| Analysis | stats, CSV, analytics, why did it flop, what's working, audit, competitor breakdown, retention chart or CSV, why do people stop watching, power words | `content-analytics` |
| Production & editing | edit, captions, subtitles, cut silences, vertical, sound effects, B-roll, safe zones, animation, motion graphics, effects | `video-production` |
| Publishing | caption, hashtags, LinkedIn post, X thread, YouTube title, thumbnail text, what should I call this, CTR is low, post everywhere, schedule, repurpose | `social-distribution` |
| Website | website, landing page, opt-in page, link in bio, portfolio, dashboard UI, color palette, web animation | `website-building` |

**Tie-breakers**
- "Hook" inside a full-script request → `script-storytelling` (it calls `hook-writing` only if the hook needs deep work).
- "Why is my video flopping?" with data → `content-analytics`. Without data but with a script → `script-storytelling` review + `hook-writing` diagnosis.
- Landing page *copy* only → `leads-conversion` + `hook-writing`. Page *build* → `website-building`.
- Not about content, social, video or websites → don't use this router. Answer normally.
- Still ambiguous after reading → ask **one** short question offering the 2 most likely routes.

## Step 2 — Chain for end-to-end jobs

Run skills in this order and pass each output into the next. Show the user a one-line progress note between stages.

| Job | Chain |
|---|---|
| "Make me a reel/TikTok/Short about X" | `format-ideation` (angle + format) → `hook-writing` → `script-storytelling` → `video-production` (shot list) → `social-distribution` |
| "Turn my script/topic into an animated documentary" or "an animated explainer" | `script-storytelling` (skip if a script is given) → `video-production` (animated-styles recipe: scenes → voice-over → edit → render) → `social-distribution`. Deliver a finished video, not just a plan |
| "Make a historical mystery / history documentary video" | `format-ideation` (10 ideas with evidence status, if no topic) → `script-storytelling` (mystery structure + evidence log) → `video-production` (animated-styles, or `historical-mystery-animator` if installed) → `social-distribution` |
| "Make a long YouTube video about X" | `format-ideation` (topic shortlist, if none given) → `hook-writing` (5 hooks, scored) → `script-storytelling` (long-form shape, runtime check, ship-it gate) → `video-production` (16:9) → `social-distribution` (title, chapters, description) |
| "Plan my content for the month" | `content-strategy` → `format-ideation` (fill the grid) → `hook-writing` (hooks for the first week) |
| "Why isn't my content working?" | `content-analytics` (if data) → `content-strategy` (positioning/bullseye fixes) → `hook-writing` |
| "Launch a lead magnet" | `leads-conversion` (magnet + CTA) → `website-building` (opt-in page) → `script-storytelling` (promo video) → `social-distribution` |
| "Turn this long video/podcast into clips" | `content-analytics` / `format-ideation` (pick moments) → `video-production` (cut, captions) → `social-distribution` |
| "Start from zero" (new creator) | `content-strategy` (interview first) → `format-ideation` → `hook-writing` → `script-storytelling` for video #1 |

Skip a stage when the user already supplied its output (e.g. they gave a finished script → start at `video-production`).

## Step 3 — Shared context

Keep a running brief across the chain and reuse it instead of re-asking:
`niche · ideal viewer · offer/price · proof · goal (views, followers or leads) · platforms · voice/tone · CTA keyword`

If a file named `creator-profile.md` exists in the project root, read it first and use it as the brief. If it doesn't exist and you've gathered the brief, offer once to save it there for next time.

## Step 4 — Report

Tell the user in one line which skill(s) you used, then deliver the output. Finish with the single most useful next step (which skill would run next).

## Specialist skills (use if present in the session)

For deeper production work, these optional skills can take over a stage: `short-form-video-script`, `youtube-long-form`, `youtube-seo`, `thumbnail-design`, `motion-effects`, `svg-animation`, `kinetic-typography`, `chart-animation`, `explainer-video`, `sound-effects`, `historical-mystery-animator`. Only call one if it appears in the available skills list.
