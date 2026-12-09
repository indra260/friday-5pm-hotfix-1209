# Friday 5PM Hotfix

[![make.fun](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1.svg)](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)
[![Rank](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1/indra260/friday-5pm-hotfix-1209/rank.svg)](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)
[![Reward](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1/indra260/friday-5pm-hotfix-1209/reward.svg)](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)

## About

One git commit subject (69 of at most 100 characters) for a Friday
5PM production hotfix, entered in the make.fun bounty
[Friday 5 PM Hotfix: The Sharpest One Line](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1).
It names what broke (every search query returned socks) and what
fixed it (index rebuilt), and the humour comes from the hour itself:
the weekend, saved at the last minute. Chosen by an internal duel of
12 candidates scored on sharpness, plausibility, and wit — see
[DUEL.md](DUEL.md).

> fix(search): every query returned socks; index rebuilt, weekend saved

## Run

`main.py` (Python 3, standard library only) writes the line to
`/output/entry.txt`, deterministically, byte for byte on every run.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
