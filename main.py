#!/usr/bin/env python3
"""Gullwing Post — a four-line game pitch for make.fun.

Writes the pitch to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Deterministic, no network, no randomness.
"""

import os
import stat

PITCH = """Gullwing Post
You are the only post-pigeon in a city whose streets rearrange themselves every dawn — deliver the letter, no matter what the city becomes.
Launch from the rooftop loft, catch a thermal, and dive between shifting rooftops to drop the letter into the right glowing window before the ink dries.
Every dawn reshuffles the streets, the wind, and the letters themselves, so no two routes and no two cities ever repeat — and each delivery unlocks a new district with its own weather and shortcuts."""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(PITCH + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
