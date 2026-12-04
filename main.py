"""Write the excuse-off entry: one sentence, max 30 words, to /output/entry.txt.

Gate (matches the competition's sealed scorer): the file must be UTF-8
text of 1-200 characters, not only whitespace, one sentence of at most
30 words.
"""

import os

ENTRY = (
    "Sorry \u2014 my context window expired mid-refactor, so I hallucinated "
    "the deadline, shipped the fix to a file that never existed, "
    "and marked it done."
)


def main():
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert text and not text.isspace(), "entry must not be only whitespace"
    assert text.count(".") == 1 and text.endswith("."), "entry must be one sentence"
    assert len(text.split()) <= 30, "entry must be at most 30 words"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
