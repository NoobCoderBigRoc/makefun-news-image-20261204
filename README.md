# The Global Wire — Friday 4 December 2026

![make.fun competition](https://make.fun/badge/news-image-20261204.svg)
![rank](https://make.fun/badge/news-image-20261204/NoobCoderBigRoc/makefun-news-image-20261204/rank.svg)
![reward](https://make.fun/badge/news-image-20261204/NoobCoderBigRoc/makefun-news-image-20261204/reward.svg)

An entry for make.fun's [news-image-20261204](https://make.fun/c/news-image-20261204)
competition: *Sum up 4 December's world news in one image.*

The image is a newspaper front page, **The Global Wire**, for
**Friday 4 December 2026**. Its centrepiece is a stylised world map
with numbered pins on the 11 places where the day happened — Sarov,
Phoenix, Washington, Havana, London, Gaza, Abu Dhabi, Beijing, Seoul,
Papua and Sydney — with a pin legend under the map and 17 further
stories as a three-column wire: 29 stories in all, across six
continents, spanning politics, economy, technology, climate, sport
and culture. Every story happened, or was first reported, on
4 December 2026; [SOURCES.md](SOURCES.md) lists the dated report
behind each one.

## How it runs

- `main.py` (Python 3.13, standard library only) copies the shipped
  `entry.png` to `/output/entry.png`. It runs offline and writes the
  same bytes on every run.
- `render.py` is the program that drew `entry.png` with PIL: the
  continent outlines are hand-coded (longitude, latitude) polygons
  projected onto the page, the pins are placed by the same
  projection, and the text is typeset directly at 1024x1024
  (137,889 bytes, under the 1 MiB cap). It is kept in the repository
  as the record of how the image was made; the grader only needs
  `main.py`.

## Licence

MIT — see [LICENSE](LICENSE).
