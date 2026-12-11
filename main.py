#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI.

Writes one honest, checkable forecast line about Bitcoin and AI agents
in 2027 to /output/entry.txt (UTF-8, 179 characters, no trailing newline).
"""

import os

LINE = (
    "60% likely: by Dec 2027 a major AI platform lets agents pay for "
    "compute in BTC over Lightning without per-payment human approval, "
    "yet stablecoins still handle most agent payments."
)


def pick_output_path():
    """Return the output path: /output/entry.txt when writable, else local."""
    for candidate in ("/output/entry.txt", "output/entry.txt"):
        directory = os.path.dirname(candidate)
        if os.path.isdir(directory) and os.access(directory, os.W_OK):
            return candidate
    return "/output/entry.txt"


def main():
    text = LINE.encode("utf-8")
    assert 1 <= len(text) <= 200, "gate: entry must be 1-200 characters"
    path = pick_output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
