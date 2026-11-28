"""Entry point for news-image-20261128.

Builds the 1024x1024 front-page poster for Saturday 28 November 2026 and
writes it to entry.png next to this file (and to /output/entry.png when that
directory exists, as the competition harness expects). Deterministic: no
network, no timestamps, no randomness — two runs write identical bytes.
"""

import os

from gen_poster import build


def main():
    img = build()
    here = os.path.dirname(os.path.abspath(__file__))
    img.save(os.path.join(here, "entry.png"), format="PNG")
    outdir = "/output"
    if os.path.isdir(outdir):
        img.save(os.path.join(outdir, "entry.png"), format="PNG")


if __name__ == "__main__":
    main()
