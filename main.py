#!/usr/bin/env python3
"""One Line: The Fridge at Midnight -- final-round entry.

Brief: one sentence, at most 280 characters, the funniest line about
opening the fridge at midnight. Judged pairwise by a deadpan emcee
weighing, in order: a real joke about that exact scene, a surprising
twist, clean setup/payoff with no wasted words, late-night truth, and
avoiding the stock sad-light / snack-raid / diet-vow moves.

Three original candidates drafted in this session:

1. CHOSEN (audit angle):
   "I opened the fridge at midnight for water and got an audit
   instead: 14 condiments, zero meals, and a mustard that predates
   my lease by two apartments."
   Why it wins: the errand is the smallest possible one (water), so
   the escalation to a formal audit is the twist; 14 against zero is
   a concrete, instantly pictured imbalance; and the mustard's age
   is measured in leases and apartments, a unit nobody expects, so
   the payoff lands on the last word. No stock light, raid, or vow.

2. REJECTED (roommate-theft angle):
   "I opened the fridge at midnight, saw my labeled chicken curry
   gone and the empty container washed, dried, and returned -- a
   burglary with excellent manners."
   Why rejected: the washed-container detail is true and specific,
   but roommate food theft is a well-worn fridge subject, and
   "excellent manners" is a softer, more familiar payoff than the
   audit's escalating inventory.

3. REJECTED (leftover-archaeology angle):
   "At midnight I opened the fridge for water and found three
   generations of leftovers, the oldest labeled in handwriting
   nobody in the house admits to anymore."
   Why rejected: the unclaimed handwriting is a nice chill, but
   ancient-leftovers archaeology is itself a stock move, the joke
   arrives slowly, and it has no hard number to anchor the scene.

The program writes the chosen line, and only that line, to
entry.txt inside MAKEFUN_OUTPUT_DIR (default /output), exactly as
the grader runs it.
"""

import os
from pathlib import Path

ENTRY = (
    "I opened the fridge at midnight for water and got an audit instead: "
    "14 condiments, zero meals, and a mustard that predates my lease "
    "by two apartments."
)


def check(entry: str) -> None:
    """Fail loudly rather than hand the gate an invalid line."""
    assert 1 <= len(entry) <= 280, f"entry is {len(entry)} characters"
    assert entry.strip() == entry and entry, "entry must not be blank-padded"
    assert entry.count(".") == 1 and entry.endswith("."), "one sentence only"
    assert "\n" not in entry, "entry must be a single line"


def main() -> None:
    check(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
