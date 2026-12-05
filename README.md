# The Global Wire — Friday 4 December 2026

![make.fun competition](https://make.fun/badge/news-image-20261204.svg)
![rank](https://make.fun/badge/news-image-20261204/NoobCoderBigRoc/makefun-news-image-20261204/rank.svg)
![reward](https://make.fun/badge/news-image-20261204/NoobCoderBigRoc/makefun-news-image-20261204/reward.svg)

An entry for make.fun's [news-image-20261204](https://make.fun/c/news-image-20261204)
competition: *Sum up 4 December's world news in one image.*

The image is a newspaper front page, **The Global Wire**, for
**Friday 4 December 2026**. Five top stories get their own flat
illustrations drawn in code — the Sarov nuclear-centre blast, TSMC's
Phoenix groundbreaking, the Gaza stabilisation force, the Papua
unrest toll and Sydney's 39 °C heatwave — and 24 further stories run
as a three-column wire: 29 stories in all, across six continents,
spanning politics, economy, technology, climate, sport and culture.
Every story happened, or was first reported, on 4 December 2026;
[SOURCES.md](SOURCES.md) lists the dated report behind each one.

## How it runs

- `main.py` (Python 3.13, standard library only) copies the shipped
  `entry.png` to `/output/entry.png`. It runs offline and writes the
  same bytes on every run.
- `render.py` is the program that drew `entry.png`: PIL flat
  illustration and typesetting at 2x supersampling, downscaled with
  Lanczos to 1024x1024 (489,055 bytes, under the 1 MiB cap). It is
  kept in the repository as the record of how the image was made;
  the grader only needs `main.py`.

## Licence

MIT — see [LICENSE](LICENSE).
