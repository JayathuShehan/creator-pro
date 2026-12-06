# Two faceless animated styles that perform

Both can be drawn with code (see SKILL.md §5) and voiced with local TTS. Pick one per series and keep it consistent across episodes.

## A. Kinetic-word explainer (teaching a framework)

Best for: frameworks, "how to" lessons, 3-step methods, hooks/tips content.

**Look**
- Near-black background with a soft radial vignette. **One accent color** (e.g. hot red); everything else is white or grey.
- **Mixed type per line:** small plain sans for filler words, then one keyword set large in either heavy bold sans or a script/serif italic in the accent color ("This is how you write a *hook*").
- Only the 1–3 words being spoken are on screen. Each word pops in on its beat; the previous line fades out.
- **Thin line icons** (outline style, ~3 px stroke) illustrate each idea: an eye for "attention", a script page, speaker/eye/"Aa" icons for "say it, show it, write it", a skip-rate chart, a person with a "?".

**Structure that makes it sticky**
- **One central metaphor object** that grows through the video. Example: a fishing hook draws itself, then gains a labeled barb for each step (1 CONTEXT, 2 LEAN, 3 SNAPBACK). It returns at every "Step N" with the current step lit in the accent color and the rest dimmed.
- **Recap frame** at the end: the finished diagram, every label lit, plus the payoff line ("that works *every time*").
- A **literal mini-animation for the analogy** (a fish swims one way, the line yanks the other way) makes an abstract step memorable.
- A **visual change every 1–2 s**, timed to the voice-over's word timestamps (faster-whisper).

**Build tips:** lay out each line as word boxes with per-word start times. Keep one reusable icon set (SVG paths) and one diagram object with a `step` parameter, so new episodes only need a new script.

## B. Animated documentary (true story, faceless)

Best for: money/business/history stories ("How a spy got inside a $3B company", "He had 3 jobs…"). It's a growing faceless trend, and new channels can get big views within days.

**Look**
- Flat 2D cartoon characters with big heads, simple expressions and a few reusable poses (talking, pointing, shocked, arms crossed). Stage them in warm, detailed locations (bar, office, boardroom).
- Documentary inserts between character shots: paper documents, money figures ("$3B", "$294M"), charts, news headlines, maps, with slow push-ins.
- Thumbnails: one cartoon face showing an extreme emotion, plus a 2–4 word money/conflict caption ("ONE ZIPPER: $2 TRILLION").

**One-prompt pipeline (what the user expects)**

The user gives a topic or a finished script. You return a finished video:
1. **Script** (if not given). Use `script-storytelling` with a documentary voice: open on the most dramatic moment, then rewind ("It all started…"), re-hook every 20–25 s, and close on an ironic twist.
2. **Scene list.** Split the script into one scene per sentence or idea. Give each a setting, characters with pose and expression, any on-screen document or number, a camera move and SFX.
3. **Build the scenes** from a reusable character rig and background set, so episode 2 is cheap.
4. **Voice-over** (see voice-over.md), then time each scene to its line.
5. **Edit:** captions, SFX, music bed, loudness at −14 LUFS. Render 9:16 for Shorts/Reels, or 16:9 for long-form YouTube documentaries.
6. **Deliver** the video, a contact sheet, plus a title, thumbnail brief and captions (`social-distribution`).

**Packaging the pipeline itself as a lead magnet:** the promo for this style is a classic comment-keyword funnel. Show the results first (views on a days-old channel), demo the 3 steps (open Claude, add the skill, give a script), then: "Want the skill? Comment AI and I'll DM you the link". See `leads-conversion`.
