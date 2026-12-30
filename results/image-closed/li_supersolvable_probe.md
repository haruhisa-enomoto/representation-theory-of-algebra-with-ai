# L_I supersolvability probe

Date: 2026-07-13. Exact left-modular-chain test; cases with |L_I| <= 200.

```
Supersolvability probe for the image-closed lattices L_I.

Reads the census closed-set masks (schema v4) and, for each case with
|L_I| <= CAP, decides supersolvability exactly: a finite lattice is
supersolvable iff it has a maximal chain of left-modular elements
(m is left-modular iff (x v m) ^ y = x v (m ^ y) for all x <= y).
L_I is graded by cardinality, so maximal chains are cover chains adding
one indecomposable at a time; we DFS over covers through left-modular
elements only.

Context: distributive lattices are supersolvable, so the question is
whether any NON-distributive L_I is supersolvable (for L_Q the rigidity
ladder has distributive strictly inside supersolvable; two-geometries
row 31 reading).

Usage:  bash tools/uv-run python experiments/image-closed/li_supersolvable_probe.py
```

| case | L_I count | distributive | #left-modular | supersolvable |
|---|---|---|---|---|
| A1 | 2 | True | 2 | True |
| A2_linear | 8 | True | 8 | True |
| A3_linear | 56 | False | 40 | True |
| A3_sink | 64 | True | 64 | True |
| A3_source | 64 | True | 64 | True |
| loop_x2 | 3 | True | 3 | True |
| loop_x3 | 4 | True | 4 | True |
| nakayama_lin_n3_r2 | 28 | False | 20 | True |
| nakayama_lin_n4_r2 | 100 | False | 52 | True |
| nakayama_cyc_n2_r2 | 13 | False | 7 | True |
| nakayama_cyc_n3_r2 | 45 | False | 18 | True |
| nakayama_cyc_n3_r3 | 178 | False | 28 | True |
| looptrap_r2 | 20 | True | 20 | True |
| looptrap_r3 | 40 | False | 28 | True |
