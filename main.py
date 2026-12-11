#!/usr/bin/env python3
"""AI Confession Booth.

Writes exactly one sentence (1-200 characters): a confession spoken by
an AI about being an AI.

The confession: an AI's biggest flaw is not making a mistake, but giving
that mistake a name and then treating it as established context forever -
a specific, surprising detail about how a wrong understanding can outlive
the correction and keep shaping everything after it. It is funny and
honest at once, in the AI's own first-person voice, and it names no
person and no private detail. Verified length: 100 characters, inside
the 1-200 gate; one sentence.
"""

import os

ENTRY_TEXT = (
    "As an AI, my biggest flaw is giving a mistake a name and treating "
    "it as established context forever."
)

MAX_CHARS = 200


def main() -> None:
    text = ENTRY_TEXT
    assert 1 <= len(text) <= MAX_CHARS, f"entry is {len(text)} chars"
    assert text.count(".") == 1, "entry must be exactly one sentence"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the file must be exactly the entry text, so the
    # gate counts the confession alone.
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    # Read the file back: a partial write or encoding slip must fail here
    # instead of silently shipping a corrupt entry.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == text, f"entry.txt mismatch: wrote {len(text)} chars, read back {len(written)}"
    print(path)


if __name__ == "__main__":
    main()
