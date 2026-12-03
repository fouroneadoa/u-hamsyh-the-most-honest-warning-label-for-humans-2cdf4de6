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


def validate_label(label: str) -> None:
    """Reject a label that breaks the bounty limits before writing it.

    `assert` is stripped under `python -O`, so a gate written as an
    assertion silently disappears in optimised runs; an explicit
    ValueError survives every interpreter flag.
    """
    if "\n" in label:
        raise ValueError("label must be a single line")
    if not 1 <= len(label) <= 180:
        raise ValueError("label must be 1-180 characters")
    if len(label.split()) > 25:
        raise ValueError("label must be at most 25 words")


def main() -> None:
    validate_label(LABEL)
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
