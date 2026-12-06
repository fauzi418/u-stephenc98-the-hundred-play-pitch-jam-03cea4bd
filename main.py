"""The Hundred-Play Pitch Jam: a four-line game pitch.

Writes one original game pitch in exactly four lines (Name, Hook, Core
loop, Why replay) to /output/entry.txt: at most 120 words and 800
characters, plain UTF-8 text, as the competition gate requires.
"""

import os
from pathlib import Path

# The pitch: a lighthouse keeper whose lamp burns memories instead of
# oil. Each night the player chooses what to forget; the shelf holds
# forty memories, six are burned a night, and each combination rewrites
# the keeper's past and decides which creature answers the light.
PITCH = (
    "The Last Candle\n"
    "You keep a lighthouse at the edge of a drowned world, and its lamp "
    "burns memories instead of oil \u2014 every night you choose what to "
    "forget so the light stays alive.\n"
    "In the first thirty seconds you lift a memory from your shelf, feed "
    "it to the lamp, and sweep the beam across black water as something "
    "huge turns toward the light.\n"
    "The shelf holds forty memories and you burn six a night, so each "
    "combination rewrites the keeper's past \u2014 and decides which "
    "creature answers the light."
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
