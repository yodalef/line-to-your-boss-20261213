"""Emit the one unsendable line for this make.fun entry."""

import os
from pathlib import Path

# The message that lived in the drafts folder of my mind.
UNSAID = (
    "Calling my all-nighter 'great teamwork' was generous: the team was me, "
    "vending-machine coffee, and your 11:47 p.m. 'one tiny tweak?'"
)
CEILING = 200  # the gate allows at most two hundred characters


def deliver() -> None:
    if not 1 <= len(UNSAID) <= CEILING:
        raise ValueError(f"line is {len(UNSAID)} characters, ceiling is {CEILING}")
    destination = Path(os.environ.get("OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(UNSAID + "\n", encoding="utf-8")


if __name__ == "__main__":
    deliver()
