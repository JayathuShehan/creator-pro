---
name: content-analytics
description: Analyze video performance data and scripts to find out why some videos win and others flop — metric benchmarks, retention-curve diagnosis (opening leak, cliffs, slide, rewatch bumps), A vs B script comparison, hook/power-word mining, CTA analysis, competitor channel breakdowns and content audits. Use when the user shares video stats, a CSV export, a list of video links or transcripts, a retention chart or CSV, or asks "why do people stop watching", "why did this flop", "what's working on my channel", "analyze my top videos" or "audit my content".
---

# Content Analytics

Data guides *which* topics to make. Taste guides *how*. Never claim a cause from a single video. Compare groups, and say how confident you are.

## Inputs to ask for (use whatever exists)

- Per video: date, hook/first line, topic, format, length, views, likes, comments, shares/sends, saves, follows gained, skip rate or 3-second hold, average watch time, leads (keyword DMs) and revenue if tracked.
- Transcripts or scripts (a URL alone isn't enough; ask for text or an export).
- Competitor or reference videos for A vs B work.
- If a social-data MCP/connector is available in the session, use it to pull data. Otherwise ask for a CSV and parse it with Python/pandas.

## Benchmarks (Instagram-style short form, per view)

| Metric | Great | Average | Bad |
|---|---|---|---|
| Skip rate (leave < 3 s) | < 40% (< 30% elite) | 40–55% | > 55% |
| Share/send rate | > 2% | 0.75–2% | < 0.75% |
| Like rate | > 6% | 3–6% | < 3% |
| Save rate | > 1.5% | 0.5–1.5% | < 0.5% |
| Repost rate | > 0.3% | 0.1–0.3% | < 0.1% |
| Comment rate | > 1% | 0.2–1% | < 0.2% |

Importance for reach, from highest: skip rate/watch time > shares > likes > saves > reposts > comments.
- **Shares get views; saves get followers.**
- **Connected reach** (followers) rewards watch time, then likes: consensus content. **Unconnected reach** (new people) rewards watch time, then sends: surprising or contrarian content.
- The algorithm samples about 200 viewers first. Positive data gets ~10× more distribution, neutral gets another small sample, negative stays at ~200. Key signals: average watch time, engagement rate, and session share of watch time.
- For business owners, conversions per view and followers gained outrank all of the above.

## Analyses you can run

1. **Outlier scan:** compute each video's views vs the channel median. Flag anything ≥ 3× (strong) or ≥ 10× (outlier). Group outliers by topic, format, hook type and length.
2. **Winner vs loser A/B:** take the top 5 and bottom 5 (or the user's worst vs a competitor's best). Compare hook type, time-to-context, sentence length, power words, re-hook count, story structure and CTA. Look for tiny repeated differences. A single verb ("turn X into" vs "use X to") can split winners from losers. Output 3–5 concrete, testable changes.
3. **Power-word mining:** across top-performing transcripts, extract 1–3-word phrases that recur, weighted by performance and by how early they appear. Build a **power-word bank** per topic. Mine **word triggers** from comments and pain-point discussions too.
4. **Hook/format database:** classify each top video's spoken, text and visual hook and its format. Output counts and averages by type.
5. **CTA analysis:** list each CTA's attributes (keyword, magnet type, framing, placement). Compare leads per 1,000 views with and without each attribute. Use a simple significance test (e.g. Mann-Whitney or a t-test) when n allows, and say when it doesn't.
6. **Retention diagnosis:** run `python3 scripts/retention.py retention.csv --duration <seconds> --srt captions.srt` from this skill's folder (YouTube Studio: a video → Analytics → Engagement → audience retention → download; for other platforms, type the curve's points into a two-column CSV). It separates four problems with four different fixes:
   - **Opening leak:** viewers lost in the first 3 s (videos ≤ 3 min) or 30 s (longer). Healthy is under 40 points for short form and under 25 for long form. The fix is always the hook (first line + first frame), never the edit.
   - **Cliffs:** single steep drops. Each is a moment: a slow setup, a topic change with no signpost, an ad read. With `--srt` it prints the words spoken there, which makes the fix concrete.
   - **Slide:** the steady bleed across the middle. That's pacing: cut, don't rewrite.
   - **Bumps:** where the curve rises (rewatches). Report the timestamp and what was said or shown, and suggest it as a future hook.

   Hand back **the single biggest leak and one change for it**, not a list of five; give the rest only if asked. If the opening is healthy and the middle is steady, say the video is fine and the problem is packaging or topic, and hand off to `social-distribution` (title + thumbnail) or `format-ideation`.
7. **Content strategy audit:** topics, formats and script tactics ranked by performance, plus the bullseye placement of recent videos (too broad vs on-target).
8. **Channel breakdown (competitor):** best topics, signature format and visual layout, identity labels used, delivery demeanor, posting cadence.

## Method

- Load the data. Show the row count and date range. Clean obvious errors.
- Normalize metrics per view. Use medians, not means, for views.
- Group comparisons need n ≥ 5 per group. Below that, call results "directional".
- Visualize when helpful (bar charts by topic or format, scatter of hook type vs views). If the session has an artifact or dashboard tool, publish the report there.

## Reading a new YouTube channel (under ~90 days)

- **Use the lifetime window, not "last 28 days".** New channels grow in bursts while YouTube works out who they're for, so a 28-day window can land in a dip and look like decline. Judge the trend on lifetime totals (views, subscribers, impressions) before calling anything dead.
- **Split CTR by traffic source.** Suggested (next to a video someone is already watching) is a cold room: a low CTR there is normal when your video doesn't match what they just watched. Browse (the home feed) is where curious viewers are. Compare each source to itself over time, not to a single channel-wide CTR.
- **Expect a few videos to carry the channel.** It's normal for 2–3 videos to bring most of the views. The rest are the cost of finding them. Look for what the breakouts share (topic, hook, packaging) rather than averaging everything.
- **Give a breakout room.** A video that's taking off needs time to earn its next test pool. Uploading on a rigid schedule can bury it under new uploads; space uploads out while one is climbing.
- **Early CTR isn't a verdict.** Don't swap a thumbnail in the first hours because CTR looks low; YouTube may not have found the right audience yet. Change packaging only after a day or two of real impressions.
- **A/B testing on small channels:** title or thumbnail tests split already-small traffic and can run for days while the weaker option gets shown. On small channels, prefer one strong version, and change it manually if it clearly fails.
- **What moves the numbers:** packaging (title + thumbnail) and the script. Tags, upload rituals ("post it private first") and heavier editing don't fix a weak hook or a script that doesn't earn attention. After the click, satisfaction signals (keep watching, return, watch another video) decide reach, which is why some low-CTR videos still take off.

## Testing a new niche

Don't judge a niche on one video. Post a batch (for example 2 a day for 7 days, 14 videos), then ignore the best and the worst and judge the **middle**: if typical videos get traction, the niche works. One flop or one hit is noise.

## Report format

1. **Headline:** the 1–3 biggest findings in plain words
2. **Evidence:** a table or chart for each finding
3. **What to make next:** 5 specific video ideas derived from the winners (hand off to `format-ideation` / `hook-writing`)
4. **What to stop doing**
5. **Next test:** one hypothesis to test over the next 7–10 videos
