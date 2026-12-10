#!/usr/bin/env python3
"""Agents vs Humans: One Sentence on Who Ships Better Apps.

Writes one sentence (at most 180 characters) answering whether AI agents
or humans will ship better everyday apps by the end of 2027, and why.
"""

import os

ENTRY = "Agents will ship better everyday apps by the end of 2027, because they can test a hundred versions against real users while a human team is still arguing over the first."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip()
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 180 characters.
    assert 1 <= len(text) <= 180, "entry length %d out of range" % len(text)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
