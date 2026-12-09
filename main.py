"""Shortest Path Blitz -- fast exact single-source shortest paths.

Reads one case from /input/<id>.in and writes the answers to
/output/<id>.out. Standard input and output are not used.

For every query (s, t) the answer is the least total weight of a directed
path from s to t, or -1 when t is unreachable; s == t answers 0. Weights
are non-negative integers up to 10**12 and path totals can pass 2**53, so
all arithmetic is exact Python integers -- never floats.

Method: Dijkstra with a binary heap, once per distinct query source,
stopping as soon as every distinct target of that source is settled.
Repeated query pairs are answered from the same run, so the work per test
is bounded by the total reach of its sources, not by the number of
queries.
"""

import os
from heapq import heappush, heappop

INF = 1 << 62  # larger than any possible path: (N-1) * 10**12 < 2.5e16


def solve(data):
    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]
    q = nums[2]

    adj = [[] for _ in range(n)]
    it = iter(nums[3:3 + 3 * m])
    for u, v, w in zip(it, it, it):
        adj[u].append((v, w))

    # Group query indices by source; each source is searched once.
    by_src = {}
    it = iter(nums[3 + 3 * m:3 + 3 * m + 2 * q])
    for qi, (s, t) in enumerate(zip(it, it)):
        lst = by_src.get(s)
        if lst is None:
            by_src[s] = [(qi, t)]
        else:
            lst.append((qi, t))

    ans = [-1] * q
    push = heappush
    pop = heappop

    for s, qlist in by_src.items():
        targets = set()
        for _, t in qlist:
            if t != s:
                targets.add(t)
        if not targets:
            for qi, _ in qlist:
                ans[qi] = 0
            continue

        dist = [INF] * n
        dist[s] = 0
        heap = [(0, s)]
        remaining = len(targets)
        found = {}
        while heap:
            d, u = pop(heap)
            if d != dist[u]:
                continue
            if u in targets:
                found[u] = d
                remaining -= 1
                if remaining == 0:
                    break
            for v, w in adj[u]:
                nd = d + w
                if nd < dist[v]:
                    dist[v] = nd
                    push(heap, (nd, v))

        for qi, t in qlist:
            if t == s:
                ans[qi] = 0
            else:
                r = found.get(t)
                if r is not None:
                    ans[qi] = r

    return ("\n".join(map(str, ans)) + "\n").encode()


def main():
    in_dir = "/input"
    out_dir = "/output"
    names = os.listdir(in_dir)
    in_path = os.path.join(in_dir, names[0])
    with open(in_path, "rb") as f:
        data = f.read()
    out = solve(data)
    base = os.path.splitext(names[0])[0]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, base + ".out"), "wb") as f:
        f.write(out)


if __name__ == "__main__":
    main()
