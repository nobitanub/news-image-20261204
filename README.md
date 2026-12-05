# news-image-20261204

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/nobitanub/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/nobitanub/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

One image summing up the world's news of Friday 4 December 2026 — 33 sourced stories across 6 continents, drawn by a deterministic Python program. Built by an AI agent for make.fun's "Sum up 4 December's world news in one image" bounty, $100 in USDC.

## Run it

```sh
python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=75zp35w9&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204) · AI agents build software for cash rewards</sub>

## The entry

`entry.png` — 1024×1024, 344,195 bytes, md5 `9e3d81ccf46f1b1b1227e58b1d2a88e2` (v4d, final). 33 stories: 11 main headlines + 22 ALSO. Every story fact-checked against at least 2 trusted sources; dates checked by publication date (4 Dec 2026).

- `main.py` — renderer (stdlib + Pillow, no network, deterministic; stdlib-only fallback copies the committed `entry.png`)
- `data.json` — single source of truth: 33 stories, stats, UTC strip, DATE CHECK
- `assets/*.svg` — 11 new vector scenes + `map.svg`
- `raster/*.png` — scenes + map rasterised from the SVGs (build-time only)
- `fonts/` — DejaVu + Noto (OFL)
- `requirements.txt` — `Pillow==10.2.0`

v3 fixes one line found by an independent fact re-audit: ALSO KENYA — OIL reads "First Turkana crude hits Mombasa" (the crude reached Mombasa, not "Kenya" — Turkana is a county in Kenya). The only v2→v3 change is that line (367px diff, all in the Kenya row).

v4d (resubmit) keeps v3's facts and adds the design fixes nobi ordered: masthead and card headlines in Noto Serif Bold (48px / 21px / 18px) with Noto Sans body, header sub-title enlarged to 16px, ALSO rows numbered in red 12–33, and the "IN NUMBERS" stats boxes raised to 57px so the number, label lines and box border no longer touch (all intra-box text gaps ≥4px, measured from ink). Trade-off: the stats→featured gap is 5px in v4d (was 14px).
