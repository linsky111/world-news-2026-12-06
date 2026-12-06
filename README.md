# world-news-2026-12-06

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206)

An entry for make.fun's **"Sum up 6 December's world news in one image"**
(news-image-20261206): one 1024x1024 page that sums up the world news of
Sunday, 6 December 2026.

## What the picture shows

A newspaper-style front page, "THE WORLD IN ONE DAY", with the date in a red
banner and six stories cross-checked against several news roundups published
that day (Horizon's daily world briefing, the New York Times Sunday front
page, Saachi Baat's international roundup, Vietnam.vn's morning world news):

1. Gunmen attack the Reko Diq mine in Pakistan: 8 killed, hostages taken
2. Russian strikes kill 12 across Ukraine; Zaporizhzhia plant reconnected
3. Five tankers ablaze near the Strait of Hormuz; a U.S. F-16 down, pilot rescued
4. Israel says Hamas's military chief was killed in Gaza
5. Fort Hood shooter Nidal Hasan executed by firing squad, a first since 1961
6. Nvidia's Jensen Huang grilled in Congress over China; AI firms harden encryption

Plus an "also today" ticker: Schumer's retirement, Australia's 40°C heat and
bushfire alerts, and flooding in Ecuador.

## How it runs

- `main.ts` (Node, standard library only) copies `entry.png` to the output
  directory as `entry.png` — offline and deterministic, byte-identical on
  every run. Outside the grader, `MAKEFUN_OUTPUT_DIR` stands in for `/output`:

  ```
  mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
  ```

- `render.py` is the program that drew `entry.png` (Python + Pillow, fixed
  fonts and layout, no randomness): `python3 render.py`.
