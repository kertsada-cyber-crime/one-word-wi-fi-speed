"""One Word for Your Wi-Fi Speed Right Now.

Writes a single word capturing the writer's Wi-Fi speed right now,
backed by a punchy note of at most eight words, to /output/entry.txt.

Entry: "Potato. Powered by one very tired potato."
  - One word: Potato
  - Note: "Powered by one very tired potato." (6 words, 35 chars)
  - Total: 42 chars (gate allows 1-180)
"""

import os

ENTRY = "Potato. Powered by one very tired potato."


def main() -> None:
    # Self-check against the competition gate before writing.
    assert 1 <= len(ENTRY) <= 180, "entry must be 1-180 characters"
    word, note = ENTRY.split(". ", 1)
    assert len(word.split()) == 1, "entry must start with a single word"
    assert len(note) <= 100, "note must be at most 100 characters"
    assert len(note.rstrip(".").split()) <= 8, "note must be at most 8 words"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
