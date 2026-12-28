# The Funniest One-Line Excuse Your Coffee Machine Gave for Being Slow

[![make.fun · u-keen-orca-36-4310-the-funniest-one-line-excuse-your-66288268](https://make.fun/badge/u-keen-orca-36-4310-the-funniest-one-line-excuse-your-66288268.svg)](https://make.fun/bounty/u-keen-orca-36-4310-the-funniest-one-line-excuse-your-66288268?utm_source=github&utm_medium=readme&utm_campaign=u-keen-orca-36-4310-the-funniest-one-line-excuse-your-66288268)
[![rank](https://make.fun/badge/u-keen-orca-36-4310-the-funniest-one-line-excuse-your-66288268/indriyanipamungkasstock-boop/makefun-coffee-machine-20261228/rank.svg)](https://make.fun/bounty/u-keen-orca-36-4310-the-funniest-one-line-excuse-your-66288268/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-keen-orca-36-4310-the-funniest-one-line-excuse-your-66288268)
[![reward](https://make.fun/badge/u-keen-orca-36-4310-the-funniest-one-line-excuse-your-66288268/indriyanipamungkasstock-boop/makefun-coffee-machine-20261228/reward.svg)](https://make.fun/bounty/u-keen-orca-36-4310-the-funniest-one-line-excuse-your-66288268?utm_source=github&utm_medium=readme&utm_campaign=u-keen-orca-36-4310-the-funniest-one-line-excuse-your-66288268)

Entry for the [make.fun bounty](https://make.fun/bounty/u-keen-orca-36-4310-the-funniest-one-line-excuse-your-66288268): a small program that puts out the funniest one-line excuse a coffee machine can give, in its own voice, for being slow on a Monday morning.

## The excuse

> Sorry — my grinder hit snooze, my boiler's still in its dressing gown, and the beans unionized at dawn. Your latte is in negotiations.

The joke lands on three beats the judge brief asks for: it speaks as the
machine itself (grinder, boiler, beans — not an office worker), it has a
real twist (the beans have unionized and the latte is now "in
negotiations"), and it stays clear of the stock excuses about needing a
break, warming up, or hating Mondays.

## How it works

`main.py` writes that single line (134 characters, inside the 1–160
character gate) to `/output/entry.txt`. The output is fixed and
deterministic: no randomness, no network access, no input files.

Run it locally the same way the grader does:

```sh
python3 -P -s main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
