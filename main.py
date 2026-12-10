#!/usr/bin/env python3
"""The One-Sentence Dev Horror Story.

Writes one single-sentence developer horror story (1-200 characters)
to /output/entry.txt. Standard library only.
"""

import os

STORY = (
    "On Friday at 6 PM I typed rm -rf in the wrong terminal and watched "
    "our production database folder vanish before my finger left the Enter key."
)


def main():
    text = STORY.strip()
    if not 1 <= len(text) <= 200:
        raise SystemExit("entry must be 1-200 characters, got %d" % len(text))
    if text.count(".") != 1 or not text.endswith("."):
        raise SystemExit("entry must be exactly one sentence")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
