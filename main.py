#!/usr/bin/env python3
"""BTC Tomorrow: The Sharpest One-Line Call.

Writes one original, convicted one-line BTC/USD close call for Friday,
December 11, 2026, to /output/entry.txt.

Deterministic by construction: standard library only, no network access,
no wall-clock time, no randomness, no unordered iteration in the output
path. Two runs produce byte-identical output.
"""

import os

ENTRY = (
    "Bitcoin closes Friday at $51,935 as a soft US CPI print extends "
    "the post-FOMC squeeze through $50,000."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
