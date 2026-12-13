# AI Log

## 2026-12-01 — Clickstream scope and ingestion

I asked Codex to explain the Clickstream dataset and draft a Python script to count
link records. I kept the October 2026 English release as a fixed snapshot for
reproducibility and ran the script on the SI504 server after reviewing its argument.
It reported 21,809,417 link records. I also kept the proposed data contract and moved
the parsing into a shared reader so the graph builder could use the same `link` filter.

## 2026-12-02 — Directed graph and minimum-click routes

I asked Codex to help build the directed adjacency-list graph and complete the BFS
route finder and tests. I kept threshold filtering and ran the graph builder at both
1,000 and 2,000 to see how the cutoff affected graph size. I kept the tests for a
shorter path, an unreachable reverse direction, and a source equal to its destination
because each checks a routing behavior I can explain.

## 2026-12-08 — Progress review and repository migration

I asked Codex to recover the SI504 work and identify what remained for SI507. I kept the
published BFS implementation as the starting point and chose a separate repository
under my own GitHub account. I authorized the migration and kept the existing commits
on the new `main` so their original history would still be available.

## 2026-12-08 — Proposal check-in

I asked Codex to help prepare the proposal and check-in. I kept the A− target, the
terminal output from the Clickstream count, and the new repository link. The proposal
described Dijkstra as planned work because the implementation at that point was BFS.

## 2026-12-12 to 2026-12-13 — Weighted routes

I asked Codex to implement Dijkstra and test a case in which the most likely route
takes more clicks. I kept the same directed graph for both algorithms and normalized
counts over retained outgoing edges so their scopes would match. I kept the test with
a 20% direct route and a 72% two-step route because it catches an implementation that
returns the first route found to the destination.

## 2026-12-13 — Three exploration modes

I asked Codex to connect common next hops, route comparison and click-distance
exploration in one CLI. I kept the interactive menu so all three queries can reuse one
graph load. I kept a subprocess test that exercises the command-line entry point against
a compressed fixture and used the full dump to find a real example in which BFS and
Dijkstra choose different routes.

## 2026-12-13 — Final repository and reproducibility

I asked Codex to complete the specification, README and AI log, then verify the
project from a fresh clone. I kept Dijkstra with a linear-scan frontier as the
comparison because both versions answer the same weighted query. I kept a download
script and exact setup commands so the teaching team can obtain the same dataset and
run the code on a separate machine.
