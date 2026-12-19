---
name: video-production
description: Plan, edit and polish short-form videos — shot lists, framing and safe zones, captions and title text placement, sound-effect cues, pacing, ffmpeg editing (cut pauses, subtitles, vertical crops, audio levels), code-drawn animations and motion-graphics overlays (explainers, stick figures, charts, map routes, glass widgets). Use when the user asks to edit a video, add captions/subtitles, cut silences, make a vertical version, add sound effects or B-roll, design on-screen layout, or create an animated explainer or effect with code.
---

# Video Production

Turn a script into a finished vertical video, or improve an existing cut. Prefer tools that run locally (`ffmpeg`, Python, HTML/JS rendered frame by frame). Check what's installed before promising a result.

## 1. Pre-production: shot list

From the script (see `script-storytelling`), make a table: **line | A-roll/B-roll/graphic | framing | on-screen text | SFX**. Every spoken line needs a matching visual (visual alignment).

## 2. Framing and safe zones (9:16, 1080×1920)

- Eyes about ⅓ down the frame. **Title text** sits about ⅓ from the top but never covers the eyes or mouth. Captions go in the lower-middle band.
- **Danger zones:** the bottom ~20% (caption/username UI) and the right ~15% (like/comment buttons). Keep everything important out of them.
- On punch-ins, keep the eye line at the same height.
- Busy background → add a stroke or shadow to captions.
- Visual consistency is a feature: hammer one recognizable setup or layout across a series.

## 3. Sound-effect cue map

| Moment | SFX type |
|---|---|
| Hook / pattern interrupt | Impact, snap or crack (1–2 s visual + sound) |
| Zoom / punch-in | Whoosh or riser |
| Caption or word pop | Soft pop or click |
| Transition | Swoosh |
| Text appears | Typing or tick |
| Reveal | Riser → hit, or ding |
| CTA | A distinct "notification" or chime |

Keep music under voice (about −18 to −22 dB under dialogue). Normalize the final mix to about −14 LUFS for social platforms. If a specialist `sound-effects` skill is available, hand the full sound pass to it.

### Voice-over

The voice makes or breaks a faceless video. **If the user has example videos, measure their voice first** (pitch, words per minute, sentence gaps, brightness, compression) and match those numbers. Don't pick a voice by genre instinct. A strong default for faceless story content is a **young, bright, fast storyteller** (~220 Hz, ~260 wpm, ~0.2 s gaps, dry and compressed), not a deep, slow trailer narrator. Never clone a real creator's voice; build an original synthetic voice in the same register. Every TTS take gets a transcription QA pass before it ships. Full method, numbers and failure modes: [references/voice-over.md](references/voice-over.md).

## 4. ffmpeg recipes (run via Bash; quote paths)

```bash
# Vertical 9:16 crop from 16:9 (center)
ffmpeg -i in.mp4 -vf "crop=ih*9/16:ih,scale=1080:1920" -c:a copy out_vertical.mp4

# Detect silences (then cut the segments with a script)
ffmpeg -i in.mp4 -af silencedetect=noise=-35dB:d=0.4 -f null - 2>&1 | grep silence_

# Burn subtitles (SRT) with a readable style
ffmpeg -i in.mp4 -vf "subtitles=subs.srt:force_style='Fontsize=14,Outline=2,Alignment=2,MarginV=380'" out_subs.mp4

# Loudness normalize for social
ffmpeg -i in.mp4 -af loudnorm=I=-14:TP=-1.5:LRA=11 -c:v copy out_norm.mp4

# Contact sheet to review pacing
ffmpeg -i in.mp4 -vf "fps=1/3,scale=270:-1,tile=6x3" -frames:v 1 sheet.jpg
```

For captions: transcribe locally with `faster-whisper` (word timestamps) → write SRT/ASS → burn in. Keep 1–4 words per caption, highlight the power word.

## 5. Code-drawn animation and motion graphics

You can draw animation with code (no AI-video credits): write a self-contained HTML/Canvas/SVG page (or a Remotion/Python script) that is **seekable by time**, render frames headlessly (e.g. Playwright screenshots or `ffmpeg` image sequences) and encode with ffmpeg.

Useful explainer styles to offer:
- **Stick-figure explainer:** characters plus captions plus voice-over
- **Minimal graphics:** shapes and moving dots explaining a concept
- **Animated chart:** a bar or line chart that builds itself from the user's numbers
- **Map route:** an animated path between two places
- **Exploded product view:** parts separate and label themselves
- **Kinetic-word explainer:** a dark background with one accent color. Show 1–3 spoken words at a time, with the keyword in big bold or script type, and thin line icons. One metaphor diagram grows step by step and returns as a recap.
- **Animated documentary:** flat cartoon characters in warm sets, cut with document, money and chart inserts. A true story is told faceless, and one prompt goes from script to finished video.
- **3D story short:** a real 3D scene built in code (clay-look world, simple characters, a moving camera), told as a short story with a hook and a twist.
- Recipes for these three are in [references/animated-styles.md](references/animated-styles.md).
- **Talking-head overlays:** floating glass panels, a ticking checklist beside the speaker, a spotlight (darken the background), an editing-timeline playhead, orbiting thumbnails, match cuts on a locked word

Process: style reference (ask for 1–3 images or a frame) → shot list with durations → build scene by scene → render a low-res preview contact sheet → fix → final render at 1080×1920 at 30 fps.

For AI-generated video, the Blender + MCP workflow lets you block the camera and character motion as a 3D scene, render it, then use it as a motion reference in a video model. Suggest it when precise camera control matters.

If specialist skills exist in the session (`motion-effects`, `svg-animation`, `kinetic-typography`, `chart-animation`, `explainer-video`, `short-form-video`, `historical-mystery-animator`), hand the matching piece to them. For a history or mystery documentary in 2D cutout style, `historical-mystery-animator` brings a Cairo character rig, period sets and evidence labels.

## 6. Editing for retention (review pass)

- Cut every pause and every breath that isn't a beat. Speed to value.
- A visual change every 2–4 s in short form (cut, zoom, graphic, B-roll).
- The first frame must already show the hook visual. No logo intros.
- Sound-off test (text and visuals tell the story) and eyes-closed test (audio tells the story).
- End fast after the CTA, or loop back to the start.

## Optional AI tool stack (suggest only if asked)

Script and story: Claude. Images: Nano Banana / Midjourney. Video: Veo, Kling, Seedance. Avatar: HeyGen. Voice and SFX: ElevenLabs. Music: Suno. Audio rescue: Adobe Podcast Enhance. DM funnels: ManyChat. Email: Beehiiv. Speech-to-text: Wispr Flow.
