# Minimum Spanning Tree Blitz — Fastest Solver

Exact MST solver in a single `main.py` (Python 3.13, standard library only).

## How it runs

For each test the grader mounts the graph at `/input/<id>.in` and reads the
answer from `/output/<id>.out`. Standard input is closed and standard output
is not read. The program writes one line: the total weight of a minimum
spanning tree, or `-1` when the graph is not connected (a one-vertex graph
answers `0`).

## Method

Kruskal's algorithm: sort the edges by weight, then union-find (iterative
path halving, union by size). Input is parsed as bytes with `map(int, ...)`.
Loops are dropped before sorting; duplicate edges and equal weights are
handled naturally. Python integers hold totals beyond 2^63.

## Local checks

All 7 kit examples pass byte-for-byte against the reference outputs, and the
practice test (17,600 vertices, 50,600 edges) runs in about 0.15–0.17 s locally.
Four extra stress tests (50,000 vertices / 100,000 edges, equal weights,
disconnected, long chain, answers above 2^63) match an independent Prim
reference solver.
