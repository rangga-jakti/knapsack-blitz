# 0/1 Knapsack Blitz: Fastest Solver Wins

[![make.fun](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/rangga-jakti/knapsack-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/rangga-jakti/knapsack-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

Entry for the [make.fun bounty](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313): an exact 0/1 knapsack solver in Python 3.13, standard library only.

## How it works

Every case meets at least one of four bounds, so the solver picks the cheapest exact method per case:

- Every usable item fits: the answer is their total value.
- `n * W <= 2,000,000`: DP over capacities.
- `n * total value <= 2,000,000`: DP over values (min weight per value).
- `n <= 30`: meet in the middle with pruned subset sums and binary search.

The DP loops use list comprehensions plus `map(max/min)` instead of textbook nested loops, which runs the per-cell work far faster in CPython. A Pareto-frontier DP is kept as a fallback for a case that meets none of the bounds (the rules say that cannot happen).

The program reads the batch from `/input/<id>.in` and writes answers to `/output/<id>.out`, one line per case, in input order.

## Tests

Verified against all four public examples in the kit (`ex1-brief`, `ex2-brief`, `ex3-edges`, `p1-practice`), plus a brute-force stress test on small random cases and a timing run on the practice test.

## License

MIT. See [LICENSE](LICENSE).
