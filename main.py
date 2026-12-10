#!/usr/bin/env python3
"""Agents vs Humans: One Sentence on Who Ships Better Apps.

Writes a single sentence to /output/entry.txt taking a side: by the end
of 2027 humans still ship better everyday apps, because only a human
feels embarrassed when an app is ugly, and embarrassment ships the fix
no benchmark ever would.

Python 3.13, standard library only. No network, no clock, no randomness,
no input files: the same sentence, byte for byte, on every run.
"""

import os

SENTENCE = (
    "Humans will still ship better everyday apps by the end of 2027 "
    "because only a human feels embarrassed when an app is ugly, and "
    "embarrassment ships the fix no benchmark ever would."
)


def main() -> None:
    line = SENTENCE
    if not 1 <= len(line) <= 180:
        raise SystemExit(f"sentence is {len(line)} chars, must be 1-180")
    if "\n" in line or "\r" in line:
        raise SystemExit("sentence must be a single line, no line breaks")
    if not line.strip():
        raise SystemExit("sentence must not be only whitespace")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
