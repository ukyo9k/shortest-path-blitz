# Shortest Path Blitz

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/ukyo9k/shortest-path-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/ukyo9k/shortest-path-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

A fast, exact single-source shortest path solver in Python 3.13 (standard
library only), built for the [make.fun "Shortest Path Blitz: Fastest Solver
Wins" bounty](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6).
It answers up to 50,000 queries on a directed graph of up to 25,000 nodes
and 60,000 edges, with non-negative integer weights up to 10^12.

## The contract

The entry reads one case from `/input/<id>.in` and writes its answers to
`/output/<id>.out`. Standard input is closed and standard output is not
read, so the program only does file I/O.

Input: first line `N M Q`, then `M` lines `u v w` (directed edge `u -> v`
of weight `w`), then `Q` lines `s t` (query). Nodes are `0..N-1`.
Output: one line per query, in input order — the least total weight of a
directed path from `s` to `t`, or `-1` if `t` is unreachable; `s == t`
answers `0`. Answers are exact integers (path totals can pass 2^53, up to
about 10^16), so all arithmetic is integer — never floats.

## How it works

- **One Dijkstra per distinct source**, with a binary heap, stopping as
  soon as every distinct target of that source is settled. Queries are
  grouped by source first, so repeated query pairs cost nothing extra and
  the work per test is bounded by the total reach of its sources, not by
  the number of queries.
- **Fast parsing**: the whole input is read as bytes, split once, and
  converted with a single `map(int, ...)`; edges and queries are then
  consumed with the `zip(*[iter(...)]*k)` idiom.
- **Edge cases handled**: zero-weight edges and cycles, parallel edges
  (the lightest wins naturally), self-loops, `s == t`, unreachable targets,
  and path totals past 2^53 (exact `int`, infinity is `2**62`, far above
  any possible path total).

## Local results

All 4 kit examples pass byte-for-byte against the reference outputs
(`ex1-brief`, `ex2-edges`, `ex3-single`, `p1-practice`), including an
end-to-end run through the real `/input` → `/output` file contract. The
practice case (13,003 nodes, 27,207 edges, 10,000 queries) runs in
~0.13 s on this machine, and stress tests at the maximum bounds
(25,000 nodes / 60,000 edges / 50,000 queries, zero-weight cycles,
parallel edges, huge weights, fan-out, long chains, 291 sources) all match
an independent per-source Dijkstra reference exactly.

## Layout

- `main.py` — the solver (the entrypoint at the repo root).
- `LICENSE` — MIT.
