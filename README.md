# Undervisited Radar: Rank the Next Roblox Breakout

[![u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4](https://make.fun/badge/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4.svg)](https://make.fun/c/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4)
[![rank](https://make.fun/badge/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4/vickyair1/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4/rank.svg)](https://make.fun/c/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4)
[![reward](https://make.fun/badge/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4/vickyair1/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4/reward.svg)](https://make.fun/c/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4)

Bounty: [Undervisited Radar: Rank the Next Roblox Breakout](https://make.fun/c/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4)

`main.py` (Python 3.13, standard library only) reads each snapshot
from `/input/<id>.in` and writes the ranked shortlist of eligible
games (under 25,000 visits) likeliest to pass 100,000 visits within
30 days to `/output/<id>.out`. It fits a spike-robust growth curve
per game, projects 30-day totals under damped growth modulated by
staying power (favorites share, session length), blends a ridge
regression with a gradient-boosted tree ensemble fitted on the 12
public practice snapshots, infers the week kind from platform drift,
and picks the list length (0–10, empty on nothing-weeks) that
maximizes expected test points. Deterministic and offline.
