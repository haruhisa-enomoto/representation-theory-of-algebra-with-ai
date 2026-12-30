# L_I Sperner / bottom-heavy probe

Date: 2026-07-12. Script: `experiments/image-closed/li_sperner_bh_probe.py`;
input: the census closed-set masks (schema v4).

Command: `bash tools/uv-run python experiments/image-closed/li_sperner_bh_probe.py`

```
Sperner and bottom-heavy probe for the image-closed lattices L_I.

Reads the closed-set masks computed by the census
(data/image-closed/li_small_census.json, schema v4) and checks, per case:

  * BH-I: bottom-heaviness of the rank profile, a_k >= a_{n-k} for all
    k <= n/2 (the L_I analogue of the bh-campaign bottom-heavy law for L_Q;
    note the opposite-symmetry analogue of OP is automatic for L_I, thread
    ledger row 6, so BH/unimodality/Sperner carry the content).
  * S-I: the Sperner property, width(L_I) = max rank size, for cases with
    |L_I| <= CAP. Width is computed exactly by Dilworth's theorem: minimum
    chain cover = |L| - (maximum matching in the strict-comparability
    bipartite graph), via Kuhn's augmenting-path algorithm on the transitive
    (subset) relation of the closed masks.

Conventions: as in the census; ranks = cardinalities of closed sets
(grading of the convex geometry, ledger row 1).

Usage:  bash tools/uv-run python experiments/image-closed/li_sperner_bh_probe.py
```

| case | L_I count | max level | bottom-heavy | width | Sperner |
|---|---|---|---|---|---|
| A1 | 2 | 1 | True | 1 | True |
| A2_linear | 8 | 3 | True | 3 | True |
| A3_linear | 56 | 17 | True | 17 | True |
| A3_sink | 64 | 20 | True | 20 | True |
| A3_source | 64 | 20 | True | 20 | True |
| A4_linear | 608 | 137 | True | 137 | True |
| A4_sink3 | 784 | 186 | True | 186 | True |
| A4_zigzag | 880 | 216 | True | None | None |
| loop_x2 | 3 | 1 | True | 1 | True |
| loop_x3 | 4 | 1 | True | 1 | True |
| nakayama_lin_n3_r2 | 28 | 9 | True | 9 | True |
| nakayama_lin_n4_r2 | 100 | 28 | True | 28 | True |
| nakayama_lin_n4_r3 | 304 | 73 | True | 73 | True |
| nakayama_cyc_n2_r2 | 13 | 5 | True | 5 | True |
| nakayama_cyc_n3_r2 | 45 | 13 | True | 13 | True |
| nakayama_cyc_n3_r3 | 178 | 40 | True | 40 | True |
| looptrap_r2 | 20 | 6 | False | 6 | True |
| looptrap_r3 | 40 | 10 | False | 10 | True |
| d4_subspace | 2816 | 627 | True | None | None |
| two_socket_trap | 736 | 171 | False | 171 | True |
| A5_linear | 9440 | 1710 | True | None | None |
| A5_zigzag | 18752 | 3769 | True | None | None |

All bottom-heavy: **False**.
All Sperner where width computed (|L_I| <= 800): **True**.
