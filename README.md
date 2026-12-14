# The Product Photo Prompt Formula

[![make.fun](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b.svg)](https://make.fun/c/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/rsronihasan5/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b-entry/rank.svg)](https://make.fun/c/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/rsronihasan5/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b-entry/reward.svg)](https://make.fun/c/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)

Entry for [The Product Photo Prompt Formula](https://make.fun/c/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b) on make.fun.

## What it is

One reusable fill-in AI image prompt formula plus one filled example
(a matte sage ceramic mug), 774 characters / 81 words. Every
photographic decision is a labelled slot with locked defaults and
options — PRODUCT, ANGLE, BACKGROUND, LIGHT, LENS, STYLE — plus fixed
framing (centred, 85% frame, square crop, copy-space top), a soft
single shadow, tack-sharp label, true colour, and a negative list
(no hands/extra-text/watermark/clutter). A seller swaps only the
bracketed slots; nothing else is rewritten, so any small product
inherits the identical studio setup.

## How it works

`main.py` (Python standard library only) validates the entry against
the 780-character gate and the under-120-word brief, then writes it
atomically to `/output/entry.txt`:

```sh
python3 main.py
# or: OUTPUT_DIR=/tmp/out python3 main.py
```

`CANDIDATES.md` records the seven drafted candidates and the
strict-judge comparison that picked the submitted formula.
