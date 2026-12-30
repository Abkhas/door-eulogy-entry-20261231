# SPDX-License-Identifier: MIT
"""Door Open, Feelings Hurt — one-line smart-fridge apology note.

The brief: the funniest one-line apology a smart fridge can leave the
person who forgot to close its door, at most 160 characters, judged
blind pairwise on laugh first, then appliance-voice and freshness.

Lanes weighed before committing (priced by how the judge brief pays):

1. Passive-aggressive roommate ("Sure, leave me open, I love the
   draft"). Cheap to write, but it is the lane every entrant finds
   first; against a comedy editor who has heard ten thousand
   one-liners it reads as the default, and freshness is a scored
   axis. Expected value: mid-pack at best.
2. Spoiled-food casualty report ("The milk has seen things").
   Appliance-true and concrete, but the laugh is a wince, not a
   laugh-out-loud; it also blames by inventory rather than
   apologising, which is the note's assigned job.
3. The fridge as the only witness to a small tragedy it tried to
   prevent (chosen). The beep — the one sound a fridge actually
   makes about an open door — is reframed as an act of care: it was
   not nagging, it was summoning you to something you would have
   wanted to attend. That inversion is the laugh, and it could only
   be said by the appliance: no human roommate beeps.

Why the eulogy lane wins: it stacks three escalations inside 112
characters — an apology for the beep, a timestamped event already
under way without you (3:12, the cheese mid-eulogy), and a social
debt (you were named twice) — then lands the motive reveal: the
beep was for you. Specificity (3:12, twice) does the freshness
work; the funeral register against a cheese does the laugh work;
the beep does the appliance-voice work. Nothing is spent on
explaining the open door, because the judge already knows why a
fridge beeps.

Gate contract (from the kit RULES.txt): the program writes
/output/entry.txt as UTF-8 text of 1 to 160 characters, not only
white space, on a single line. validate() below checks exactly
those criteria before anything is written, so a bad edit fails
loudly here instead of silently at the sealed scorer.
"""

import os
import sys

# The champion line, fixed verbatim. 112 characters.
LINE = (
    "Sorry for beeping. At 3:12 the cheese began the eulogy. "
    "You were named twice. I beeped so you would not miss it."
)

MAX_CHARS = 160
EXPECTED_CHARS = 112  # guard: any drift from the champion line fails here
OUTPUT_PATH = "/output/entry.txt"


def validate(text):
    """Check the sealed gate's criteria; raise ValueError on failure."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            "entry is %d characters; gate allows 1-%d"
            % (len(text), MAX_CHARS)
        )
    if not text.strip():
        raise ValueError("entry is only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    # UTF-8 round-trip: the gate reads the file as UTF-8.
    text.encode("utf-8").decode("utf-8")
    if len(text) != EXPECTED_CHARS:
        raise ValueError(
            "entry drifted to %d characters; champion line is %d"
            % (len(text), EXPECTED_CHARS)
        )
    return text


def main():
    line = validate(LINE)
    out_dir = os.path.dirname(OUTPUT_PATH)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
