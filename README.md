# World in One Day — Saturday 5 December 2026

[![make.fun](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/akbare12/news05-b477-repo/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/akbare12/news05-b477-repo/reward.svg)](https://make.fun/bounty/news-image-20261205)

A single 1024×1024 news sheet for Saturday 5 December 2026: 36 numbered
stories, 13 pictured (3 heroes + 10 cards), 7 KPI figures, a schematic
world map whose pins match the story numbers, an ALSO list carrying the
remaining numbered stories with CONFIRMED / REPORTED / CLAIM status, and
a DATE CHECK box naming the 4 December finals kept out of the leads.
Status pills follow the two-source pool: disputed items stay CLAIM,
scheduled items are never described as already done.

## Run

`python3 main.py` copies the pre-rendered `entry.png` into
`$MAKEFUN_OUTPUT_DIR` (default `out/`). Standard library only.

`python3 gen.py` re-renders `entry.png` from scratch with Pillow
(build-time only; the grader never runs it).
