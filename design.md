# Lab Exam 3 - Link Prediction: Design Description

## File layout (one file per question/part)
| File | Question / purpose |
|------|--------------------|
| `graph.py` | Part 1 - read the dataset, store the graph as adjacency lists |
| `jaccard.py` | Part 2, score 1 - Jaccard's coefficient -> `Jaccard.txt` |
| `katz.py` | Part 2, score 2 - Katz score (beta = 0.1, lengths 2..6) -> `Katz.txt` |
| `ranking.py` | Shared: sort by score, write/print top K |
| `main.py` | Runs everything |
| `test_cases.py` | Test cases |

## Design
1. **Graph:** each line `i j w` is read, `w` ignored. Each undirected edge is kept once
   (duplicates and self edges removed) and stored as sorted adjacency lists. A set copy of
   each list is derived for fast membership tests and intersections.
2. **Candidates (U - E):** every pair `u < v` that is not an edge (about 47,483 for 327 nodes).
3. **Jaccard:** `|N(u) ∩ N(v)| / |N(u) ∪ N(v)|`, with union = `d(u) + d(v) - common`; 0 if union is empty.
4. **Katz:** `sum_{l=2..6} 0.1^l * (#length-l routes u -> v)`. For each source node a
   level-by-level (BFS style) expansion pushes counts along the adjacency lists, one level
   at a time. Cost is about 5 * 2|E| operations per source.
   *Assumption:* routes are walks (standard Katz). Strict simple-path counting is exponential
   and not practical at this density; `count_simple_paths` is a reference version for small graphs.
5. **Ranking:** non-increasing score, ties broken by `(u, v)`; top K printed and written to files.

## How to run
    python main.py 50                 # both outputs
    python jaccard.py 50              # only Jaccard.txt
    python katz.py 50                 # only Katz.txt
    python test_cases.py              # tests
Place `contact-high-school-proj-graph.txt` in the same folder (or pass its path as the last argument).
