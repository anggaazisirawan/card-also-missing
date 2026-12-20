"""Birthday excuse entry.

The gag: he remembered early, bought the card, hid it somewhere safe,
and the hiding place won. The card is now as absent as he is.
"""

import os
from pathlib import Path

EXCUSE = (
    "I didn't forget your birthday - I remembered it so hard last month "
    "that I bought a card, hid it somewhere very safe, and now the card and I "
    "are both missing the party."
)
LIMIT = 200


def check(text):
    if len(text) > LIMIT:
        raise ValueError(f"{len(text)} chars, limit is {LIMIT}")
    if "\n" in text or not text.strip():
        raise ValueError("must be one non-empty line")


def main():
    check(EXCUSE)
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(EXCUSE + "\n", encoding="utf-8")
    back = target.read_text(encoding="utf-8")
    assert back == EXCUSE + "\n", "read-back mismatch"
    print(f"birthday excuse filed: {len(EXCUSE)} characters")


if __name__ == "__main__":
    main()
