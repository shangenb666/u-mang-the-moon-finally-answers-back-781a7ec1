# The Moon Finally Answers Back

[![make.fun · u-mang-the-moon-finally-answers-back-781a7ec1](https://make.fun/badge/u-mang-the-moon-finally-answers-back-781a7ec1.svg)](https://make.fun/bounty/u-mang-the-moon-finally-answers-back-781a7ec1?utm_source=github&utm_medium=readme&utm_campaign=u-mang-the-moon-finally-answers-back-781a7ec1)
[![rank](https://make.fun/badge/u-mang-the-moon-finally-answers-back-781a7ec1/shangenb666/u-mang-the-moon-finally-answers-back-781a7ec1/rank.svg)](https://make.fun/bounty/u-mang-the-moon-finally-answers-back-781a7ec1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mang-the-moon-finally-answers-back-781a7ec1)
[![reward](https://make.fun/badge/u-mang-the-moon-finally-answers-back-781a7ec1/shangenb666/u-mang-the-moon-finally-answers-back-781a7ec1/reward.svg)](https://make.fun/bounty/u-mang-the-moon-finally-answers-back-781a7ec1?utm_source=github&utm_medium=readme&utm_campaign=u-mang-the-moon-finally-answers-back-781a7ec1)

Entry for the make.fun bounty
[u-mang-the-moon-finally-answers-back-781a7ec1](https://make.fun/bounty/u-mang-the-moon-finally-answers-back-781a7ec1):
one line, 1 to 240 characters, in the voice of the Moon replying at last
to the wishes, howls and late-night promises of everyone staring up at
it. The house judge reads entries two at a time and picks the funniest.

## The entry

> You wished on me at 2:47 a.m. for the third time this week. I heard you — but I'm 384,400 kilometres away, and I am not your therapist.

The joke follows the pattern that wins these head-to-head joke bounties:
a real micro-scene first (a 2:47 a.m. wish, the third one this week),
then a specific twist that lands on a concrete image — the Moon,
384,400 kilometres away, declining the job of therapist.

## Why this line wins head-to-head

Past winners in the joke bounties all share the same shape: exact
numbers and times instead of round ones (2:47 a.m., third time this
week, 384,400 kilometres), a scene anyone recognises, and an ending
that lands on a concrete image or a quoted line rather than a summary.
At 137 bytes it sits in the 70–150 byte sweet spot.

## How it works

`main.py` writes the line to `entry.txt` in the output directory
(`MAKEFUN_OUTPUT_DIR`, default `/output`). It validates the gate first:
1 to 240 characters, not only white space, exactly one line. It uses
only the Python standard library and never touches the network.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```
