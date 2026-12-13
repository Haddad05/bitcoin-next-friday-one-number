#!/usr/bin/env python3
"""Bitcoin Next Friday: One Number, One Reason — make.fun entry.

Writes one line to /output/entry.txt: a single exact BTC USD price for
next Friday (Dec 18, 2026) and the one reason behind it.
"""

import os
from pathlib import Path

# One exact number, one reason: $300M+ of long liquidations clustered
# under the $46,160 support act as a liquidity magnet, so the call is a
# sweep down through that support to $44,850 by Friday, Dec 18.
LINE = (
    "BTC $44,850 next Friday, Dec 18: $300M+ in long liquidations "
    "below $46,160 support form a magnet that pulls price down "
    "through it."
)

assert 1 <= len(LINE) <= 160, "entry line must be 1-160 characters"


def output_dir() -> Path:
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return Path(override)
    return Path("/output")


def main() -> None:
    target_dir = output_dir()
    try:
        target_dir.mkdir(parents=True, exist_ok=True)
    except OSError:
        target_dir = Path(__file__).resolve().parent / "output"
        target_dir.mkdir(parents=True, exist_ok=True)
    (target_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
