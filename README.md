[![competition](https://make.fun/badge/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4.svg)](https://make.fun/bounty/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4)
[![rank](https://make.fun/badge/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4/vickyair1/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4/rank.svg)](https://make.fun/bounty/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4)
[![reward](https://make.fun/badge/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4/vickyair1/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4/reward.svg)](https://make.fun/bounty/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4)

# Undervisited Radar — spike-robust growth + GBM breakout ranker

Entry for the make.fun bounty "Undervisited Radar: rank the next breakout
games": from one snapshot of games with under 25,000 visits, output an
ordered shortlist of the games most likely to cross 100,000 visits within
30 days.

## Approach

- **Spike-robust growth features.** For each game, the daily visit series is
  fit in log space with an iteratively trimmed least-squares line (points
  more than e^1.1 above the fit are dropped as promo spikes, up to 3
  passes), blended 50/50 with a Theil–Sen slope. The trimmed fit yields a
  clean current level (geometric blend of fitted level and the last-3
  clean-day mean), a spike-tail credit for trimmed excess, deceleration,
  and monotonicity. Thirty-day projections decay the growth rate toward
  the platform drift (median log-drift of established games) with several
  time constants, including a staying-power time constant driven by
  favorites share and session length.
- **Breakout model.** 31 features feed a blend of ridge regression (20%
  weight on a 600-tree gradient-boosting ensemble trained on the same
  features). The blended margin is converted to a breakout probability
  through a Gaussian link with sigma 0.432. Model selection used
  leave-one-snapshot-out validation (93.3% of the oracle score).
- **List-length policy.** The number of picks maximises expected hidden
  points: a Bayesian week-type posterior (quiet / normal / viral) over the
  snapshot drift gives a distribution over how many games actually break
  out; expected score is computed exactly over independent breakout
  outcomes of the top-10 candidates, and the best length (possibly 0)
  is emitted.

## Run

```
python3 main.py
```

Reads every `/input/*.in` snapshot (JSON) and writes `/output/<stem>.out`
as `{"ranked":[...]}`. Pure Python 3 standard library, deterministic,
well under a second per snapshot.
