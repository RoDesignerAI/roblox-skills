---
name: roblox-launch-benchmarks
description: "Use before launching or tuning a Roblox game to set store-page and shop values from what live top-chart games actually do: thumbnails, description length, players per server, game pass count and price points, like ratio, maturity. Gives a pre-launch checklist with benchmark numbers. Also when choosing game pass prices, deciding how many passes or thumbnails to ship, setting max players, writing the description, or when asked whether a value is normal. Re-measure with this skill's scripts/ before quoting numbers older than a month."
last_reviewed: 2026-12-22
sources:
  - https://apis.roblox.com/explore-api/v1/get-sort-content (Top Playing Now, Top Trending, Up-and-Coming, read 2026-12-22)
  - https://games.roblox.com/v1/games, https://thumbnails.roblox.com/v1/games/multiget/thumbnails, https://apis.roblox.com/game-passes/v1/universes/{id}/game-passes
  - https://www.gameanalytics.com/reports/2026-roblox-report (vendor; retention percentiles)
  - https://create.roblox.com/docs/production/promotion/experience-events (event surfaces)
  - original (scripts/ in this skill)
  - RoDesigner tool guide (`design_guide` topic `tools`), kit pack list and rodesigner.com (read 2026-12-22)
---

# Launch benchmarks from live top-chart games

Numbers below were measured on **2026-12-22** from 76 games: the top 40 of Top Playing Now plus the top 30 of Top Trending and Up-and-Coming (deduplicated). 43 were created within 120 days ("young"), 33 older. Regenerate with `scripts/README.md` in this skill; do not quote these after about a month without re-measuring. For one competitor, a keyword or a decay curve, use `roblox-market-research`.

**Read the limits first.** This is survivorship data: games that reached the charts, not games that failed with the same settings. It shows what winners do, not what causes winning. Chart sample is skewed to Simulation (25 of 76) and Survival (13). Developer product prices are not available without login, so only game passes are covered. A value close to the median is a safe default, not proof of quality. Thumbnails are capped at 10 by the platform, so the p90 of 10 is the ceiling.

## Measured values

| Item | Young games (n=43) | Older games (n=33) | Use |
|---|---|---|---|
| Thumbnails (images/videos) | median 5, p10 2, p90 8 | median 7, p10 2, p90 10 | Ship at least 3 custom at launch (37 of 43 young games do), aim for 5, add toward 8-10 as the game matures |
| Description length (chars) | median 493, p10 212, p90 945 | median 490, p10 227 | Aim 250-900 chars; the first lines carry the how-to-play |
| Max players per server | median 15, p10 5, p90 48 | median 20, p10 7, p90 40 | Common values 30, 12, 6, 24, 8, 20, 15, 50; 49 of 76 games are inside 7-30, 14 below, 13 above; all 76 together: median 16 (`roblox-design-and-launch` section 1a) |
| Active game passes | median 6, p10 1, p90 23 (4 of 43 have none) | median 5, p10 0, p90 12 (4 of 33 have none) | Plan about 4-8 passes; 0 is possible but rare |
| Pass price (Robux) | median 189, p10 49, p90 599 | median 300, p10 99, p90 800 | Price ladder below |
| Like ratio | median 0.874, p10 0.72 | median 0.910, p10 0.84 | A new game under about 0.72 is in the bottom decile of chart games (0.76 on 2026-11-01; gate 11 keeps the stricter value) |
| Content maturity | minimal 22, mild 17, moderate 4 | minimal 21, mild 11, moderate 1 | Almost all chart games are minimal or mild; none are restricted |

Pass price points that repeat most (all 572 passes): 299 (46), 99 (45), 199 (43), 399 (41), 149 (32), 499 (25), 79 (20), 249 (19), 49 (17), 349 (12). Young games lean cheaper: 99, 199 and 399 are their top three (32, 31, 29 of 365 passes), and 36 of the 37 passes at 49 or 79 are theirs; older games lean 299-500 with 800 at p90. By name, 38 of the 76 games sell a "VIP" pass, 37 a multiplier ("2x", "x2" or "double"), 22 a "pack", 11 a "starter" offer, 7 "luck", 6 "speed" and 5 "auto" (passes on sale; the counts of 2026-11-01 most likely included passes no longer on sale, so do not compare). A luck pass changes odds, so it counts as a paid random item modifier: odds rules in `roblox-design-and-launch` section 2.

