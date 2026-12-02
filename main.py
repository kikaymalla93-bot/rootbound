#!/usr/bin/env python3
"""ROOTBOUND — Pitch a Game in One Line (make.fun).

Writes the one-line pitch (113 characters, under the 140-character cap)
to /output/entry.txt, as required by the bounty harness.
"""
import os

PITCH = (
    "ROOTBOUND: A runaway seed grows a living maze under your feet "
    "\u2014 prune it, ride it, escape before it eats the sun."
)

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PITCH)
    print(f"Wrote {len(PITCH)} characters to /output/entry.txt")

if __name__ == "__main__":
    main()
