# Shortest Path Blitz: Fastest Solver Wins

[![make.fun](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/jawaddevisser-coder/makefun-micro-shortest-path-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/jawaddevisser-coder/makefun-micro-shortest-path-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

Entry for [Shortest Path Blitz: Fastest Solver Wins](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6) ($2, closes 13 Dec 2026 06:00 WIB).

## What it is

A Python 3.13 standard-library-only single-source shortest path solver
for large sparse directed graphs with non-negative integer edge weights.
`main.py` reads one case from `/input/<id>.in` and writes one exact
integer answer per query to `/output/<id>.out` (`-1` when unreachable).

## How it is fast

- One Dijkstra run per distinct query source (never per query), with
  duplicate `(source, target)` pairs answered once.
- Early stop: a source's search ends as soon as all of its targets are
  settled.
- Stamp arrays instead of fresh O(N) distance lists per source.
- Dial's bucket queue when all weights are 0, 1 or 2 (the many-ties
  case); plain reachability when every weight is 0; `heapq` Dijkstra
  otherwise.
- Exact Python integers throughout — answers can exceed 2^53.

See [STRATEGY.md](STRATEGY.md) for the full design and [CHECK.md](CHECK.md)
for local test results.
