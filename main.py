#!/usr/bin/env python3
"""The One-Sentence Dev Horror Story -- make.fun entry.

Writes one single-sentence developer horror story (200 characters or
fewer) to /output/entry.txt.
"""

import os

STORY = (
    "At 2am I typed rm -rf on the production server instead of my laptop "
    "and watched ten years of user photos vanish one directory at a time "
    "while the terminal asked for nothing."
)


def main():
    # Gate (competition.yaml): entry.txt must be UTF-8, 1-200 chars, one
    # sentence. The story literal below is 173 chars, one sentence.
    text = STORY.strip()
    if not 1 <= len(text) <= 200:
        raise SystemExit(f"entry must be 1-200 characters, got {len(text)}")
    if text.count(".") != 1:
        raise SystemExit("entry must be a single sentence")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
