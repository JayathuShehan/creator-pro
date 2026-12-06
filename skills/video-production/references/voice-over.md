# Voice-over: matching a reference sound

Lessons from producing an animated short series where four voices were rejected before one matched. Follow this order and don't guess.

## 0. Let the user hear and choose early

Numbers can match the reference and the user can still hate the voice. If a voice is rejected twice, stop tuning blind:
- Render a **numbered sample menu**: the same 2–3 sentences from the script, read by 15–25 candidate voices. Cover all the local TTS voices, male and female, plus any expressive engine.
- Deliver it as one video with a big "#N" card per sample, plus separate numbered MP3s, and let the user pick.
- After they pick, render one episode per chosen voice so they can compare. Keep the processing light.

In practice, a plain clean voice the user chose beat every heavily processed "matched" voice.

## 1. Measure the user's reference before choosing a voice

If the user gives example videos, analyse **all** of them first. Don't analyse just one, and don't rely on your idea of the genre. Extract the audio and measure:

| Metric | How | What it tells you |
|---|---|---|
| Median pitch + range | `librosa.pyin` (fmin 60, fmax 500) on voiced frames | Voice age/register. ~110–130 Hz = deep adult narrator; ~200–230 Hz = young/bright storyteller |
| Speaking rate | faster-whisper word timestamps: words ÷ summed word durations × 60 | ~200 wpm = measured; ~260 wpm = quick-fire storyteller |
| Sentence gap | median gap after words ending in `. ? !` | 0.2–0.3 s = punchy; 0.6–0.9 s = suspense trailer |
| Brightness | median spectral centroid | ~1.0 kHz = dark/warm; ~1.7 kHz = bright, forward |
| Dynamics | ebur128 LRA on the video + speech-frame dB spread | LRA ~3 = heavily compressed "phone-speaker" sound |

**Don't use a naive autocorrelation pitch tracker.** It makes octave errors on expressive or breathy speech. Use pYIN.

Also read the *style* from the transcript: person (first-person "I'm Max" vs "you"), tone (deadpan, absurd, dramatic), and how lines end.

## 2. The two styles seen so far

| Style | Pitch | Rate | Gaps | Sound | Use when |
|---|---|---|---|---|---|
| **Storyteller** (the most-requested faceless style) | ~220 Hz, young, bright | ~260 wpm | 0.2–0.26 s | dry, bright (+3 dB at 3.5 kHz), compressed to LRA ~3–4 | first-person absurd-world stories, POV series, Roblox/3D toon style |
| Trailer | ~125 Hz, deep | ~200–230 wpm | 0.6–0.9 s + breaths | reverb, wide dynamics | only if the user asks for dramatic or cinematic |

A deep, slow trailer narrator was rejected as wrong for this format. **Default to the storyteller style** unless a reference says otherwise.

## 3. Local pipeline that works (no paid APIs)

- **Engine:** Chatterbox TTS (its own venv with torch + CUDA; it runs on a 4 GB RTX 2050). Kokoro alone sounds clean but flat. Use Kokoro only as the *source of the voice prompt*.
- **Voice prompt:** a synthetic Kokoro voice reshaped toward the target register. Example for the young voice: `am_liam` → `rubberband=pitch=X:formant=preserved` then `asetrate=44100*1.10,aresample=44100,atempo=1/1.10` (lifts formants ~10% so it sounds younger).
- **Never clone a real creator's voice** from their video. Match register, pace and sound instead.
- **Per-line emotion tags** in the script (`[curious] [tense] [urgent] [whisper] [reveal] [question] [calm]`) map to Chatterbox `exaggeration`/`cfg_weight`. Storyteller: exaggeration 0.45–0.8, cfg 0.45–0.55.
- **Generate each beat's full line as ONE clip** (not sentence by sentence) for the storyteller style. Short fragments like "No men." and "Your phone." came out as nonsense on all 4 tries when generated alone. As one line they're clear, and the flow sounds natural. Split caption timing by text length.
- **Speed and sound in post:** whole-line generation already runs at ~255 wpm, so only rubberband `tempo=1.04:formant=preserved` is needed (×1.18 overshot to 302 wpm and blurred words), highpass 90 Hz, +3 dB at 3.5 kHz, a little reverb (0.03), compressor (threshold −26 dB, ratio 4), then two-pass loudnorm to −14 LUFS with LRA 4.

## 3b. Premium path: ElevenLabs (when the user asks for the best voice)

- Check credits first, and get a cost estimate before generating. A 60 s script costs about 1,000 credits per take on eleven_v4. Make 2 takes and pick one.
- Pick a library narrator that fits the brief (for example "deep cinematic documentary"). Never clone a real creator's voice.
- **Generate the whole script as ONE take**, one beat per line with an emotion tag in square brackets ([intrigued], [leaning in], [stunned], [playful]). Per-line takes lose the natural flow between lines.
- Keep the take's pacing. Transcribe it with word timestamps, find where each beat starts (align script words to the transcript words with difflib), and time the scenes from the take. Don't cut it into clips with new gaps.
- Anchor hits and scene events to **words** ("@billion"), not fixed seconds, so swapping the voice never breaks sync.
- **Blind-test before switching engines.** Render the same video with each voice, label the files A/B at random, save the answer key unopened, and let the user pick. In our test the user chose ElevenLabs over local Chatterbox (4 GB GPU, Kokoro voice prompt). Use local voices for drafts and timing tests, and ElevenLabs for finals.
- When trimming local takes, trim by silence, not at whisper's last matched word. Number words ("forty one dollars" → "$41") don't match, and the cut clips the end of the line.
- Pick between takes on long pauses (silencedetect) and on whether every word was read. Then mix as usual: light compression, a ducked music bed, and loudness at −14 LUFS.

## 4. Chatterbox failure modes (always QA)

- **Check every take with whisper.** Trim trailing babble at the end of the last expected word +0.12 s. Retry bad takes with a new seed (up to 4 tries) and keep the best.
- **Normalise numbers** before comparing: whisper writes "Day 2", "4 billion", "100". Without this you cut off the final word.
- **One-word sentences garble** ("Yours." became "Yolders"). Write at least 2 words per sentence.
- **Pitch guard:** reject takes whose pYIN median is outside the style's range. High exaggeration or dramatic voice prompts push the voice into a different register.
- **Dramatic per-emotion voice prompts** (prompt clips performed with exaggeration > 1) made the voice jump an octave and broke words. Don't use them.
- **Setup:** cbenv needs `setuptools<81` (the perth watermarker imports `pkg_resources`).

- **Keep SFX off the words:** a glitch or whoosh at offset 0 masked a whispered first line ("But not…"). Put sound effects between words or after the line.

## 5. Final check before sending

Transcribe the finished MP4 and compare it with the script. Measure LUFS (≈ −14). Measure the voice's median pitch, wpm and sentence gap against the reference numbers, and report them to the user side by side.
