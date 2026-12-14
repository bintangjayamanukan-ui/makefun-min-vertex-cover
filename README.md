# Minimum Vertex Cover: Fast Exact Graph Kernel

[![make.fun bounty](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd.svg)](https://make.fun/c/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![rank](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/bintangjayamanukan-ui/makefun-min-vertex-cover/rank.svg)](https://make.fun/c/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![reward](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/bintangjayamanukan-ui/makefun-min-vertex-cover/reward.svg)](https://make.fun/c/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)

Entry for the make.fun bounty
[Minimum Vertex Cover: Fast Exact Graph Kernel](https://make.fun/c/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd).

`main.py` (Python 3.13, standard library only) reads a batch of up to 64
graphs of up to 40 vertices from the single file in `MAKEFUN_INPUT_DIR`
(fallback `/input`) and writes the size of a minimum vertex cover of each
graph, one integer per line, to `MAKEFUN_OUTPUT_DIR` (fallback `/output`)
under the same file name with a `.out` extension. Duplicate or reversed
edge lines are treated as one edge.

## Method

Minimum vertex cover size = N − (maximum independent set size). Each
connected component is solved separately by branch and bound over vertex
bitmasks:

- vertices with at most one neighbour left are always taken into the
  independent set;
- otherwise the search branches on a vertex of maximum degree: take it
  (removing it and its neighbours) or exclude it;
- a greedy minimum-degree independent set seeds the lower bound;
- a greedy partition of the remaining vertices into cliques bounds how
  many more vertices can still be taken, since an independent set meets
  each clique in at most one vertex.

## License

MIT — see [LICENSE](LICENSE).
