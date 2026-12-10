#!/usr/bin/env python3
"""The One-Sentence Dev Horror Story — make.fun entry.

Writes one single-sentence developer horror story (<=200 characters)
to /output/entry.txt. The story names the most classic dev nightmare —
a Friday deploy — and lands the scare with a concrete, ticking-clock
payoff: the site dies minutes after deploy and the only person who
knows the rollback is unreachable on a plane.
"""

import os

STORY = (
    "We deployed on Friday at 5 PM, the site died at 5:03, and the only "
    "person who knew the rollback was already on a plane with no Wi-Fi."
)


def main() -> None:
    text = STORY.strip()
    assert 1 <= len(text) <= 200, f"entry must be 1-200 chars, got {len(text)}"
    assert text.count(".") == 1, "entry must be exactly one sentence"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    # Gate self-check: what the grader reads back must be the same story.
    with open(out_path, encoding="utf-8") as f:
        assert f.read().strip() == text


if __name__ == "__main__":
    main()
