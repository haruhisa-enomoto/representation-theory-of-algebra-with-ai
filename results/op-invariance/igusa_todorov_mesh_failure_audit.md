# Igusa--Todorov audit of synthetic mesh-pivot failures

Script: `experiments/op-invariance/igusa_todorov_mesh_failure_audit.py`  
Command: `uv run python experiments/op-invariance/igusa_todorov_mesh_failure_audit.py`  
Input: `data/op-invariance/mesh_pivot_reciprocity_sweep.json`  
Date: 2026-07-16T12:09:12+09:00

This is a mechanism audit, not an indecomposable-count search.  The
radical-depth Euler recursion and weak boundary condition C are the
number-free realizability conditions of Igusa--Todorov, specialized
to the unit-valued synthetic specimens.

- reciprocity failures audited: 25
- satisfying A: 25
- satisfying B: 19
- satisfying weak C: 0
- satisfying both B and weak C: 0
- all-proxy, Hom-like failures: 12; all fail weak C: 12

Thus none of the 25 synthetic reciprocity failures passes the
Igusa--Todorov interior-plus-boundary realizability gate.  In
particular, the twelve failures that pass every earlier sweep proxy
and have an entrywise nonnegative total Hom-like matrix are rejected
by the injective-socle hammock separation condition C, not by total
Hom positivity.  This does not prove reciprocity for realizable AR
quivers; it identifies the missing structural input.

Exact literature source: K. Igusa and G. Todorov, A numerical characterization of finite Auslander-Reiten quivers, Main Theorem 2.1 and Definition 1.14; references/derived/text/igusa-todorov-numerical-characterization-finite-ar-quivers.txt, lines 229-404 and 647-789.
