#!/usr/bin/env python3
"""Restart Required to Update: The Honest One-Line Popup.

Writes exactly one brutally honest popup line to /output/entry.txt.
Deterministic: no clock, no randomness, no network, no input files.
"""

import os

LINE = (
    "Restart required to install updates. Your 40 unsaved tabs and that "
    "document you were definitely about to save will be gone in 5 minutes "
    "\u2014 the update just rearranges the emoji picker."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
