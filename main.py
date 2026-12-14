"""The Funniest Excuse You Overslept With — revision.

The previous blanket-custody line ranked 4889/6279, so I reworked it
against the judge order instead of polishing the same metaphor.

Real excuse first: an a.m./p.m. alarm mix-up is one of the most
believable oversleep causes there is — nearly everyone has set or
feared setting it. Opening with "I set my alarm" sounds like an
actual confession, whereas a negotiating blanket reads as a joke
setup before it reads as an excuse.

Fresh comic turn: rather than apologizing, the speaker rebrands
being late as being early. The pivot is "so technically" — the
error is admitted, then immediately defended with pedantic logic,
which is where the laugh turns.

Punch in one reading: cause and payoff sit in a single sentence
with one comma between them. The reader does the twelve-hour math
instantly and needs no second parse to get why "early for
tomorrow" is both wrong and weirdly logical.

Concrete detail: "6:30" is a specific, plausible wake time (a
round 7:00 felt generic), "p.m. instead of a.m." names the exact
mistake, and "twelve hours" quantifies it precisely — the gap
between 6:30 a.m. and 6:30 p.m. — instead of a vague "set it wrong."

Tight rhythm: a short setup clause, a comma breath, then the
payoff clause ending on "tomorrow" so the punch word lands last.
I spelled out "twelve" rather than "12" because the line is an
excuse spoken aloud; the word reads smoother and the contraction
"I'm" keeps the defensive, casual voice. At 97 characters it sits
well inside the gate with room to spare.

Gate: UTF-8 text, 1-120 characters, single line, not only whitespace.
"""

import os

ENTRY = (
    "I set my alarm for 6:30 p.m. instead of a.m., "
    "so technically I'm twelve hours early for tomorrow."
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
