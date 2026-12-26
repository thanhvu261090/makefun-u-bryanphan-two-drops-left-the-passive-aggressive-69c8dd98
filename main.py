#!/usr/bin/env python3
"""Two Drops Left: The Passive-Aggressive Coffee Machine Note.

Deterministic and stdlib-only: write one original, family-friendly
passive-aggressive note (single line, at most 180 characters) that a
coworker would tape to a shared coffee machine after finding two drops
left in the pot, to entry.txt in MAKEFUN_OUTPUT_DIR (default /output),
and also print it to stdout.

Why this line: the thanks is the sting. Two drops are framed not as an
accident but as evidence -- proof the culprit saw the empty pot and
walked away anyway -- and the closing "by the way" delivers the polite
little twist of the knife a taped-up office note lives for.

Finisher note: the note never raises its voice. It thanks, it presents
the two drops as evidence, and it helpfully mentions that refills are
free -- the sweetest possible way to say "we all know it was you".
"""

import os

ENTRY = (
    "Thanks for leaving two drops — too little for coffee, just enough "
    "to prove you saw it was empty. Refills are free, by the way."
)


def main() -> None:
    assert "\n" not in ENTRY and "\r" not in ENTRY
    assert 1 <= len(ENTRY) <= 180
    assert ENTRY.strip()
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
