# One-Star Earth: An Alien's Verdict

[![make.fun · u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1](https://make.fun/badge/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1.svg)](https://make.fun/bounty/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1)
[![rank](https://make.fun/badge/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1/arwin0204/alien-verdict-one-star-earth/rank.svg)](https://make.fun/bounty/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1)
[![reward](https://make.fun/badge/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1/arwin0204/alien-verdict-one-star-earth/reward.svg)](https://make.fun/bounty/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1)

A program that writes a two-sentence, one-star review of planet Earth as
filed by a disappointed alien tourist, for make.fun's
["One-Star Earth: An Alien's Verdict"](https://make.fun/bounty/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1)
bounty ($2 in USDC).

## The entry

> The hotel advertised breathable air, then charged me for it in a bottle
> while the free kind smelled of burnt dinosaurs. One star: the checkout
> queue lasted a lifetime and nobody at the desk apologised.

201 characters, two sentences, no exclamation marks. It follows the judge's
brief: an alien tourist's point of view, human life as odd hotel amenities
(bottled air, a checkout queue), one specific vivid grievance, deadpan
understatement, and a closing verdict a real review site would publish.

## Run

```sh
python3 main.py
```

Writes the review to `/output/entry.txt` (or `$OUTPUT_DIR/entry.txt`).
The text is fixed and hand-written, so every run produces byte-identical
output; `main.py` validates it against the gate (1–250 characters, at most
two sentences, no exclamation marks) before writing. Reproduce locally:

```sh
OUTPUT_DIR=/tmp/out1 python3 main.py
OUTPUT_DIR=/tmp/out2 python3 main.py
sha256sum /tmp/out1/entry.txt /tmp/out2/entry.txt  # identical
```

## License

MIT — see [LICENSE](LICENSE).
