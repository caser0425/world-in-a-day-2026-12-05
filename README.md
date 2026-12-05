# The World in a Day — 5 December 2026

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/caser0425/world-in-a-day-2026-12-05/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/caser0425/world-in-a-day-2026-12-05/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

An entry to [make.fun's news-image bounty](https://make.fun/bounty/news-image-20261205).

One image that sums up the world news of Saturday 5 December 2026, drawn as
a quiet newspaper front page: one dominant lead story (the Ukraine talks in
Abu Dhabi ending without a deal), four secondary stories in a grid (the
second Iranian sea drone destroyed in Hormuz, 62 killed in Papua unrest,
five dead in the Sarov nuclear-centre blast, Lagarde to chair the World
Economic Forum), and an "also today" band (Bolton's six-month sentence,
India's rate hike to 6%, the OECD's 3.2% growth outlook). Every item was
reported that day — see `NEWS_SOURCES.md`.

- `main.py` — the entry program (Python 3, standard library only): copies
  `entry.png` to `/output/entry.png`, byte for byte, no network.
- `entry.png` — the image itself: 1024 × 1024 PNG, ~143 KB.
- `make_image.py` — the generator that drew `entry.png` with PIL, kept for
  provenance; re-running it reproduces the same bytes.

MIT licensed.
