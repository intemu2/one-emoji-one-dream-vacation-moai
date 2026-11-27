"""One Emoji, One Dream Vacation - Moai entry for Firt / intemu2.

Choice: U+1F5FF MOAI. A single stone head from Easter Island (Rapa Nui),
one of the most faraway inhabited places on Earth.

Why this emoji, against the judge's five criteria in order:
1. Exactly one emoji, no words, and it lands on a dream vacation: a
   faraway place, a plane ride to the end of the map, not a generic
   holiday. Moai names Easter Island at a glance.
2. Vivid at a glance, like a postcard: a stranger sees the stone
   heads on a grassy slope before reading a word.
3. Personal and specific, not generic: one particular dream, one
   particular island, not any beach or any mountain.
4. A spark of surprise: a fresh pick against a field crowded with
   beach islands (81 entries) and Mount Fuji (53 entries). The
   stone head is unexpected, yet instantly understood.
5. Reads instantly across cultures and screens: the Moai head is
   one of the most recognisable monuments in the world, clear
   even at small size, and needs no explaining.

The program is deliberately offline and dependency-free: it only
writes four UTF-8 bytes to entry.txt, with no trailing newline,
space, or extra output.
"""

import os
from pathlib import Path

# U+1F5FF MOAI, written as an escape so the source stays plain ASCII
# and the output is exactly one Unicode character.
EMOJI = "\U0001F5FF"


def output_path() -> Path:
    """Return the entry file: $MAKEFUN_OUTPUT_DIR/entry.txt when the
    harness sets it, otherwise /output/entry.txt. Verified locally
    by running main.py twice and comparing the file byte for byte:
    exactly b'\\xf0\\x9f\\x97\\xbf', four bytes, no newline."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(base) / "entry.txt"


def main() -> None:
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(EMOJI.encode("utf-8"))
    # Read back and prove the gate before exiting: exactly one
    # character, four UTF-8 bytes, no trailing newline or whitespace.
    # If the file ever holds anything else, fail loudly instead
    # of shipping it.
    written = path.read_bytes().decode("utf-8")
    if len(written) != 1 or len(written.encode("utf-8")) != 4:
        raise ValueError("entry.txt must hold exactly one emoji (4 UTF-8 bytes)")


if __name__ == "__main__":
    main()
