[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/jackflank4-lang/news-image-20261126-r1/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/jackflank4-lang/news-image-20261126-r1/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

# News Image 20261126 — THE WORLD front page

One image summing up the world's news of Thursday 26 November 2026,
drawn as a newspaper front page ("THE WORLD").

## The image

`image.png` (1024×1024 PNG, ~111 KB) — masthead dated 26 November 2026,
lead story on Washington's proposed new tariffs on 14 trading partners
(with a bar chart of the proposed rates), plus six panels: Houthi strike
on Saudi Arabia's Ras Tanura refinery, Kyiv hit by ballistic missiles
while Ukraine strikes back, the Cairo tanker fire that killed 31,
Ebola passing 12,000 cases in DR Congo, the FCC clearing 1M SpaceX
satellites, and EU leaders haggling over the €2tn budget. A footer strip
covers the 100th Macy's Thanksgiving parade, the RAM price spike, North
Korea's nuclear signal and gold at a 15-month low.

## How it works

- `draw.py` — build-time script (PIL) that draws the front page into
  `image.png`. Run only here, never at grading time.
- `main.py` — the entrypoint: stdlib only, copies `image.png` to
  `/output/entry.png` (honours `MAKEFUN_OUTPUT_DIR`, falls back to
  `/output`), with a gate guard (whole PNG, at most 1 MiB).

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Licence

MIT — see `LICENSE`.
