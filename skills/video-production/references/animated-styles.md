# Faceless animated styles that perform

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

**Intake (ask once, together):** starting point (ideas / topic / script / voice-over), target duration, aspect ratio (9:16, 16:9, 1:1) and short, long or both. Don't assume short means vertical. If the user uploads a voice-over, keep its timing: never trim, speed up or regenerate it without asking.

**One-prompt pipeline (what the user expects)**

The user gives a topic or a finished script. You return a finished video:
1. **Script** (if not given). Use `script-storytelling` with a documentary voice and the **modern story arc**: drop in mid-story at 70/100, spike to 90 by about 5 s, then peak → release → peak roughly every 8–10 s. Write the intensity map first. Don't spend the best number in the hook and then retell the story in order: that's the old arc with a hook on top, and it feels flat (this was our v1). Instead, open a loop in the first 10 s ("and that's not even the crazy part") and pay it off with a bigger number or twist late in the video, then snap back and end on a question that loops.
2. **Scene list.** Split the script into one scene per sentence or idea. Give each a setting, characters with pose and expression, any on-screen document or number, a camera move and SFX.
3. **Build the scenes** from a reusable character rig and background set, so episode 2 is cheap.
4. **Voice-over** (see voice-over.md), then time each scene to its line.
5. **Edit:** captions, SFX, music bed, loudness at −14 LUFS. Render 9:16 for Shorts/Reels, or 16:9 for long-form YouTube documentaries.
6. **Deliver** the video, a contact sheet, plus a title, thumbnail brief and captions (`social-distribution`).

**Build notes (tested end to end: 51 s, 11 scenes, about 5 minutes to render locally)**
- **Evidence log** (true stories): a table in the story file with columns claim | source | status (documented / interpretation / disputed / unknown) | what it means for the visuals. Facts recalled from memory count as *unverified* until checked, and say so to the user.
- **Shot plan before code:** for each shot, list the start/end seconds, the narration line, the setting and date, the characters and costumes, the action, the shot size (wide, medium, close-up, insert, map), the camera move, overlays, SFX and the evidence status. Vary shot sizes and don't run a slideshow of the same zoom.
- **Facts first.** Write the sources and every number as a comment at the top of the story file before animating, and check each one. Draw real people as generic cartoons, not likenesses. Mention brands by name but don't draw their logos.
- **Story file:** a list of `(voice line, scene name, [(sfx, offset)])`. A build script generates TTS per line, gets word timings with faster-whisper, lays out the timeline (about 0.3 s between beats, 1.3 s at the end) and mixes VO + SFX + a ducked music bed into `timeline.json` + `mix.wav`.
- **Renderer:** one HTML canvas page. A character rig takes pose angles and an expression, a few background sets are reused across scenes, and `window.seek(t)` draws any frame. Add a slow push-in (about 3.5%) per scene and a 0.2 s crossfade between scenes.
- **Capture:** Playwright with `channel="chrome"` uses the installed Chrome, so there's no browser download. For each frame, call `seek(t)` then `canvas.toDataURL('image/jpeg')` and pipe the bytes to `ffmpeg -f image2pipe -c:v mjpeg`.
- **Preview before the full render:** make a contact sheet of every scene at 0.6 s and at about 70% of its length. That's where layout bugs show up, such as icons covering words or props floating in odd places.
- **Easing overshoot crashes the canvas:** `outBack` returns tiny negative values at t=0, and `arc()` throws on a negative radius. Clamp radii to ≥ 0.
- **Captions:** take the words from the script but the timings from whisper. Whisper rewrites numbers ("10 ,000", "$41"), so when the word counts differ, spread the timings by character position. Put a 2–3 word kinetic title at the top and word-timed captions in the lower band, with numbers and keywords highlighted.
- **Cutout character bible:** about 7 heads tall with a slightly big head; a dark brown outline (never pure black) with round joins; one base fill plus ONE hard-edged shadow tone per part (no gradients on characters); heavy brows carry the emotion; each character gets a unique silhouette (hat, build, signature colour) and period-correct costume. Idle motion stays on: breathing (torso scale 1 ± 1.2%), blinks of 0.14 s every 3–4 s, and a glance plus brow raise when an overlay appears. Characters barely move, so the camera and overlays carry the energy.
- **Changing aspect ratio means recomposing every shot,** not stretching or cropping it. Keep 5% safe margins plus the Shorts UI zones. Long videos render in chunks with continuous frame numbers, then get joined.
- **No whisper?** Fall back to pause-based alignment (`ffmpeg silencedetect` with one script paragraph per pause-separated sentence), then check the boundaries by hand.
- **Make the peaks hit:** give each beat an `fx` list (`flash`, `shake`, `burst`, `punch` zoom) synced to the exact word from the whisper timings, with an impact/hit SFX on the same frame. Big numbers count up and then slam (scale 1.25 → 1) with coin or confetti rain. A solid accent-colour card with one big line works for the "not even the crazy part" tease. Keep gaps between lines at about 0.2 s and use a 6% push-in. Quiet beats (setup, silence) stay plain so the peaks feel bigger.
- **Loudness:** SFX peaks keep linear loudnorm about 1 LU under target. Put a gentle compressor and limiter before the two-pass loudnorm to land on −14 LUFS.

