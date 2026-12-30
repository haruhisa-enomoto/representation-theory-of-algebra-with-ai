# Loewy filtration / left-modularity probe

Date: 2026-07-13.

```
Loewy filtration and left-modularity probe for L_I.

Per census case with |L_I| <= CAP, computes exactly:
  (P1) Loewy lengths of all indecomposables; whether the Loewy filtration
       elements Z_k = {X : LL(X) <= k} = mod(A/rad^k) are image-closed
       (Lemma LL predicts yes) and LEFT-MODULAR in L_I (Conjecture LM-R);
  (P2) whether every BI-CLOSED element (closed under single-copy quotients
       and submodules, transitively = mod(A/I)) is left-modular — REFUTED
       in general: Lambda_3 gives m = mod(Lambda_3/(rho)) non-left-modular,
       witness pentagon printed;
  (P3) whether a maximal chain of left-modular elements exists PASSING
       THROUGH the Loewy flag (refined supersolvability Conjecture SS-I').

Left-modularity of m: (x v m) ^ y = x v (m ^ y) for all closed x <= y.
Conventions as in the census (subcat.gf2rep machinery).

Usage:  bash tools/uv-run python experiments/image-closed/li_loewy_lm_probe.py
```

| case | L_I | flag closed | flag LM | #biclosed non-LM | LM chain thru flag |
|---|---|---|---|---|---|
| A1 | 2 | True | True | 0 | True |
| A2_linear | 8 | True | True | 0 | True |
| A3_linear | 56 | True | True | 0 | True |
| A3_sink | 64 | True | True | 0 | True |
| A3_source | 64 | True | True | 0 | True |
| loop_x2 | 3 | True | True | 0 | True |
| loop_x3 | 4 | True | True | 0 | True |
| nakayama_lin_n3_r2 | 28 | True | True | 0 | True |
| nakayama_lin_n4_r2 | 100 | True | True | 0 | True |
| nakayama_lin_n4_r3 | 304 | True | True | 0 | True |
| A4_linear | 608 | True | True | 0 | True |
| nakayama_cyc_n2_r2 | 13 | True | True | 0 | True |
| nakayama_cyc_n3_r2 | 45 | True | True | 0 | True |
| nakayama_cyc_n3_r3 | 178 | True | True | 0 | True |
| looptrap_r2 | 20 | True | True | 0 | True |
| looptrap_r3 | 40 | True | True | 3 | True |

Lambda_3's bi-closed non-left-modular elements include m = mod(Lambda_3/(rho)) = {S_u, S_v, M_a}: witness pentagon x = {S_v, M_rho1, N_2} < y = x + {N_1} with (x v m) ^ y = y but x v (m ^ y) = x.
