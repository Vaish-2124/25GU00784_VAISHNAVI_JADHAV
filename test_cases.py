"""
Test cases for all parts.   Run:  python test_cases.py
"""

from graph import build_graph
from jaccard import jaccard_scores
from katz import katz_scores, routes_by_length, count_simple_paths, BETA
from ranking import rank


def test_graph_cleaning():
    # duplicates, reversed pairs and self edges are removed
    nodes, adj, adj_set = build_graph([(1, 2), (2, 1), (1, 2), (3, 3), (2, 3)])
    assert adj == {1: [2], 2: [1, 3], 3: [2]}


def test_jaccard_path_graph():
    # path 1-2-3-4, non-edges: (1,3), (1,4), (2,4)
    nodes, adj, adj_set = build_graph([(1, 2), (2, 3), (3, 4)])
    jc = {(u, v): s for u, v, s in jaccard_scores(nodes, adj_set)}
    assert set(jc) == {(1, 3), (1, 4), (2, 4)}
    assert abs(jc[(1, 3)] - 0.5) < 1e-12
    assert abs(jc[(2, 4)] - 0.5) < 1e-12
    assert jc[(1, 4)] == 0.0


def test_complete_graph_has_no_candidates():
    nodes, adj, adj_set = build_graph([(1, 2), (2, 3), (1, 3)])
    assert jaccard_scores(nodes, adj_set) == []
    assert katz_scores(nodes, adj, adj_set) == []


def test_katz_matches_simple_paths_for_short_lengths():
    edges = [(1, 2), (2, 3), (3, 4), (4, 5), (1, 5), (2, 6), (6, 4), (3, 6), (7, 1), (7, 3)]
    nodes, adj, adj_set = build_graph(edges)
    for u in nodes:
        levels = routes_by_length(u, adj, 3)
        for v in nodes:
            if v > u and v not in adj_set[u]:
                for l in (2, 3):
                    assert levels[l].get(v, 0) == count_simple_paths(adj, u, v, l)


def test_katz_hand_computed():
    # path 1-2-3-4, pair (1,3): routes of length 2, 4, 6 = 1, 3, 8 (odd lengths: 0)
    nodes, adj, adj_set = build_graph([(1, 2), (2, 3), (3, 4)])
    ks = {(u, v): s for u, v, s in katz_scores(nodes, adj, adj_set)}
    expected = BETA ** 2 * 1 + BETA ** 4 * 3 + BETA ** 6 * 8
    assert abs(ks[(1, 3)] - expected) < 1e-12


def test_ranking_and_tie_break():
    ranked = rank([(1, 3, 0.5), (2, 4, 0.5), (1, 4, 0.0)])
    assert [(u, v) for u, v, _ in ranked] == [(1, 3), (2, 4), (1, 4)]


if __name__ == "__main__":
    tests = [v for k, v in sorted(globals().items()) if k.startswith("test_")]
    for t in tests:
        t()
        print("PASS", t.__name__)
    print("All %d tests passed." % len(tests))
