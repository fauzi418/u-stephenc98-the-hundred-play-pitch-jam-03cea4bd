"""The Hundred-Play Pitch Jam: a four-line game pitch.

Writes one original game pitch in exactly four lines (Name, Hook, Core
loop, Why replay) to /output/entry.txt: at most 120 words and 800
characters, plain UTF-8 text, as the competition gate requires.
"""

import os
from pathlib import Path

# The pitch: you rule a kingdom for seven minutes a day, and every law
# you pass stays in force while you are gone. Old laws collide in new
# ways each day, so one more day always promises a funnier collapse.
PITCH = (
    "Seven-Minute Kingdom\n"
    "You rule a kingdom for exactly seven minutes a day, and every law "
    "you pass stays in force while you're gone.\n"
    "In 30 seconds: tax the bakers, ban Tuesdays, knight a goose \u2014 "
    "then watch your citizens live with it at 10x speed.\n"
    "Each day your old laws collide in new ways, unlocking factions, "
    "disasters and endings; one more day always promises a funnier "
    "collapse."
)

MAX_CHARS = 800
MAX_WORDS = 120
MIN_CHARS = 1


def main() -> None:
    text = PITCH.strip()
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise SystemExit(
            f"pitch is {len(text)} characters, must be {MIN_CHARS}-{MAX_CHARS}"
        )
    lines = text.split("\n")
    if len(lines) != 4:
        raise SystemExit("pitch must be exactly four lines")
    if any(not line.strip() for line in lines):
        raise SystemExit("pitch must not contain a blank line")
    if len(text.split()) > MAX_WORDS:
        raise SystemExit(f"pitch is over {MAX_WORDS} words")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(text, encoding="utf-8")
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
