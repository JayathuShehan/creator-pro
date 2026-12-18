# Creator Pro: content creator skills for Claude Code

A skill pack that turns Claude Code into a short-form content team. A **router** reads your request and sends it to the right specialist skill. It can also chain several skills for end-to-end jobs like "make me a reel about X".

The skills were distilled from about 170 short-form creator tutorials and refined through real production work: animated 9:16 series with voice-over, sound effects and captions.

## What's inside

| Skill | Use it for |
|---|---|
| `creator-router` | Entry point: classifies the request and routes or chains the skills below |
| `content-strategy` | Positioning, audience bullseye, content pillars, posting plans, platform choice |
| `format-ideation` | Video ideas, formats, series, remixing outlier videos, the LEGO-brick breakdown |
| `hook-writing` | Spoken, text and visual hooks; a runnable hook scorer; 21 hook formulas; fixing low view ceilings |
| `script-storytelling` | Retention-focused scripts, short and long-form: voice profile, lock-in zone, re-hooks, chapters, CTA; a runtime estimator; story formats; interactive rules-horror series |
| `leads-conversion` | CTAs, lead magnets, comment-keyword funnels, turning views into sales |
| `content-analytics` | Benchmarks, retention charts, A vs B script comparison, power-word mining, audits |
| `video-production` | Shot lists, 9:16 safe zones, captions, SFX, ffmpeg recipes, code-drawn animation, voice-over matching |
| `social-distribution` | Platform-native captions, titles, hashtags, posting times, repurposing |
| `website-building` | Landing pages, opt-in pages, link-in-bio, dashboards, interactive web effects |

### Example chains

- **"Make me a reel about X"**: format-ideation → hook-writing → script-storytelling → video-production → social-distribution
- **"Plan my content for the month"**: content-strategy → format-ideation → hook-writing
- **"Launch a lead magnet"**: leads-conversion → website-building → script-storytelling → social-distribution

## Install

### Option A: as a plugin (recommended)

In Claude Code:

```
/plugin marketplace add JayathuShehan/creator-pro
/plugin install creator-pro@creator-pro
```

The skills then appear as `creator-pro:creator-router`, `creator-pro:hook-writing` and so on.

### Option B: any coding agent, with the `skills` CLI

The pack follows the open [Agent Skills](https://agentskills.io) format, so the [`skills` CLI](https://skills.sh) can install it into Claude Code, Cursor, Codex, Gemini CLI, GitHub Copilot, OpenCode and many other agents (Node.js 22.20+):

```
npx skills add JayathuShehan/creator-pro
```

- Add `-g` to install for every project.
- Use `--skill hook-writing --skill script-storytelling` to pick only some skills. Keep `creator-router` if you want automatic routing.
- Use `--list` to see what's inside before installing.

### Option C: copy the skills folder

Copy everything in `skills/` into one of these:

- `~/.claude/skills/`: available in every project
- `<your-project>/.claude/skills/`: available only in that project

## Usage

Just ask in plain language. The router picks the skills:

```
Make me a 45-second reel about why most gyms lose members in February
Write 5 hooks for a video about meal prepping on a budget
Why did this video flop? (paste stats or a transcript)
Build a landing page for my free "content calendar" lead magnet
```

Or call a skill directly, for example `/hook-writing`.

## Built-in script tools

Four small Python scripts ship with the skills. They use only the standard library and never touch the network:

- `skills/hook-writing/scripts/hookscore.py`: scores hooks on specificity, address, stakes, curiosity, contrast and brevity, with the verdict weighted toward the weakest property, and tags the hook formula. `python3 hookscore.py hooks.txt`
- `skills/script-storytelling/scripts/runtime.py`: counts the spoken words in a labelled script and estimates runtime. `python3 runtime.py script.md --sections`
- `skills/social-distribution/scripts/titlecheck.py`: checks a YouTube title and thumbnail text as one pairing: truncation at 60/40 characters, hype words, shouting, a missing number, name or date, and a thumbnail that repeats the title. `python3 titlecheck.py titles.txt --thumb "3 WORDS"`
- `skills/content-analytics/scripts/retention.py`: reads a retention export and names the single biggest leak (opening, a cliff, the middle slide), with the words spoken at each drop when given captions. `python3 retention.py retention.csv --duration 58 --srt captions.srt`

## Optional local tools

`video-production` can render and edit video locally if these are installed: `ffmpeg`, Python with Pillow and numpy, `faster-whisper` (transcription and caption QA), and optionally Kokoro / Chatterbox TTS for voice-over. See `skills/video-production/references/voice-over.md`.

## Credits

The interactive horror format summarises and adapts [rules-horror-story-skill](https://github.com/viewgum/rules-horror-story-skill) by ViewGum ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)).

## License

MIT. See [LICENSE](LICENSE).
