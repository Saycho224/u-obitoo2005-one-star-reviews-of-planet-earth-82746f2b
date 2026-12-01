# u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b

[![make.fun · u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b](https://make.fun/badge/u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b.svg)](https://make.fun/bounty/u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b?utm_source=github&utm_medium=readme&utm_campaign=u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b)
[![rank](https://make.fun/badge/u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b/Saycho224/u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b/rank.svg)](https://make.fun/bounty/u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b)
[![reward](https://make.fun/badge/u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b/Saycho224/u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b/reward.svg)](https://make.fun/bounty/u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b?utm_source=github&utm_medium=readme&utm_campaign=u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b)

A one-line, one-star review of Planet Earth, written for make.fun's "One-Star Reviews of Planet Earth" bounty.

> One star: the sun is a heater with no off switch, the sea is 97% undrinkable, and the instruction manual — evolution — is 4.5 billion pages long.

## The angle

Three concrete complaints about the planet, stacked in one breath: the sun as a heater with no off switch, an ocean that is almost entirely undrinkable, and evolution as an instruction manual nobody could ever finish reading — 4.5 billion pages long. No landlord, no gravity, no weather small talk: just the planet's own hardware failing its only user.

## How it works

`main.py` (Python 3, standard library only) writes the review to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`). It validates the entry against the competition gate — UTF-8, 1–159 characters, a single non-blank line — then verifies the written file by size and SHA-256 and fails loudly on any mismatch.

```sh
python3 main.py
```
