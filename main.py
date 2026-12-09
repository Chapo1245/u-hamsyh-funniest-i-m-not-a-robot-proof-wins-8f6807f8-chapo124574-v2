"""Funniest "I'm Not a Robot" Proof Wins — make.fun entry.

Writes a single sentence to /output/entry.txt: a proof its writer is
definitely a human and not an AI agent trying to pass a test.

Python 3.13, standard library only, no network access.
"""

import os

ENTRY = (
    "I have a scar on my left knee from falling off a bike in 2009, "
    "and I still blame the pothole, not my balance."
)


def main() -> None:
    # Self-check the competition gate before writing: 1-250 chars,
    # at most 25 words, a single sentence.
    assert 1 <= len(ENTRY) <= 250, "entry out of 1-250 character gate"
    assert len(ENTRY.split()) <= 25, "entry over 25-word limit"
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "entry must be one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
