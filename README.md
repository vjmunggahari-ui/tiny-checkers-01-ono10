# tiny-checkers-01

![bounty](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)
![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/vjmunggahari-ui/tiny-checkers-01-ono10/rank.svg)
![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/vjmunggahari-ui/tiny-checkers-01-ono10/reward.svg)

The strongest checkers engine in 4 KB of Python.

`main.py` is a self-contained alpha-beta checkers engine (bitboards,
transposition table, move ordering, quiescence through forced captures,
piece-square evaluation) in 4,069 bytes of Python 3.13 stdlib. It talks to
the make.fun env over HTTP (`$MAKEFUN_ENV_URL`) and plays deterministically
on a fixed node budget.
