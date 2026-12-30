# Active-defect corner-exchange probe

Date: 2026-07-15T08:46:33+09:00

Command: uv run python experiments/op-invariance/active_defect_corner_exchange_probe.py

Finite-dimensional right modules over GF(2), in canonical QPA oracle order. For R in the noninjective AR vertices, P_R=Proj union tau^-R. Heredity is tested by kernels of right add(P_R)-approximations. For L in Sub(P_R)-P_R, active Z are the simple contravariant-defect factors at tau^-Z of a universal left add(P_R)-approximation of L; splitting its redundant target summands gives the same defect as the minimal approximation. An edge R -> (R-Z) union {tau L} is retained only when Z is active and the target exact structure is hereditary. Masks and indices are zero-based.

## Summary

| case | H / Boolean | Q / S | edges | components | unbalanced | Q no S | Q multi-S | reflection Q->S | coordinate duality |
|---|---:|---:|---:|---:|---:|---:|---:|---|---|
| A3_zigzag | 8 / 8 | 8 / 8 | 0 | 8 | 0 | 0 | 0 | True | True |
| D4_hereditary | 162 / 256 | 104 / 104 | 86 | 92 | 0 | 0 | 7 | False | False |
| lollipop_r3 | 16 / 32 | 6 / 6 | 10 | 6 | 0 | 0 | 0 | True | True |
| comm_square | 70 / 128 | 24 / 24 | 68 | 14 | 0 | 0 | 9 | True | True |
| crossing | 114 / 256 | 24 / 24 | 139 | 16 | 0 | 0 | 13 | True | True |
| loop_two_exits | 133 / 256 | 52 / 52 | 96 | 56 | 0 | 0 | 3 | False | False |
| star_tail | 254 / 512 | 104 / 104 | 192 | 104 | 0 | 0 | 7 | False | False |

Every displayed active component is rankwise Q/S-balanced and every Q state reaches at least one S state. This is exact evidence over GF(2), not a proof of a universal component theorem. Nonconfluence persists on the commutative square and crossing.

## Divergence tests

| case | raw mismatches | label mismatches | pair-type rank | pair flow | endpoint-gradient rank | endpoint flow |
|---|---:|---:|---:|---|---:|---|
| A3_zigzag | 0 | 0 | 0 / 0 | True | 0 / 0 | True |
| D4_hereditary | 47 | 47 | 7 / 8 | False | 7 / 8 | False |
| lollipop_r3 | 0 | 0 | 3 / 3 | True | 3 / 3 | True |
| comm_square | 33 | 33 | 9 / 10 | False | 6 / 7 | False |
| crossing | 75 | 75 | 11 / 12 | False | 7 / 8 | False |
| loop_two_exits | 45 | 45 | 8 / 9 | False | 7 / 8 | False |
| star_tail | 86 | 86 | 8 / 9 | False | 8 / 9 | False |

The pair-type ansatz gives one rational weight to each ordered exchange type (removed Z, inserted tau L). The endpoint-gradient ansatz restricts that weight to a_inserted-a_removed. A strict rank increase after adjoining the Q-minus-S column is an exact inconsistency certificate. These failures exclude the two natural local degree formulas, not every possible context-dependent flow.

## Endpoint reflection and coordinate symmetry

| case | truncated tau strings | reflection H | reflection Q->S | reflection componentwise | any componentwise coordinate duality |
|---|---|---|---|---|---|
| A3_zigzag | [[0], [1], [2]] | True | True | True | True |
| D4_hereditary | [[0, 8], [1, 9], [2, 10], [3, 11]] | False | False | False | False |
| lollipop_r3 | [[0, 4, 6, 5], [1]] | True | True | True | True |
| comm_square | [[1, 8], [2, 7], [3, 9, 10]] | True | True | True | True |
| crossing | [[0, 8], [3, 9, 12], [4, 10, 11]] | True | True | True | True |
| loop_two_exits | [[0, 7, 6, 10], [1, 8], [2, 9]] | False | False | False | False |
| star_tail | [[0, 10], [2, 11], [3, 12], [4, 9, 13]] | False | False | False | False |

Endpoint reflection reverses each AR tau-string after its injective endpoint is deleted. It explains the lollipop, commutative-square, and crossing component balances, but it fails on D4, loop-two-exits, and star-tail. On those asymmetric controls the full incidence-graph isomorphism test finds no coordinate permutation carrying Q states to S states inside each component. Thus coordinate symmetry is not the general explanation for the observed balance.

## Lollipop certificate

Source R=[4, 5]. Active candidate swaps:

- L=4, Z=4 gives R'=[0, 5]; hereditary=False; failure target module 5, kernel summand 6.
- L=4, Z=5 gives R'=[0, 4]; hereditary=False; failure target module 2, kernel summand 5.
- L=5, Z=5 gives R'=[4, 6]; hereditary=True.

Both active choices for fixed L=4 are nonhereditary, whereas L=5,Z=5 is legal.

## Commutative-square nonconfluence

The Q source R=[7, 10] reaches distinct S normals [[1, 3], [3, 10]].

- [7, 10] -> [1, 7] -> [1, 3]; labels (L=8,Z=10), (L=9,Z=7).
- [7, 10] -> [3, 10]; labels (L=9,Z=7).

## Exactness and scope

QPA constructs right add(P_R)-approximations of all indecomposables. They are epic because P_R contains the ambient projectives; heredity is equivalent to every kernel summand lying in P_R. For activity, the script uses the universal evaluation map from L to copies of the indecomposables of P_R. It is a left approximation; after splitting redundant target summands it is the minimal left approximation plus a zero component. The same summands split from the cokernel, so the contravariant defect is unchanged. Its active S_Z multiplicity is the cokernel rank of Hom(tau^-Z,P0) -> Hom(tau^-Z,N). The graph uses both this factor test and a separately recomputed hereditary target.

Scope: exactly the seven displayed GF(2) controls. Component balance and Q-to-S reachability remain computational observations. The lollipop legality failure and commutative-square nonconfluence are the certified negative statements already isolated above.
