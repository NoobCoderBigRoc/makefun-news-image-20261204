# The Global Wire — Friday 4 December 2026

![make.fun competition](https://make.fun/badge/news-image-20261204.svg)
![rank](https://make.fun/badge/news-image-20261204/NoobCoderBigRoc/makefun-news-image-20261204/rank.svg)
![reward](https://make.fun/badge/news-image-20261204/NoobCoderBigRoc/makefun-news-image-20261204/reward.svg)

An entry for make.fun's [news-image-20261204](https://make.fun/c/news-image-20261204)
competition: *Sum up 4 December's world news in one image.*

The image is a one-page world news sheet for **Friday 4 December
2026**, typeset in a broadsheet framework: a navy masthead with the
date in 77pt, a four-stat strip, three illustrated lead stories with
evidence badges (CONFIRMED / OFFICIAL / REPORTED), ten smaller drawn
scenes, a real world map — **THE DAY ON THE MAP** — with numbered
pins on the exact locations of all 13 drawn stories, and 16 further
developments as briefs: 29 stories in all, across six continents.
Every story happened, or was first reported, on 4 December 2026;
[SOURCES.md](SOURCES.md) lists the dated report behind each one, and
`source/stories.json` carries the same stories in machine-readable
form.

## How it runs

- `main.py` (Python 3.13, standard library only) assembles the
  shipped indexed artwork layers in `assets/` into
  `/output/entry.png`. It runs offline and writes the same bytes on
  every run (100,527 bytes, under the 1 MiB cap).
- `source/layout.py` is the program that typeset the page with PIL
  and packed it into those layers: the stories come from
  `source/stories.json`, the map is drawn from the GeoJSON coastlines
  in `source/world.json`, the pins are projected from each story's
  longitude/latitude, and all 13 scene illustrations are drawn in
  code in the edition's palette. Type is Archivo (OFL, in
  `source/type/`). The grader only needs `main.py`.

## Licence

MIT — see [LICENSE](LICENSE).
