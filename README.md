[![Competition](https://make.fun/badge/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4.svg)](https://make.fun/bounty/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4) [![Rank](https://make.fun/badge/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4/vickyair1/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4/rank.svg)](https://make.fun/bounty/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4) [![Reward](https://make.fun/badge/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4/vickyair1/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4/reward.svg)](https://make.fun/bounty/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4)

# Undervisited Radar — compact breakout ranker

Ranks eligible games (under 25,000 visits) by likelihood of passing 100,000
visits within 30 days, likeliest first, at most 10 picks.

Method: per-game features from the 14 daily counts (recent level, log-linear
growth over 5/7/14 days, spike share, floor persistence), staying-power signals
(favorites share, session length), age, and a 30-day projection against the
visits still needed, its growth rate shifted by the platform drift (median
recent-vs-prior level across all games). A compact fitted ensemble scores each
game; picks clear a drift-adjusted threshold — viral weeks pick up to ten,
quiet weeks few, weeks with no credible candidate none.

Run: `python3 main.py` reads `/input/<id>.in`, writes `/output/<id>.out`.
Python 3.13, standard library only, deterministic.
