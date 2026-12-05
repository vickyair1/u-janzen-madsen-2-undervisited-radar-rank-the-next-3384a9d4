[![competition](https://make.fun/badge/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4.svg)](https://make.fun/bounty/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4)
[![rank](https://make.fun/badge/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4/vickyair1/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4/rank.svg)](https://make.fun/bounty/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4)
[![reward](https://make.fun/badge/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4/vickyair1/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4/reward.svg)](https://make.fun/bounty/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4)

# Undervisited Radar — compact GBM breakout ranker

Entry for [Undervisited Radar: Rank the Next Roblox Breakout](https://make.fun/bounty/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4).

A gradient-boosted tree ensemble (Python 3.13, standard library only) scores every
eligible game (under 25,000 visits) for its chance of passing 100,000 visits within
30 days. Features capture the recent daily level, log-linear growth over several
windows, spike shape, a growth projection, staying-power signals (favorites share
and session length), and the platform-wide drift estimated from established games,
which also identifies the kind of week. The shipped model is a 60-tree depth-3
student distilled from a three-seed depth-4 ensemble and quantized to a 1.8 KB
blob. The pick list length is chosen to maximize the expected number of scoring
bars cleared under a week-kind prior over the number of breakouts, so viral weeks
fill all ten slots while quiet weeks stay short and empty weeks return an empty
list.

On the 13 public examples the entry scores 100/100 dev points (every practice week
passes its 0.4 bar; the brief's example returns exactly `g114`), runs in about
0.2 s per case including interpreter start, and produces byte-identical output
across runs. The compressed repository is about 5.3 KB.
