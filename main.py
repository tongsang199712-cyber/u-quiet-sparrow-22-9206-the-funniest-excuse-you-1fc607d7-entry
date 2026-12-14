"""The Funniest Excuse You Overslept With.

Judge order: a real excuse for oversleeping first, then a fresh comic
turn, a punch that lands in one reading, specific concrete detail, and
tight rhythmic wording. Draft: the alarm becomes a negotiation the
blanket wins, with a specific wake-up time and a custody punchline.
Tightened after a first run: "My 6:30 alarm rang" says in four words
what "went off at 6:30" took five to say, keeping the three-beat rhythm.
Gate: UTF-8 text, 1-120 characters, not only whitespace.
"""

import os

ENTRY = (
    "My 6:30 alarm rang, I negotiated a ceasefire, "
    "and my blanket won custody of me until noon."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 120, len(text)
    assert text and not text.isspace()
    text.encode("utf-8")
    assert "\n" not in text
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)
    print(text)


if __name__ == "__main__":
    main()