## Direction pass (do this for every animated video, before the full render)

The same idea in the same tool looks cheap when it's only *described* and premium when it's *directed*. Write these 7 lines into the story file, then build to them:

1. **Look and palette:** one background family, one accent, one highlight colour, one line weight. Name the style in a sentence.
2. **The one moment, and when it hits:** for each beat, the single hit and the exact word it lands on (from the whisper timings).
3. **Anticipation → release → settle:** before every hit, a 0.2–0.25 s wind-up (the camera pulls back about 3%, the number shrinks to 0.9). Then the hit (flash, shake, SFX). Then a damped overshoot back to rest, never a hard stop.
4. **Smear frames, animated on twos:** for the 2 frames of the fastest motion, draw a stretched copy (scaleY about 1.45) with fading ghost copies or speed lines behind it. Hold character and particle drawings for 2 frames (`t = floor(t*15)/15` at 30 fps). Keep camera moves and captions smooth: only the drawings step.
5. **Where the eye goes, and the empty space:** one focal point per frame. When the hit lands, fade the supporting elements (labels, counters, charts) to 15–40% so the payoff owns the frame. Leave the danger zones empty.
6. **A perfect loop:** rebuild the opening composition in the last frame (same character, pose and background) so the replay looks seamless and adds rewatches. Make the last line hand off to the first ("…would you have eaten it?" → "This man just paid…").
7. **What to avoid:** write an explicit "don't" list per video, for example: dim muddy blobs, round generic particles, everything easing at the same speed, more than one focal point, text over faces, motion with no sound, or a hit with no wind-up.

Final check before delivery: run `ffprobe` (resolution, fps, duration, audio present, and audio length within one frame of the video), and `blackdetect` / `freezedetect` for accidental black or frozen spans. Never deliver a silent preview as the finished video.

Check it with a peek sheet: frames at hit −0.15 s, +0.03 s and +0.25 s for each peak, plus the first and last frames side by side to check the loop.

## C. Code-built 3D story shorts

A real 3D scene written in code (for example three.js rendered frame by frame), so the camera can move through it. Build it in layers, checking each before the next: **shapes** (block out the scene) → **material** (clay or toy look) → **sun** (one key light and shadows) → **colour** (palette and grade) → **people** (simple characters with one clear silhouette each) → **air** (fog, particles, depth) → **camera** (moves timed to the voice's words).

Pipeline, with the user approving each step:
1. Pick a topic and offer 3–5 story ideas; for true stories, find and check the real story first.
2. Write the script with a hook, a twist and characters the viewer recognises instantly.
3. Cast the characters (one look sheet each) and keep them identical in every shot.
4. Record the voice (ElevenLabs for finals, see `voice-over.md`), then build every shot and sync it to the words.
5. Check every shot against the script before the render; regenerate any that drift.
6. Prepare the title, thumbnail and description with `social-distribution`.

Long-form version (5–20 min, e.g. stickman explainers): the same loop scaled up. Research → script → voice → one scene per sentence or idea (100+ scenes is normal) → consistency check on the character in every scene → title, description and chapters.

For maths or physics explainers, Manim (Python) draws exact formula and graph animations.

**Packaging the pipeline itself as a lead magnet:** the promo for this style is a classic comment-keyword funnel. Show the results first (views on a days-old channel), demo the 3 steps (open Claude, add the skill, give a script), then: "Want the skill? Comment AI and I'll DM you the link". See `leads-conversion`.
