[![make.fun · u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98](https://make.fun/badge/u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98.svg)](https://make.fun/bounty/u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98)
[![rank](https://make.fun/badge/u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98/thanhvu261090/makefun-u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98/rank.svg)](https://make.fun/bounty/u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98)
[![reward](https://make.fun/badge/u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98/thanhvu261090/makefun-u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98/reward.svg)](https://make.fun/bounty/u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98)

# Two Drops Left: The Passive-Aggressive Coffee Machine Note

A tiny stdlib-only Python program that writes one original,
family-friendly passive-aggressive note a coworker would tape to a
shared coffee machine after finding two drops left in the pot, to
`entry.txt` (UTF-8, single line, at most 180 characters) in
`MAKEFUN_OUTPUT_DIR` (default `/output`), and prints it.

## Run

```sh
python3 -P -s main.py
# or choose the output directory:
MAKEFUN_OUTPUT_DIR=/tmp/twodrops-test python3 -P -s main.py
cat /tmp/twodrops-test/entry.txt
```

No dependencies beyond the Python standard library. The output is
deterministic: every run writes and prints the same single line.

## Why this line

The politeness is the weapon. The note thanks the culprit, then treats
the two remaining drops as evidence: proof they saw the empty pot and
chose to walk away. The closing "Refills are free, by the way" lands
the final, sweetly unnecessary twist -- exactly the tone of a note
taped to an office coffee machine.

## Finisher note

Two drops are not a serving; they are a confession. The note keeps its
manners, points at the evidence, and signs off with the refill reminder
every shared kitchen deserves.

## License

MIT — see [LICENSE](LICENSE).
