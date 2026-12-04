"""
PART 2, SCORE 2 - Katz score  ->  Katz.txt

    KS(u, v) = sum over l = 2..6 of  beta^l * (number of length-l routes u -> v),  beta = 0.1

Counting uses a level-by-level (BFS style) expansion from each source node:
level l+1 is built by pushing every count in level l along the adjacency lists.

ASSUMPTION: routes are WALKS (a node may repeat) - the standard Katz definition.
Counting strictly simple paths is exponential and impractical for this graph;
count_simple_paths() is a slow reference version for small graphs / tests.

Run on its own:   python katz.py [K] [path-to-graph-file]
"""

import os
import sys

from graph import load_graph
from ranking import rank, write_top_k

BETA = 0.1
MIN_LEN = 2
MAX_LEN = 6


def routes_by_length(source, adj, max_len):
    """levels[l] = {node: number of length-l routes source -> node}, l = 1..max_len."""
    levels = {}
    current = {source: 1}
    for l in range(1, max_len + 1):
        nxt = {}
        for x, cnt in current.items():
            for y in adj[x]:
                nxt[y] = nxt.get(y, 0) + cnt
        levels[l] = nxt
        current = nxt
    return levels


def katz_scores(nodes, adj, adj_set, beta=BETA, min_len=MIN_LEN, max_len=MAX_LEN):
    """Return a list of (u, v, KS) for every non-existent edge u < v."""
    weight = {l: beta ** l for l in range(min_len, max_len + 1)}
    result = []
    for i, u in enumerate(nodes):
        nu = adj_set[u]
        score = {v: 0.0 for v in nodes[i + 1:] if v not in nu}   # candidates only
        levels = routes_by_length(u, adj, max_len)
        for l in range(min_len, max_len + 1):
            w = weight[l]
            for v, cnt in levels[l].items():
                if v in score:
                    score[v] += w * cnt
        for v, s in score.items():
            result.append((u, v, s))
    return result


def count_simple_paths(adj, s, t, length):
    """Reference: simple paths (no repeated node) of exactly `length` edges.
    Exponential - small graphs only."""
    def dfs(x, remaining, visited):
        if remaining == 0:
            return 1 if x == t else 0
        total = 0
        for y in adj[x]:
            if y not in visited:
                visited.add(y)
                total += dfs(y, remaining - 1, visited)
                visited.remove(y)
        return total
    return dfs(s, length, {s})


def run(k, path=None, out_dir=None):
    nodes, adj, adj_set = load_graph(path)
    ranked = rank(katz_scores(nodes, adj, adj_set))
    out_dir = out_dir or os.path.dirname(os.path.abspath(__file__))
    write_top_k(ranked, k, os.path.join(out_dir, "Katz.txt"), "Katz score (beta=%.1f)" % BETA)


if __name__ == "__main__":
    k = int(sys.argv[1]) if len(sys.argv) > 1 else int(input("Enter K: "))
    run(k, sys.argv[2] if len(sys.argv) > 2 else None)
