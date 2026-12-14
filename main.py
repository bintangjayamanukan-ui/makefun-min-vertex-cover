"""Exact minimum vertex cover size for a batch of graphs (N <= 40).

Reads the single batch file in MAKEFUN_INPUT_DIR (fallback /input) and
writes one answer per graph to MAKEFUN_OUTPUT_DIR (fallback /output),
same file name with a .out extension.

Method: minimum vertex cover = N - (maximum independent set size).
Each connected component is solved apart by branch and bound over vertex
bitmasks: vertices with at most one neighbour left are always taken,
otherwise we branch on a vertex of maximum degree (take it together with
removing its neighbours, or exclude it). A greedy independent set seeds
the lower bound, and a greedy partition of the remaining vertices into
cliques bounds how many more can still be taken, since an independent
set meets each clique in at most one vertex.
"""

import os
import sys

sys.setrecursionlimit(10000)


def max_independent(adj, n):
    """Size of a maximum independent set; adj[v] is a neighbour bitmask."""
    closed = [adj[v] | (1 << v) for v in range(n)]
    remaining = (1 << n) - 1
    total = 0
    while remaining:
        # Flood-fill one connected component.
        comp = remaining & -remaining
        frontier = comp
        while frontier:
            nbrs = 0
            m = frontier
            while m:
                lsb = m & -m
                nbrs |= adj[lsb.bit_length() - 1]
                m ^= lsb
            frontier = nbrs & remaining & ~comp
            comp |= frontier
        remaining &= ~comp
        total += _component_alpha(adj, closed, comp)
    return total


def _component_alpha(adj, closed, comp):
    # Greedy lower bound: repeatedly take a vertex of minimum degree.
    cand = comp
    greedy = 0
    while cand:
        best_v = -1
        best_d = 100
        m = cand
        while m:
            lsb = m & -m
            v = lsb.bit_length() - 1
            d = (adj[v] & cand).bit_count()
            if d < best_d:
                best_d = d
                best_v = v
                if d == 0:
                    break
            m ^= lsb
        greedy += 1
        cand &= ~closed[best_v]

    # If the greedy set already meets the clique-cover bound for the
    # whole component, it is optimal and no search is needed.
    rest = comp
    cliques = 0
    while rest:
        cliques += 1
        if cliques > greedy:
            break
        pool = rest
        while pool:
            lsb = pool & -pool
            v = lsb.bit_length() - 1
            rest &= ~lsb
            pool &= adj[v]
    if cliques <= greedy:
        return greedy

    best = [greedy]

    def search(cand, taken, adj=adj, closed=closed, best=best):
        # Reduction: take every vertex with at most one neighbour left.
        while True:
            if not cand:
                if taken > best[0]:
                    best[0] = taken
                return
            if taken + cand.bit_count() <= best[0]:
                return
            branch_v = -1
            branch_d = 1
            reduced = False
            m = cand
            while m:
                lsb = m & -m
                v = lsb.bit_length() - 1
                d = (adj[v] & cand).bit_count()
                if d <= 1:
                    taken += 1
                    cand &= ~closed[v]
                    reduced = True
                    break
                if d > branch_d:
                    branch_d = d
                    branch_v = v
                m ^= lsb
            if not reduced:
                break
        # Clique-cover bound: partition cand into cliques greedily; an
        # independent set takes at most one vertex from each clique.
        limit = best[0] - taken
        rest = cand
        cliques = 0
        while rest:
            cliques += 1
            if cliques > limit:
                break
            pool = rest
            while pool:
                lsb = pool & -pool
                v = lsb.bit_length() - 1
                rest &= ~lsb
                pool &= adj[v]
        if cliques <= limit:
            return
        # Branch on a maximum-degree vertex: take it, or exclude it.
        search(cand & ~closed[branch_v], taken + 1)
        search(cand & ~(1 << branch_v), taken)

    search(comp, 0)
    return best[0]


def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return ""
    pos = 0
    t = nums[pos]
    pos += 1
    answers = []
    for _ in range(t):
        n = nums[pos]
        m = nums[pos + 1]
        pos += 2
        adj = [0] * n
        for _ in range(m):
            u = nums[pos]
            v = nums[pos + 1]
            pos += 2
            adj[u] |= 1 << v
            adj[v] |= 1 << u
        answers.append(str(n - max_independent(adj, n)))
    return "\n".join(answers) + "\n"


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    names = [name for name in os.listdir(in_dir) if name.endswith(".in")]
    if not names:
        names = os.listdir(in_dir)
    name = sorted(names)[0]
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read()
    result = solve(data)
    os.makedirs(out_dir, exist_ok=True)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "w") as fh:
        fh.write(result)


if __name__ == "__main__":
    main()
