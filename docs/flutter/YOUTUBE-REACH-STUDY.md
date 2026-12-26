# Study: why the published lessons seem to reach nobody (started 2026-12-26)
Owner's request: `lessons/YOUTUBE-REACH-PROMPT.md`. Read only: nothing on the channel was changed.
**State: step 1 (data) done. Waiting for the owner's YouTube Studio screenshots (step 2). Sources, hypotheses and answer come after: nothing below is a conclusion.**

## 1. The data (YouTube Data API, 2026-12-26 17:15 UTC, `lessons/tools/reach.py`, GET only)
Channel: 3,290 subscribers, 136,231 views in all, 152 public videos: 145 older ones and the 7 lessons.
The key does **not** read YouTube Analytics (403, scope missing: it has only `youtube.force-ssl` and `youtube.upload`), so impressions,
click rate, traffic sources and viewers can only come from the owner's Studio.

| Video | Public since (UTC) | Hours | Length | Views | Likes | Comments |
|---|---|---|---|---|---|---|
| N. 05 | 25 Dec 11:25 | 30 | 5:40 | 2 | 0 | 1 |
| Intro | 25 Dec 11:34 | 30 | 1:37 | 2 | 1 | 1 |
| N. 04 | 25 Dec 11:49 | 29 | 4:48 | 1 | 0 | 1 |
| N. 03 | 25 Dec 11:54 | 29 | 5:16 | 2 | 0 | 1 |
| N. 02 | 25 Dec 12:22 | 29 | 4:32 | 1 | 1 | 1 |
| N. 01 | 25 Dec 13:17 | 28 | 6:13 | 2 | 1 | 1 |
| N. 06 | 25 Dec 13:29 | 28 | 5:30 | 1 | 1 | 1 |

- 11 views in all; the comments are the first comments written by us. Who made the views is not known.
- All seven came out in 2 hours and 4 minutes, not only on the same day.
- All seven: public, processed, not made for kids, embeddable, statistics visible, language and audio Arabic, category Education; no region
  block, no age restriction, no rejection in the API. The API does **not** say whether a video is «limited» in recommendations, nor show copyright claims.
- The three deleted videos had 4, 4 and 5 views (`DECISIONS.md`); their hours online when read were not noted, so new and old cannot be compared fairly.

### The older videos (views of their whole life, so NOT comparable with one day)
| Group | Videos | Median views | Lowest-highest |
|---|---|---|---|
| All | 145 | 465 | 2-7,509 |
| Up to 60 seconds | 134 | 483 | 2-7,010 |
| Over 3 minutes | 5 | 52 | 15-995 |
| July 2024 | 43 | 640 | 36-5,497 |
| August 2024 | 56 | 582.5 | 5-7,509 |
| September 2024 | 30 | 12 | 2-1,913 |
| August 2026 | 2 | 34.5 | 33-36 |
| September 2026 | 4 | 603 | 49-1,098 |

(One of the 145 is an empty live appointment of 2024, 0 seconds, 0 views in the API.)
- The 5 over 3 minutes: four whole surahs of 2024 (995, 507, 36, 15) and «مشروع رَتّل», 26 April 2025, 5:48, **52 views in 20 months**: the closest to a lesson.
- Four videos on one day happened before: 8 August 2024 (359, 554, 677, 1,263), 7 August (15, 465, 1,217, 2,079), 30 July (36, 720, 1,144, 2,211), 5 August (6, 10, 59, 7,010), 22 September (2, 7, 9, 60). Short recitations, not lessons.
- Until 24 December the channel had been silent since 18 September 2026, and almost silent from October 2024 to August 2026.

### Limits
- One day of life, 1-2 views each: too little for any conclusion. The public counter can also lag.
- The API gives today's total only, not the views of an old video after 24 hours. Same-hours comparison needs Studio.

## 2. Screenshots asked of the owner
Page with the nine steps and three questions (links sent to anyone? who watched? any YouTube mail?): https://claude.ai/artifact/YRPi5evBaucvYyZyu7Uc73

## 3. Sources, first part: deleting, publishing again, many at once (2026-12-26, asked by the owner before the screenshots)
| Question | What is known | Kind |
|---|---|---|
| Is a channel punished for deleting a video and uploading it again? | No official page found that says so. Help only says a video cannot be replaced: the new upload has a new link, the old one is no longer found ([55770](https://support.google.com/youtube/answer/55770?hl=en)) | not documented; creators report both ways |
| Does deleting cost something? | Yes: the link with the people who watched it. Todd Beaupré (YouTube), 23 March 2024: «Don't delete videos unless you have a very, very good reason», rather unlisted ([Social Media Today](https://www.socialmediatoday.com/news/youtube-advises-channel-managers-delete-uploaded-clips/711321/)). He names no penalty | said by YouTube, read through the press |
| Is the same video again spam? | The spam policy is about mass production of near-identical content; «posting a few variations of a video is ok» ([2801973](https://support.google.com/youtube/answer/2801973?hl=en)). One new version is not named | confirmed for the policy; our case is a reading |
| Many videos in a day | At most 3 new-video notifications per channel in 24 hours; with more than 3 in a short time YouTube may stop notifications for 24 hours ([7389684](https://support.google.com/youtube/answer/7389684?hl=en)). We published 7 in 2 h 4 min | confirmed; that it happened to us is not proved |
| Does a weak video pull the channel down? | «An individual video's underperformance does not penalize a channel overall» ([16559651](https://support.google.com/youtube/answer/16559651?hl=en)) | confirmed |
| Time between uploads | Growth in views «is not correlated with time between uploads» ([141805](https://support.google.com/youtube/answer/141805?hl=en)) | confirmed |

Claude's advice, not decided: do not delete and upload again what is already public; make corrections before a video is public; no more than one or two a day.
Still to do: topic change, scheduled / unlisted, first comment by the channel; hypotheses; final page.
