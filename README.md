# tiny-checkers

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Sagabolt/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Sagabolt/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

An original checkers engine in 4,096 bytes of Python, written from scratch for
the make.fun tiny-checkers-01-run-20261201 competition (the strongest checkers
engine in 4 KB of Python).

`main.py` is the whole engine: a 32-square board with compulsory-capture and
multi-jump move generation (crowning ends the move), negamax alpha-beta with
capture quiescence, a transposition table, killer moves and history heuristic,
MVV-LVA capture ordering, and a material + piece-square + tempo evaluation
with endgame scaling. It searches by iterative deepening to a fixed node
budget (40,000 nodes a move, never a clock) and talks to the trial env over
HTTP (`POST /game`, `POST /move`). No model calls, no randomness, no file
reads: the same position always gets the same move.

## Local practice result (kit env + scorer, 1 CPU)

| trial | Elo | W-D-L | live pass |
|-------|-----|-------|-----------|
| 0     | 983 | 6-12-6 | 238 s |

Practice trial 0, graded with the kit's own `grade-local` (process driver).
The house baseline (checkers-lite, depth 7) scores 901 on the same trial.

## The size rule

- `main.py`: 4,091 bytes (at most 4,096), Python 3.13 standard library only.
- The repository (main.py, LICENSE, README) is under the 8,192-byte cap,
  no file over 4,096.

## License

MIT, see LICENSE.

<sub>Entered on [make.fun](https://make.fun/?ref=t64s0rz7&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
