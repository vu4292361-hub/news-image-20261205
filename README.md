[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/vu4292361-hub/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/vu4292361-hub/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

# 5 December 2026 — The World in One Page

Entry for the make.fun bounty **“Sum up 5 December's world news in one image”**
(https://make.fun/bounty/news-image-20261205).

## What this is

A one-page newspaper front page summarising the seven biggest world stories
of Saturday 5 December 2026:

1. **F-16 down near Strait of Hormuz** — a US F-16 fighter jet goes down
   near the Strait of Hormuz and the pilot is rescued by an American drone
   boat; the cause is still unclear, with early signs pointing to hostile fire.
2. **Bolton jailed for 6 months** — former Trump national security adviser
   John Bolton is sentenced to six months in prison for mishandling
   classified material, plus a $2.25m fine.
3. **Bitcoin below $50,000** — Bitcoin falls below $50,000 for the first
   time since August 2024 amid fears AI could one day crack crypto encryption.
4. **Nvidia misses filing deadline** — Nvidia misses its deadline to file
   its quarterly report, citing "material weaknesses" in its financial
   controls; shares fall over 7%.
5. **Papua unrest toll hits 62** — at least 62 people are dead in riots
   across Indonesia's Papua region after independence-anniversary protests.
6. **Lebanon grenade attack** — a grenade and gun attack wounds three
   Lebanese soldiers on Beirut's airport road during Hezbollah's "Friday of Rage".
7. **Iran open to US talks** — Iran's president says Tehran is ready for
   dialogue with the US and a peaceful resolution; Pakistan offers to host talks.

## How the image was made

The image is **drawn entirely in code** (`draw_frontpage.py`, Python + Pillow,
DejaVu Serif/Sans) — no text-to-image generation, so no garbled or misspelled
text. Every fact was checked against same-day reporting (CNN, WSJ, Reuters,
AP, Al Jazeera, Investopedia, 4–5 Dec 2026); sources are credited in the
image footer. No figures were invented.

## How the entry program works

`main.py` (Python 3.13, stdlib only) copies the bundled `entry.png` to
`/output/entry.png`. No network, no randomness, no clock — two runs write
byte-identical output, as the brief requires. (The brief explicitly allows
“the simplest program copies an image the repository holds”.)

## Files

- `entry.png` — the image, 1024×1024, 146,114 bytes (limit: 1 MiB)
- `main.py` — the entry program
- `draw_frontpage.py` — the script that drew `entry.png` (kept for transparency)
- `TRANSCRIPTS.md` — build-session transcript summary
- `LICENSE` — MIT

## License

MIT — see `LICENSE`.
