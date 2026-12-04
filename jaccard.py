"""
PART 2, SCORE 1 - Jaccard's coefficient  ->  Jaccard.txt

    JC(u, v) = |N(u) ∩ N(v)| / |N(u) ∪ N(v)|,   |union| = d(u) + d(v) - |inter|

Run on its own:   python jaccard.py [K] [path-to-graph-file]
"""

import os
import sys

from graph import load_graph, count_edges
from ranking import rank, write_top_k


def jaccard_scores(nodes, adj_set):
    """Return a list of (u, v, JC) for every non-existent edge u < v."""
    result = []
    for i, u in enumerate(nodes):
        nu = adj_set[u]
        for v in nodes[i + 1:]:
            if v in nu:                     # existing edge -> not a candidate
                continue
            nv = adj_set[v]
            inter = len(nu & nv)
            union = len(nu) + len(nv) - inter
            result.append((u, v, inter / union if union else 0.0))
    return result


def run(k, path=None, out_dir=None):
    nodes, adj, adj_set = load_graph(path)
    ranked = rank(jaccard_scores(nodes, adj_set))
    out_dir = out_dir or os.path.dirname(os.path.abspath(__file__))
    write_top_k(ranked, k, os.path.join(out_dir, "Jaccard.txt"), "Jaccard's coefficient")


if __name__ == "__main__":
    k = int(sys.argv[1]) if len(sys.argv) > 1 else int(input("Enter K: "))
    run(k, sys.argv[2] if len(sys.argv) > 2 else None)
