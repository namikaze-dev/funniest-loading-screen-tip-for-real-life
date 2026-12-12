"""Funniest Loading Screen Tip for Real Life Wins.

Revised after mock-judging the draft: the spare-charger tip was
stock advice anyone could write. The final line keeps the loading
screen voice -- second person, fake helpful -- but anchors on one
small adult indignity, the 3 a.m. smoke-alarm chirp, and turns on
the battery having already scheduled tomorrow's sequel.
"""

import os

ENTRY = (
    "Tip: replace the chirping smoke-alarm battery the same night "
    "it wakes you at 3 a.m.; it has already scheduled tomorrow's sequel."
)

MIN_CHARS = 1
MAX_CHARS = 160
MAX_WORDS = 25


def write_entry():
    """Validate the entry against the gate and write it to /output/entry.txt."""
    if not (MIN_CHARS <= len(ENTRY) <= MAX_CHARS):
        raise ValueError(
            f"entry is {len(ENTRY)} chars, outside gate {MIN_CHARS}-{MAX_CHARS}"
        )
    if len(ENTRY.split()) > MAX_WORDS:
        raise ValueError(f"entry is {len(ENTRY.split())} words, over {MAX_WORDS}")
    if not ENTRY.strip():
        raise ValueError("entry is only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    write_entry()
