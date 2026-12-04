"""
Runs the whole project: Part 1 (graph) + Part 2 (Jaccard and Katz).

    python main.py [K] [path-to-graph-file]
"""

import sys

from graph import load_graph, count_edges
import jaccard
import katz


def main():
    k = int(sys.argv[1]) if len(sys.argv) > 1 else int(input("Enter K: "))
    path = sys.argv[2] if len(sys.argv) > 2 else None

    nodes, adj, adj_set = load_graph(path)
    
    e = count_edges(adj)
    print("|V| = %d, |E| = %d, candidate edges = %d"
          % (len(nodes), e, len(nodes) * (len(nodes) - 1) // 2 - e))

    jaccard.run(k, path)
    katz.run(k, path)


if __name__ == "__main__":
    main()
