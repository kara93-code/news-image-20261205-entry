# news-image-20261205 — "The Saturday World"

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/kara93-code/news-image-20261205-entry/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/kara93-code/news-image-20261205-entry/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

Entry for the [make.fun news-image-20261205 bounty](https://make.fun/bounty/news-image-20261205).

One image summing up world news of **Saturday 5 December 2026**. Built for the
make.fun contest `news-image-20261205` (free, $100 pool, deadline 7 Dec 07:00 WIB).

## What it is

A Saturday front page: masthead + stat strip, a lead story with a drawn
marble-drum ballot illustration, a diary rail of today's scheduled events, a
schematic world map with 12 numbered pins + legend, an 8-item grid of stories
reported this morning (each labelled with its own date — Friday 4 Dec), a
ticker, and a DATE CHECK strip naming earlier stories with their true dates
so they are never mistaken for 5 Dec news.

- 17 stories (6 from Saturday 5 Dec + 11 reported this morning from Friday),
  12 places pinned, 8 fields (politics, diplomacy, markets, sport, conflict,
  justice, society, environment).
- 1024x1024 PNG, 174,333 bytes (under the 1 MiB limit).
- Drawn by code (Pillow, `render.py`, dev only). No photos, no copied art.
- Entrypoint `main.py` is stdlib-only: it reads `assets/entry.png`,
  validates PNG magic + IHDR + IEND + size, and writes it to
  `$MAKEFUN_OUTPUT_DIR/entry.png` with mode 0644. No network, deterministic.

## Run

```
python3 render.py           # render assets/entry.png (dev only, needs Pillow)
MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py
```

Two runs of `main.py` produce byte-identical output
(sha256 d2e599968b181975ea585a536e6701859a8fc10ddc34b9fcd207192ea87b6606).

## DATE AUDIT — every story, its source, its date

Morning build: the day had only just started, so this submit uses only what
was verified as 5 December by 07:30 WIB, plus stories first reported this
morning and honestly labelled Friday 4 Dec. A resubmit with the full day
(particularly the Gambia result, ~6 Dec) follows if verified better.

### Saturday 5 December 2026 (lead + diary)

| Story | Source | Status |
|---|---|---|
| Gambia votes: polls 08:00–17:00 GMT, 1,146,474 voters, 1,773 stations, 7 candidates; Barrow seeks a third term | IEC Gambia / The Point / Wikipedia | OFFICIAL |
| EU observers in Banjul, led by MEP Reinhold Lopatka | Wikipedia / IEC | REPORT |
| UAE: President Mohamed bin Zayed hosts PM Kyriakos Mitsotakis in Abu Dhabi | Reuters diary | OFFICIAL |
| World Soil Day (UN, annual, 5 Dec) | UN | OFFICIAL |
| King Philippe of Belgium ends two-day Lebanon visit (met Aoun, Salam, Berri) | Official visit schedule | OFFICIAL |
| Gambia count: results expected ~6 Dec | IEC Gambia | OFFICIAL |

### Reported this morning, happened Friday 4 December 2026

| Story | Source | Status |
|---|---|---|
| Bitcoin falls below $50,000 (low ~$48,490; worst week since Nov 2022; Fear & Greed 4/100, record low) | WSJ | OFFICIAL |
| Lebanon: grenade + gunfire wound 3 soldiers at Beirut airport patrol amid Hezbollah protests | Al Jazeera (article dated 4 Dec) | REPORT |
| Chess Game 9 drawn, Sindarov leads Gukesh 5–3 (41 moves, Geneva) | The Hindu / India Today | OFFICIAL |
| Cricket: Andhra & Baroda reach Syed Mushtaq Ali Trophy final | Cricbuzz | OFFICIAL |
| RBI lifts repo rate to 6% (+50bp from 5.50%; CPI 6.09%; vote 5–1) | RBI announcement, 4 Dec | OFFICIAL |
| Gaza: rain floods refugee tents | Reports, 4 Dec | REPORT |
| Hakimi & Chawinga named African footballers of the year 2026 | CAF announcement, 4 Dec | REPORT |
| Moscow claims 900+ drones downed | Russian claim, 4 Dec | CLAIM |
| Newcastle 2–1 Man Utd; Barcelona 2–1 Atlético (played 3 Dec night, reported 4 Dec) | Match reports | REPORT |
| Maria Ressa testifies, Duterte trial day 4 | Reports, 4 Dec | REPORT |

### Excluded — not 5 December (named in the DATE CHECK strip)

Sarov blast, 3 Dec (5 dead) · Cheetah cubs born in Kuno, 4 Dec · RBI was
Friday, not today · Warren Buffett died 1 Dec · Michael Caine died 1 Dec ·
Kim–Xi summit 1 Dec · Rajya Sabha vote 177–65, 3 Dec · Alaska quake 7.5,
29 Nov · Mexico quake 6.8, 30 Nov · Nobel committee chair ousted, 2 Dec ·
China human–robot rules, 2 Dec · UAE left Sudan Quad, 2 Dec · Turkey quake
5.5, 3 Dec · Nepal flood toll 5,366 announced 3 Dec · Jensen Huang grilled
by US Senate, 3 Dec · Russian strike on Kyiv mall, 3 Dec.
