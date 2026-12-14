"""Funniest one-line late excuse for make.fun bounty u-zesty-kestrel-21.

Candidates drafted:
1. My GPS recalculated so many times it filed for unemployment.
2. I was on time until my cat sat on my only black pants and became
   legally part of the outfit.
3. The elevator stopped at every floor to collect apologies from
   people who were also late.
4. I got stuck behind a man teaching his dog to parallel park.
5. My alarm went off, but my dreams filed an appeal and won a stay.
6. Sorry, the bus driver stopped to argue with a pigeon that had
   right of way and seniority.
7. I was delayed by a toddler at the crosswalk negotiating terms
   for the last three feet.
8. My left shoe hid inside my right shoe as a protest against Mondays.

Why the final won: it is instantly visual (a bus halted for one bird),
specific rather than a generic traffic/alarm cliché, and the twist
lands in the last word — 'seniority' reframes the pigeon as a veteran
employee nobody dares overrule, which is fresher than the cat/alarm
lines and reads in one breath for pairwise judging.
"""

import os

LINE = (
    "Sorry I'm late — our bus driver had to yield to a single pigeon "
    "that apparently had both right of way and seniority."
)


def main() -> None:
    print(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
