"""
Shared helpers: ranking the scored edges and writing the top-K output files.
"""


def rank(scored):
    """Sort (u, v, score) by non-increasing score; ties broken by (u, v)."""
    return sorted(scored, key=lambda t: (-t[2], t[0], t[1]))


def write_top_k(ranked, k, filename, label):
    """Write the top K edges to `filename` and also print them."""
    top = ranked[:k]
    with open(filename, "w") as f:
        f.write("# Top %d non-existent edges by %s\n" % (len(top), label))
        f.write("# rank  node1  node2  score\n")
        for r, (u, v, s) in enumerate(top, 1):
            f.write("%d  %d  %d  %.10f\n" % (r, u, v, s))
    print("\nTop %d by %s  ->  %s" % (len(top), label, filename))
    for r, (u, v, s) in enumerate(top, 1):
        print("%4d  (%d, %d)  %.10f" % (r, u, v, s))
