# The World in One Day — Friday, 27 November 2026

[![news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/contact-nathanealphi/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/contact-nathanealphi/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127)

A classic broadsheet front page summing up the world's news of
Friday, 27 November 2026 — our entry for
[news-image-20261127](https://make.fun/bounty/news-image-20261127).

Lead stories: the EU summit ends with no deal on the budget or the €45bn
Ukraine loan; Russia fires 155 drones at Ukraine overnight; a drone
strike in Kuwait kills two Italian technicians. Also inside: the Hormuz
tanker mines, the Jazan refinery strike, Hamas weighing its reply, UK
migration at its lowest since 1997, China's market rally, Spain's
election, New Zealand's hung parliament — 40 stories across 10 regions,
with a world map, a UTC time-of-day strip and a date check.

## How it is made

`tools/render.py` draws the whole page with Pillow primitives (DejaVu
Serif headlines, DejaVu Sans body) from a list of verified stories — no
photos, no network, no randomness, no timestamps. `main.py` (standard
library only) copies `assets/entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png`,
so repeated runs are byte-identical.

Rebuild the image:

```sh
python3 tools/render.py
```

## Sources

BBC, Reuters, Al Jazeera, AFP, AP, Euronews, UPI, CBC, The Guardian —
every story first reported on Friday 27 November 2026.
