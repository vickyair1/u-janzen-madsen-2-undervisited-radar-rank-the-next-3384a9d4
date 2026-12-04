[![u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4](https://make.fun/badge/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4.svg)](https://make.fun/c/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4)
[![rank](https://make.fun/badge/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4/vickyair1/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4/rank.svg)](https://make.fun/c/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4)
[![reward](https://make.fun/badge/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4/vickyair1/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4/reward.svg)](https://make.fun/c/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4)

# Undervisited Radar: Rank the Next Roblox Breakout

Bounty: [Undervisited Radar: Rank the Next Roblox Breakout](https://make.fun/c/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4)

Given a snapshot of Roblox games with fourteen days of visit
history, which titles still below 25,000 visits are about to
break out past 100,000 within a month?  `main.py` answers
that question for every snapshot it is handed, using nothing
beyond the Python 3.13 standard library, and writes the
ranked shortlist as compact JSON.

How the ranking is produced:

- One-day spikes are set aside before any trend is trusted.
  Each eligible game gets spike-robust growth features: a
  log-scale trend refitted without the spike days, a decaying
  term for whatever lift those days leave behind, and a set
  of thirty-day projections in which growth fades toward
  the platform drift at a pace set by favorites share and
  average session length.
- Two fitted models read those features.  A ridge regression
  on standardized inputs and a gradient-boosted ensemble of
  depth-three trees over binned inputs, both trained on the
  twelve public practice snapshots, are blended 80/20 into
  a predicted thirty-day log total.  The probability of
  clearing 100,000 visits is the normal upper tail of that
  prediction, and games are ordered by it.
- The length of the answer is chosen, not fixed.  Drift
  measured from established games feeds a posterior over
  viral, normal, quiet and empty weeks; every length from
  zero to ten is then scored by its expected test points
  under that posterior, and the best length wins.  In a
  week that looks empty, the empty list is the answer.

The program is fully deterministic and offline, and it
scored LOSO 93.3/100 across the practice snapshots.
