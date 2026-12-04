"""
PART 1 - Graph storage
----------------------
Reads "contact-high-school-proj-graph.txt" (lines: i j w), ignores the weight w,
and stores the undirected graph as ADJACENCY LISTS.

  adj[x]     : sorted list of neighbours of x   (the required adjacency list)
  adj_set[x] : same neighbours as a set          (fast "is y a neighbour?" checks)
"""

import glob
import os

DEFAULT_FILE = "contact-high-school-proj-graph.txt"


def build_graph(edge_pairs):
    """Return (nodes, adj, adj_set) from an iterable of (a, b) pairs."""
    edges = set()
    for a, b in edge_pairs:
        if a == b:                          # no self edges
            continue
        edges.add((min(a, b), max(a, b)))   # undirected, no multiple edges

    adj = {}
    for a, b in edges:
        adj.setdefault(a, []).append(b)
        adj.setdefault(b, []).append(a)
    for x in adj:
        adj[x].sort()

    nodes = sorted(adj)
    adj_set = {x: set(adj[x]) for x in nodes}
    return nodes, adj, adj_set


def load_graph(path=None):
    """Read 'i j w' lines; w is ignored (treated as 1 for every edge)."""
    if path is None:
        here = os.path.dirname(os.path.abspath(__file__))
        path = os.path.join(here, DEFAULT_FILE)
        if not os.path.exists(path):
            # tolerate a different spelling, e.g. contact_high_school_proj_graph.txt
            matches = sorted(glob.glob(os.path.join(here, "contact*high*school*graph*.txt")))
            if matches:
                path = matches[0]
    pairs = []
    with open(path) as f:
        for line in f:
            parts = line.replace(",", " ").split()
            if len(parts) < 2:
                continue
            pairs.append((int(parts[0]), int(parts[1])))
    return build_graph(pairs)


def count_edges(adj):
    return sum(len(a) for a in adj.values()) // 2