# Relative OP for torsion(-free) classes of Dynkin type A through A4

Generated: 2026-07-12T10:49:17+09:00

Command: `bash tools/uv-run python experiments/relative-program/dynkin_type_a_relative_op.py`

Conventions: finite-dimensional right modules over `kQ`; `R` means `i -> i+1`,
and arrows act `M_i -> M_j`. Each torsion or torsion-free class carries its
induced exact structure. Rank is the number of indecomposable isoclasses.
The calculation uses GF(2), but the type-A result is field-independent:
components normalize because interval Hom spaces have dimension at most one,
and kernel/cokernel multiplicities are recovered from Hom-character maps whose
ranks are 0 or 1 by a field-independent interval-composition test.

## Result

All 318 representative exact-category instances satisfy graded OP;
hence all 804 instances over every orientation of A2, A3, and A4 do.
Weak OP therefore also holds throughout this scope.

| type | orientation representative (orbit) | torsion | torsion-free | checked | graded failures | weak failures | nonpalindromic | nonunimodal | lower-half dominance failures |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| A2 | R (R, L) | 5 | 5 | 10 | 0 | 0 | 0 | 0 | 0 |
| A3 | RR (RR, LL) | 14 | 14 | 28 | 0 | 0 | 0 | 0 | 0 |
| A3 | RL (RL, LR) | 14 | 14 | 28 | 0 | 0 | 2 | 0 | 0 |
| A4 | RRR (RRR, LLL) | 42 | 42 | 84 | 0 | 0 | 0 | 0 | 0 |
| A4 | RRL (RRL, LRR, LLR, RLL) | 42 | 42 | 84 | 0 | 0 | 11 | 0 | 0 |
| A4 | RLR (RLR, LRL) | 42 | 42 | 84 | 0 | 0 | 16 | 0 | 0 |

The equality is not just an isomorphism of the two closure systems. For linear
A3, the torsion class `{[1,1],[1,2],[1,3],[2,2],[2,3]}` has common profile
`[1, 3, 5, 5, 3, 1]`, but none of its
`120` ground-set permutations identifies
the deflation-closed and inflation-closed families.

## Certification anchors

- Catalan counts are 5, 14, 42 on both torsion and torsion-free sides.
- Ambient closure counts are `(n+1)!`, with the expected Mahonian profiles.
- The 13 nonzero zigzag A3 torsion-free deflation totals reproduce the archived trace table.
- The formal trace identities are checked class-by-class on the non-starved sides.
- Every joint epi/mono is kernel/cokernel checked after explicit direct-sum construction.
- Kernel/cokernel multisegments are field-independent by the Hom-character rank-0/1 argument in the audit note.
- Vector duality swaps the complete deflation/inflation production tables for every representative.
- The full per-class profiles and minimal Horn implications are in the paired JSON file.

Data: `data/relative-program/dynkin_type_a_relative_op_a2_a4_v1.json`.