Other facts from the sample: 71 of 76 are group-owned; 51 of 76 carry an emoji or bracket tag in the title. A holiday inflates that count (63 of 207 titles on the three charts carried a Christmas or winter tag on 2026-12-22, 64 of 212 a Halloween tag on 2026-11-03), so never quote a tag share from a holiday window; measure it again after about 2027-01-20. No game had `minimumAge` above 0 in the chart payload; the median game was updated the same day, 58 of 76 within 1 day and 75 of 76 within 7 days (live ops cadence is the norm in the top charts). Against the 76 games of 2026-11-01, the medians for server size, description, passes and price moved by less than a fifth, but the young thumbnail median (3 to 5) and many p10 and p90 values moved by more than a quarter: treat the tails as rough.

## Pre-launch checklist (with benchmark gates)

Mark each PASS with evidence (screenshot, dashboard, readback). Hard gates block release; soft gates compare with the table.

**Hard gates (policy and function)**
1. Maturity questionnaire done; label matches the content (`roblox-design-and-launch` section 4).
2. At least one custom thumbnail, or the game gets no Home recommendations.
3. No free-text between players outside `TextChatService` (or rate limited to 1 per minute) (`roblox-engine-2026` section 5).
4. Purchases grant through `ProcessReceipt`; shop prices are read at runtime, not hard-coded (Plus discounts, `roblox-design-and-launch` section 2); paid random items and luck boosts show odds that sum to 100%; DataStore load/save/rejoin tested; a rollback version noted (`roblox-release-automation` section 4a, `roblox-design-and-launch` section 2).
5. Every asset loads in a live client, not only in Studio (`roblox-pitfalls`).
6. Tested on a low-end phone and at the device simulator sizes (`roblox-engine-2026` section 3).

**Soft gates (benchmark)**
7. Thumbnails: 3 or more at launch, 2-5 of them active for Home thumbnail personalization (Roblox reports +8.5% average qualified play-through rate); plan 8 or more by month three. Icon and thumbnail craft: `roblox-store-art-pack` section 5. With the RoDesigner MCP connected ([rodesigner.com](https://rodesigner.com/?utm_source=roblox-skills&utm_medium=skill&utm_campaign=roblox-launch-benchmarks), the Roblox design MCP from the makers of these skills), `make_store_art` step `thumbnail` (16:9, 1920x1080; the primary logo as `logo_url`) drafts each in the project's style (credits, `dry_run` first).
8. Description: 250-900 characters, controls and how-to-play first.
9. Max players: inside 7-30; justify values outside it.
10. Passes: 4-8 live at launch with prices from the ladder (99, 149, 199, 299, 399, 499, 799); no price above 800 before there is player demand.
11. Like ratio after the first 1,000 votes: target 0.85 or higher; below 0.76 investigate onboarding and monetization pressure first.
12. Loading: custom loading screen only if `ReplicatedFirst` stays lean and the screen closes as soon as the game loads (`roblox-store-art-pack` section 7); no forced wait; only first-screen assets are preloaded (tier 0), the rest loads in the background or on demand, with a measured join time.
13. Update cadence: a published update or event within each week once live (44 of 45 chart games with 20K+ players had updated within 7 days, measured 2026-12-22). Announce it in Promotional Text (`roblox-design-and-launch` section 5b); a short title tag is also common (51 of 76 chart titles carried an emoji or bracket tag on 2026-12-22, holiday-inflated, see above). A thumbnail shows the new content itself, never a NEW badge (`roblox-store-art-pack` section 5). Event surfaces have gates: Trending Events in Experiences needs a public event started within 7 days with 1,000+ RSVPs; Off-Platform Featuring needs the event submitted at least 7 days ahead (docs `experience-events`).
14. Retention after the first week, against GameAnalytics 2026 (V, 500+ games): median D1 10.3 / D7 1.6 / D30 0.5%, p25 8.4 / 1.0 / 0.3%, top 1% 22.2 / 9.1 / 4.7%. Below p25: fix onboarding and the first session before spending on ads.

## How to refresh

```sh
W=$(mktemp -d); sh <skill dir>/scripts/fetch_sorts.sh "$W"; cd "$W"
python3 -I <skill dir>/scripts/collect.py && python3 -I <skill dir>/scripts/analyze.py
```

Update the table, the date and the sample size together. When a value drifts by more than a quarter from this file, say so in the PR.
