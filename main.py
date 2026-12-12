"""Shortest Path Blitz solver.

Reads N M Q, then M directed edges u v w (non-negative integer weights),
then Q queries s t. Prints the exact shortest distance for each query,
or -1 when unreachable.

Strategy: group queries by source and run one Dijkstra per distinct
source, stopping as soon as every target for that source is settled.
Fast bulk input parsing and array-based adjacency keep it lean.
"""
import sys
from heapq import heappush, heappop


def solve() -> None:
    data = sys.stdin.buffer.read().split()
    if len(data) < 3:
        return
    it = iter(data)
    n = int(next(it)); m = int(next(it)); q = int(next(it))
    adj = [[] for _ in range(n)]
    edges = []
    max_node = -1
    min_node = n + 1
    for _ in range(m):
        u = int(next(it)); v = int(next(it)); w = int(next(it))
        edges.append((u, v, w))
        if u > max_node: max_node = u
        if v > max_node: max_node = v
        if u < min_node: min_node = u
        if v < min_node: min_node = v
    queries = []
    for _ in range(q):
        s = int(next(it)); t = int(next(it))
        queries.append((s, t))
        if s > max_node: max_node = s
        if t > max_node: max_node = t
        if s < min_node: min_node = s
        if t < min_node: min_node = t
    offset = 1 if (min_node >= 1 and max_node == n) else 0
    size = max(n, max_node - offset + 1)
    if size > n:
        adj = [[] for _ in range(size)]
    for u, v, w in edges:
        adj[u - offset].append((v - offset, w))

    by_source = {}
    for idx, (s, t) in enumerate(queries):
        by_source.setdefault(s - offset, []).append((t - offset, idx))

    answers = [-1] * q
    INF = float("inf")
    for source, targets in by_source.items():
        remaining = {t for t, _ in targets}
        dist = {}
        heap = [(0, source)]
        dist[source] = 0
        while heap and remaining:
            d, u = heappop(heap)
            if d != dist.get(u):
                continue
            if u in remaining:
                remaining.discard(u)
                if not remaining:
                    break
            for v, w in adj[u]:
                nd = d + w
                if nd < dist.get(v, INF):
                    dist[v] = nd
                    heappush(heap, (nd, v))
        for t, idx in targets:
            answers[idx] = dist.get(t, -1)
    sys.stdout.write("\n".join(map(str, answers)) + ("\n" if q else ""))


if __name__ == "__main__":
    solve()
