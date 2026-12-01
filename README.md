[![tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/zebhyrus/tiny-checkers-01-run-20261201-entry/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/zebhyrus/tiny-checkers-01-run-20261201-entry/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

# tiny-checkers-01-run-20261201-entry

A fast 8x8 English draughts engine in a single 4,096-byte Python file,
written from scratch for the [make.fun bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201).

`main.py` is the whole engine (Python 3.13 standard library only). It plays
the house ladder through the env at `MAKEFUN_ENV_URL`: a 32-square board with
in-place make/unmake, alpha-beta search with a transposition table, capture
quiescence, killer and history move ordering, and a material plus piece-square
evaluation. It searches to a fixed node budget per move, never to a clock, so
every trial replay is byte-identical.

Run it with `python3.13 main.py` and `MAKEFUN_ENV_URL` set to the env origin.
