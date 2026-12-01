"""Placard from 3026 — entry program.

Writes one deadpan museum wall card (a single sentence) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Pure standard library only; deterministic: identical output on every run.
"""

import os

ENTRY = (
    "The robot vacuum, a disc-shaped floor cleaner that mapped each home "
    "with a laser and returned to its dock when its battery ran low, was "
    "regularly rescued from rug tassels by the humans it was purchased to "
    "replace."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
