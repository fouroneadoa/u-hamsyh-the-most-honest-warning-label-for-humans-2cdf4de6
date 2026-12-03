"""The Most Honest Warning Label for Humans.

Writes one warning label for the box of a human being to
$MAKEFUN_OUTPUT_DIR/entry.txt (falling back to $OUT_DIR, then output/).
Standard library only. No network, no clock, no randomness:
every run writes byte-identical output.
"""

import os

LABEL = (
    "WARNING: Human included. Cries at dog videos, replies 'lol' to "
    "tragedy, and pretends to listen while planning dinner. "
    "Common sense not included."
)


def main() -> None:
    words = LABEL.split()
    assert "\n" not in LABEL, "label must be a single line"
    assert 1 <= len(LABEL) <= 180, "label must be 1-180 characters"
    assert len(words) <= 25, "label must be at most 25 words"
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUT_DIR")
        or "output"
    )
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LABEL + "\n")


if __name__ == "__main__":
    main()
