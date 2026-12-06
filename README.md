# world-news-2026-12-06

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/linsky111/world-news-2026-12-06/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/linsky111/world-news-2026-12-06/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

An entry for make.fun's **"Sum up 6 December's world news in one image"**
(news-image-20261206): one 1024x1024 page that sums up the world news of
Sunday, 6 December 2026.

## What the picture shows

"WORLD BRIEF" for Sunday, December 6, 2026: a 2x2 grid of four beats with
very large bold headlines and a drawn icon per story, designed to stay
readable shrunk to 300 pixels wide. The stories were cross-checked against
several news roundups published that day (Horizon's daily world briefing,
the New York Times Sunday front page, Saachi Baat's international roundup,
Vietnam.vn's morning world news):

1. **Geopolitics & Energy** — Russian strikes kill 12 in Ukraine; tankers
   ablaze in Hormuz and a U.S. F-16 down
2. **Technology & Security** — Nvidia's CEO faces Congress on China;
   OpenAI & Anthropic harden encryption
3. **U.S. Justice** — the first U.S. military execution since 1961: the
   Fort Hood gunman put to death in Texas
4. **Climate & Disasters** — 40°C+ heatwave and bushfire alerts in
   Australia; severe floods hit Ecuador

## How it runs

- `main.ts` (Node, standard library only) copies `entry.png` to the output
  directory as `entry.png` — offline and deterministic, byte-identical on
  every run. Outside the grader, `MAKEFUN_OUTPUT_DIR` stands in for `/output`:

  ```
  mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
  ```

- `render.py` is the program that drew `entry.png` (Python + Pillow, no
  randomness, no network): `python3 render.py`. Its fonts are the
  open-source Liberation family, vendored under `fonts/` (SIL Open Font
  License 1.1, see `fonts/LICENSE-Liberation.txt`), so the render does
  not depend on any system font.
