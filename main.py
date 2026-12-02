#!/usr/bin/env python3
"""ROOTBOUND — Pitch a Game in One Line (make.fun).

Writes the one-line pitch (113 characters, under the 140-character cap)
to /output/entry.txt, as required by the bounty harness.

The pitch: a runaway seed grows a living maze under the player's feet.
The player prunes it, rides it, and escapes before it eats the sun —
an adventure game about a seed that will not stop growing.
"""
import os

PITCH = (
    "ROOTBOUND: A runaway seed grows a living maze under your feet "
    "\u2014 prune it, ride it, escape before it eats the sun."
)

# The bounty caps the pitch at 140 characters; guard it so a future
# edit to PITCH fails loudly instead of silently submitting too much.
MAX_PITCH_CHARS = 140


def main() -> None:
    assert len(PITCH) <= MAX_PITCH_CHARS, f"pitch is {len(PITCH)} chars, over the 140 cap"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PITCH)
    print(f"Wrote {len(PITCH)} characters to /output/entry.txt")

if __name__ == "__main__":
    main()
