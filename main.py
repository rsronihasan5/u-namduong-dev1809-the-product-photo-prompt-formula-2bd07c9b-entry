#!/usr/bin/env python3
"""Write the product-photo prompt formula to /output/entry.txt.

Stdlib only, deterministic. The entry is one reusable fill-in template
plus one filled example, under the 780-character gate and under the
120-word brief limit; both are validated before anything is written.
"""

import os
import sys

ENTRY = (
    'Swap only [slots]: "Studio e-commerce photo of '
    "[PRODUCT:material+colour+finish], "
    "[ANGLE:45\u00b0 three-quarter/straight-on/top-down], centred, 85% frame, "
    "on [BACKGROUND:seamless-white/pastel/lifestyle surface], "
    "lit by [LIGHT:softbox 45\u00b0 left+bounce-card right/window daylight], "
    "soft single shadow, shot [LENS:85mm f/8 ISO100/50mm f/5.6], "
    "tack-sharp label, true colour, [STYLE:minimal-premium catalogue], "
    "no hands/extra-text/watermark/clutter, square crop, copy-space top.\" "
    'EXAMPLE: "Studio e-commerce photo of matte sage ceramic mug, '
    "45\u00b0 three-quarter, centred, 85% frame, seamless warm-white, "
    "softbox 45\u00b0 left+bounce-card right, soft single shadow, "
    "85mm f/8 ISO100, tack-sharp glaze, true colour, "
    "minimal-premium catalogue, no hands/text/watermark, square crop, "
    'copy-space top."'
)

MAX_CHARS = 780
MAX_WORDS = 119


def check(text):
    """Fail loudly instead of writing an entry the gate would reject."""
    if not text.strip():
        raise ValueError("entry is blank")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, gate allows {MAX_CHARS}")
    words = len(text.split())
    if words > MAX_WORDS:
        raise ValueError(f"entry is {words} words, brief allows under 120")


def main():
    check(ENTRY)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    # Atomic replace: a crash mid-write never leaves a truncated entry,
    # and the output directory itself is never removed.
    tmp = target + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    os.replace(tmp, target)
    return 0


if __name__ == "__main__":
    sys.exit(main())
