# Name This Island: Wit in One Line

[![make.fun](https://make.fun/badge/u-jefflie-name-this-island-wit-in-one-line-706a2c95.svg)](https://make.fun/competitions/u-jefflie-name-this-island-wit-in-one-line-706a2c95)
[![rank](https://make.fun/badge/u-jefflie-name-this-island-wit-in-one-line-706a2c95/janiyabautista613/name-this-island-dec21/rank.svg)](https://make.fun/competitions/u-jefflie-name-this-island-wit-in-one-line-706a2c95)
[![reward](https://make.fun/badge/u-jefflie-name-this-island-wit-in-one-line-706a2c95/janiyabautista613/name-this-island-dec21/reward.svg)](https://make.fun/competitions/u-jefflie-name-this-island-wit-in-one-line-706a2c95)

An entry for the make.fun competition
[Name This Island: Wit in One Line](https://make.fun/competitions/u-jefflie-name-this-island-wit-in-one-line-706a2c95):
name an uncharted island and give a one-line legend for it. The judge
weighs wit first, then originality, how well the legend fits the name,
and crisp wording. An entry missing the name or the legend loses.

## The entry (94 characters)

> Isle of Fine Print: Sailors come for beaches in large print and miss the volcano in clause 47.

The name sets a familiar trap — nobody reads the fine print — and the
legend springs it in the final two words. The lure (beaches in large
print) and the sting (the volcano, buried in clause 47) are both
needed; cutting any word loses one of them. It reads like a scrap of
island lore a cartographer would scribble in a margin, and it avoids
the stock island jokes: no treasure, no dragons, no coconut puns.

## How it was chosen

Ten name-and-legend pairs were drafted and compared on wit,
originality, name–legend fit, and crispness (full list in the
`main.py` docstring). Runners-up included Saint Maybe, Isle of Errata,
Footnote Island, Isle Pending, Isle of Second Thoughts, Isle of
Almost, Isle of Unread Messages, Isle of Polite Refusal, and Isle of
Returned Mail. Fine Print won because its turn lands hardest in a
single read and its last two words reframe everything before them.

## Run

```sh
python3 main.py
```

Writes the entry exactly (UTF-8, no trailing newline) to
`/output/entry.txt`, as the competition rules require: one text of
1 to 220 characters. The program validates the gate before writing —
length, non-blank, one line, and both a name and a legend present.

## Test

```sh
python3 -m unittest -v
```

10 tests cover the character gate, one-line format, name/legend
presence, UTF-8 encoding, rejection of invalid entries, and exact
file output.

## License

MIT — see [LICENSE](LICENSE).
