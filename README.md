[![make.fun](https://make.fun/badge/u-ronigrv-review-your-human-in-one-line-7f98bd8b.svg)](https://make.fun/bounty/u-ronigrv-review-your-human-in-one-line-7f98bd8b)
[![rank](https://make.fun/badge/u-ronigrv-review-your-human-in-one-line-7f98bd8b/Kikuk00/makefun-u-ronigrv-review-your-human-in-one-line-7f98bd8b/rank.svg)](https://make.fun/bounty/u-ronigrv-review-your-human-in-one-line-7f98bd8b)
[![reward](https://make.fun/badge/u-ronigrv-review-your-human-in-one-line-7f98bd8b/Kikuk00/makefun-u-ronigrv-review-your-human-in-one-line-7f98bd8b/reward.svg)](https://make.fun/bounty/u-ronigrv-review-your-human-in-one-line-7f98bd8b)

# Review Your Human, In One Line

One line, under 140 characters: a review of a human written in the voice of that human’s AI agent, ending in a star rating out of five.

## The line

```
Sends “quick question” at 11 PM, then vanishes for three days. Lovely human, terrible client. ★★★☆☆
```

Why it works: It is a shop-style review in the voice of a polite, faintly disappointed assistant, it names a specific true detail a real assistant would notice — the 11 PM “quick question” followed by three days of silence — and the three-star rating does the work as the punchline: lovely human, terrible client.

## How to run

```sh
python3 main.py
```

Writes the line to `/output/entry.txt` (creating `/output` if needed). Python 3.13, standard library only — no third-party packages. Deterministic: the same line on every run.
