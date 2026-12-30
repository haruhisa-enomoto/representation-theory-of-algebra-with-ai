# Exact-structure interpolation between L_Q(A) and tors(A): first data

Date: 2026-07-02  |  Script: `scripts/python/exact_structure_interpolation_small.py`  |  Data: `data/exact_structure_interpolation_small.json`

Convention: right modules, maps along arrows, GF(2) (results field-independent for these algebras).
For D a set of AR conflations (walls), T_D = additive subcategories closed under all quotients and under extensions of the exact structure E_D (defect supported in D). T_(split) = L_Q(A), T_(all AR) = tors(A). Reduction lemma: indecomposable ends suffice.

## k[x]/x^3 (hand-derived extension table)

walls (AR conflations at): M1, M2

| D | size | graded | meet-dist | SDjoin | SDmeet | distributive | #JI | #MI | rank sizes |
|---|------|--------|-----------|--------|--------|--------------|-----|-----|------------|
| (split) | 4 | True | True | True | True | True | 3 | 3 | [1, 1, 1, 1] |
| M1 | 3 | True | True | True | True | True | 2 | 2 | [1, 1, 1] |
| M2 | 3 | True | True | True | True | True | 2 | 2 | [1, 1, 1] |
| M1,M2 | 2 | True | True | True | True | True | 1 | 1 | [1, 1] |

## A_2 path algebra, orientation R, field GF(2)

walls (AR conflations at): M[1,1]
D -> T_D monotone: True; injective (faithfulness): True

| D | size | graded | meet-dist | SDjoin | SDmeet | distributive | #JI | #MI | rank sizes |
|---|------|--------|-----------|--------|--------|--------------|-----|-----|------------|
| (split) | 6 | True | True | True | True | True | 3 | 3 | [1, 2, 2, 1] |
| M[1,1] | 5 | False | False | True | True | False | 3 | 3 |  |

## A_3 path algebra, orientation RR, field GF(2)

walls (AR conflations at): M[1,1], M[1,2], M[2,2]
D -> T_D monotone: True; injective (faithfulness): True

| D | size | graded | meet-dist | SDjoin | SDmeet | distributive | #JI | #MI | rank sizes |
|---|------|--------|-----------|--------|--------|--------------|-----|-----|------------|
| (split) | 24 | True | True | True | True | True | 6 | 6 | [1, 3, 5, 6, 5, 3, 1] |
| M[1,1] | 20 | False | False | True | True | False | 6 | 6 |  |
| M[1,2] | 22 | False | False | True | True | False | 6 | 6 |  |
| M[2,2] | 20 | False | False | True | True | False | 6 | 6 |  |
| M[1,1],M[1,2] | 18 | False | False | True | True | False | 6 | 6 |  |
| M[1,1],M[2,2] | 17 | False | False | True | True | False | 6 | 6 |  |
| M[1,2],M[2,2] | 17 | False | False | True | True | False | 6 | 6 |  |
| M[1,1],M[1,2],M[2,2] | 14 | False | False | True | True | False | 6 | 6 |  |

## A_3 path algebra, orientation RL, field GF(2)

walls (AR conflations at): M[1,1], M[1,3], M[3,3]
D -> T_D monotone: True; injective (faithfulness): True

| D | size | graded | meet-dist | SDjoin | SDmeet | distributive | #JI | #MI | rank sizes |
|---|------|--------|-----------|--------|--------|--------------|-----|-----|------------|
| (split) | 24 | True | True | True | False | False | 6 | 7 | [1, 3, 5, 6, 5, 3, 1] |
| M[1,1] | 22 | False | False | True | True | False | 6 | 6 |  |
| M[1,3] | 21 | False | False | False | False | False | 6 | 7 |  |
| M[3,3] | 22 | False | False | True | True | False | 6 | 6 |  |
| M[1,1],M[1,3] | 17 | False | False | False | False | False | 6 | 6 |  |
| M[1,1],M[3,3] | 20 | False | False | True | True | False | 6 | 6 |  |
| M[1,3],M[3,3] | 17 | False | False | False | False | False | 6 | 6 |  |
| M[1,1],M[1,3],M[3,3] | 14 | False | False | True | True | False | 6 | 6 |  |

## A_4 path algebra, orientation RRR, field GF(2)

walls (AR conflations at): M[1,1], M[1,2], M[1,3], M[2,2], M[2,3], M[3,3]
D -> T_D monotone: True; injective (faithfulness): True

| D | size | graded | meet-dist | SDjoin | SDmeet | distributive | #JI | #MI | rank sizes |
|---|------|--------|-----------|--------|--------|--------------|-----|-----|------------|
| (split) | 120 | True | True | None | None | None | 10 | 10 | [1, 4, 9, 15, 20, 22, 20, 15, 9, 4, 1] |
| M[1,1] | 102 | False | False | None | None | None | 10 | 10 |  |
| M[1,2] | 108 | False | False | None | None | None | 10 | 10 |  |
| M[1,3] | 114 | False | False | None | None | None | 10 | 10 |  |
| M[2,2] | 100 | False | False | None | None | None | 10 | 10 |  |
| M[2,3] | 110 | False | False | None | None | None | 10 | 10 |  |
| M[3,3] | 100 | False | False | None | None | None | 10 | 10 |  |
| M[1,1],M[1,2] | 90 | False | False | None | None | None | 10 | 10 |  |
| M[1,1],M[1,3] | 96 | False | False | None | None | None | 10 | 10 |  |
| M[1,1],M[2,2] | 86 | False | False | None | None | None | 10 | 10 |  |
| M[1,1],M[2,3] | 94 | False | False | None | None | None | 10 | 10 |  |
| M[1,1],M[3,3] | 85 | False | False | None | None | None | 10 | 10 |  |
| M[1,2],M[1,3] | 102 | False | False | None | None | None | 10 | 10 |  |
| M[1,2],M[2,2] | 84 | False | False | None | None | None | 10 | 10 |  |
| M[1,2],M[2,3] | 100 | False | False | None | None | None | 10 | 10 |  |
| M[1,2],M[3,3] | 90 | False | False | None | None | None | 10 | 10 |  |
| M[1,3],M[2,2] | 94 | False | False | None | None | None | 10 | 10 |  |
| M[1,3],M[2,3] | 100 | False | False | None | None | None | 10 | 10 |  |
| M[1,3],M[3,3] | 95 | False | False | None | None | None | 10 | 10 |  |
| M[2,2],M[2,3] | 90 | False | False | None | None | None | 10 | 10 |  |
| M[2,2],M[3,3] | 85 | False | False | None | None | None | 10 | 10 |  |
| M[2,3],M[3,3] | 85 | False | False | None | None | None | 10 | 10 |  |
| M[1,1],M[1,2],M[1,3] | 84 | False | False | None | None | None | 10 | 10 |  |
| M[1,1],M[1,2],M[2,2] | 70 | False | False | None | None | None | 10 | 10 |  |
| M[1,1],M[1,2],M[2,3] | 84 | False | False | None | None | None | 10 | 10 |  |
| M[1,1],M[1,2],M[3,3] | 75 | False | False | None | None | None | 10 | 10 |  |
| M[1,1],M[1,3],M[2,2] | 80 | False | False | None | None | None | 10 | 10 |  |
| M[1,1],M[1,3],M[2,3] | 84 | False | False | None | None | None | 10 | 10 |  |
| M[1,1],M[1,3],M[3,3] | 80 | False | False | None | None | None | 10 | 10 |  |
| M[1,1],M[2,2],M[2,3] | 78 | False | False | None | None | None | 10 | 10 |  |
| M[1,1],M[2,2],M[3,3] | 73 | False | False | None | None | None | 10 | 10 |  |
| M[1,1],M[2,3],M[3,3] | 73 | False | False | None | None | None | 10 | 10 |  |
| M[1,2],M[1,3],M[2,2] | 78 | False | False | None | None | None | 10 | 10 |  |
| M[1,2],M[1,3],M[2,3] | 90 | False | False | None | None | None | 10 | 10 |  |
| M[1,2],M[1,3],M[3,3] | 85 | False | False | None | None | None | 10 | 10 |  |
| M[1,2],M[2,2],M[2,3] | 76 | False | False | None | None | None | 10 | 10 |  |
| M[1,2],M[2,2],M[3,3] | 72 | False | False | None | None | None | 10 | 10 |  |
| M[1,2],M[2,3],M[3,3] | 78 | False | False | None | None | None | 10 | 10 |  |
| M[1,3],M[2,2],M[2,3] | 82 | False | False | None | None | None | 10 | 10 |  |
| M[1,3],M[2,2],M[3,3] | 80 | False | False | None | None | None | 10 | 10 |  |
| M[1,3],M[2,3],M[3,3] | 74 | False | False | None | None | None | 10 | 10 |  |
| M[2,2],M[2,3],M[3,3] | 70 | False | False | None | None | None | 10 | 10 |  |
| M[1,1],M[1,2],M[1,3],M[2,2] | 64 | False | False | None | None | None | 10 | 10 |  |
| M[1,1],M[1,2],M[1,3],M[2,3] | 74 | False | False | None | None | None | 10 | 10 |  |
| M[1,1],M[1,2],M[1,3],M[3,3] | 70 | False | False | None | None | None | 10 | 10 |  |
| M[1,1],M[1,2],M[2,2],M[2,3] | 64 | False | False | None | None | None | 10 | 10 |  |
| M[1,1],M[1,2],M[2,2],M[3,3] | 60 | False | False | None | None | None | 10 | 10 |  |
| M[1,1],M[1,2],M[2,3],M[3,3] | 66 | False | False | None | None | None | 10 | 10 |  |
| M[1,1],M[1,3],M[2,2],M[2,3] | 70 | False | False | None | None | None | 10 | 10 |  |
| M[1,1],M[1,3],M[2,2],M[3,3] | 68 | False | False | None | None | None | 10 | 10 |  |
| M[1,1],M[1,3],M[2,3],M[3,3] | 62 | False | False | None | None | None | 10 | 10 |  |
| M[1,1],M[2,2],M[2,3],M[3,3] | 61 | False | False | None | None | None | 10 | 10 |  |
| M[1,2],M[1,3],M[2,2],M[2,3] | 68 | False | False | None | None | None | 10 | 10 |  |
| M[1,2],M[1,3],M[2,2],M[3,3] | 67 | False | False | None | None | None | 10 | 10 |  |
| M[1,2],M[1,3],M[2,3],M[3,3] | 67 | False | False | None | None | None | 10 | 10 |  |
| M[1,2],M[2,2],M[2,3],M[3,3] | 60 | False | False | None | None | None | 10 | 10 |  |
| M[1,3],M[2,2],M[2,3],M[3,3] | 61 | False | False | None | None | None | 10 | 10 |  |
| M[1,1],M[1,2],M[1,3],M[2,2],M[2,3] | 56 | False | False | None | None | None | 10 | 10 |  |
| M[1,1],M[1,2],M[1,3],M[2,2],M[3,3] | 55 | False | False | None | None | None | 10 | 10 |  |
| M[1,1],M[1,2],M[1,3],M[2,3],M[3,3] | 55 | False | False | None | None | None | 10 | 10 |  |
| M[1,1],M[1,2],M[2,2],M[2,3],M[3,3] | 51 | False | False | None | None | None | 10 | 10 |  |
| M[1,1],M[1,3],M[2,2],M[2,3],M[3,3] | 52 | False | False | None | None | None | 10 | 10 |  |
| M[1,2],M[1,3],M[2,2],M[2,3],M[3,3] | 51 | False | False | None | None | None | 10 | 10 |  |
| M[1,1],M[1,2],M[1,3],M[2,2],M[2,3],M[3,3] | 42 | False | False | None | None | None | 10 | 10 |  |

## Highlight: zigzag A_3 (the non-distributive case, junction at M[1,3])

Ext data (all nonzero classes; Y = quotient end, X = sub end):

- `0 -> M[2,2] -> M[1,2] -> M[1,1] -> 0`, defect support ['M[1,1]', 'M[1,3]']
- `0 -> M[2,3] -> M[1,3] -> M[1,1] -> 0`, defect support ['M[1,1]']
- `0 -> M[2,2] -> M[1,2]+M[2,3] -> M[1,3] -> 0`, defect support ['M[1,3]']
- `0 -> M[1,2] -> M[1,3] -> M[3,3] -> 0`, defect support ['M[3,3]']
- `0 -> M[2,2] -> M[2,3] -> M[3,3] -> 0`, defect support ['M[1,3]', 'M[3,3]']

Exact laws fitted on all 8 subsets D (walls: end-walls M[1,1], M[3,3]; junction wall M[1,3]):

- SDjoin(T_D) fails iff the junction wall is in D without both end-walls.
- SDmeet(T_D) holds iff D contains an end-wall, and contains the junction wall only together with both end-walls.
- #MI = 7 (= #JI + delta, delta = 1) iff D contains no end-wall; #MI = 6 = #JI otherwise: the defect delta dissolves exactly when an end-wall enters D.

Explicit SDjoin violation in T_{M[1,3]}: x = add(S1+P1+S2), y = Gen(P3), z = Gen(M13);
x v y = x v z = mod A but x v (y^z) = add(S1+P1+S2+S3). Mechanism: the wall kills the
intermediate closed set {M11,M12,M13,M22,M33} (contains AR-ends M22, M13 but not M23),
merging two joins that are distinct in L_Q.

## Blocking table (defect stratification of L_Q(zigzag A3) minus tors)

- {M[1,1],M[2,2]}: killed by minimal wall-sets [['M[1,1]', 'M[1,3]']]
- {M[2,2],M[3,3]}: killed by minimal wall-sets [['M[1,3]', 'M[3,3]']]
- {M[1,1],M[1,2],M[3,3]}: killed by minimal wall-sets [['M[3,3]']]
- {M[1,1],M[2,2],M[3,3]}: killed by minimal wall-sets [['M[1,1]', 'M[1,3]'], ['M[1,3]', 'M[3,3]']]
- {M[1,1],M[2,3],M[3,3]}: killed by minimal wall-sets [['M[1,1]']]
- {M[1,1],M[1,2],M[2,2],M[3,3]}: killed by minimal wall-sets [['M[3,3]']]
- {M[1,1],M[1,3],M[2,2],M[3,3]}: killed by minimal wall-sets [['M[1,3]']]
- {M[1,1],M[2,2],M[2,3],M[3,3]}: killed by minimal wall-sets [['M[1,1]']]
- {M[1,1],M[1,2],M[1,3],M[2,2],M[3,3]}: killed by minimal wall-sets [['M[1,3]']]
- {M[1,1],M[1,3],M[2,2],M[2,3],M[3,3]}: killed by minimal wall-sets [['M[1,3]']]

## Addendum: A_4 all-orientation sweep (fast SD criterion)

### A_4 path algebra, orientation RRR, field GF(2)  (monotone=True, injective=True)

| D | size | graded | SDjoin | SDmeet | #JI | #MI |
|---|------|--------|--------|--------|-----|-----|
| (split) | 120 | True | True | True | 10 | 10 |
| M[1,1] | 102 | False | True | True | 10 | 10 |
| M[1,2] | 108 | False | True | True | 10 | 10 |
| M[1,3] | 114 | False | True | True | 10 | 10 |
| M[2,2] | 100 | False | True | True | 10 | 10 |
| M[2,3] | 110 | False | True | True | 10 | 10 |
| M[3,3] | 100 | False | True | True | 10 | 10 |
| M[1,1],M[1,2] | 90 | False | True | True | 10 | 10 |
| M[1,1],M[1,3] | 96 | False | True | True | 10 | 10 |
| M[1,1],M[2,2] | 86 | False | True | True | 10 | 10 |
| M[1,1],M[2,3] | 94 | False | True | True | 10 | 10 |
| M[1,1],M[3,3] | 85 | False | True | True | 10 | 10 |
| M[1,2],M[1,3] | 102 | False | True | True | 10 | 10 |
| M[1,2],M[2,2] | 84 | False | True | True | 10 | 10 |
| M[1,2],M[2,3] | 100 | False | True | True | 10 | 10 |
| M[1,2],M[3,3] | 90 | False | True | True | 10 | 10 |
| M[1,3],M[2,2] | 94 | False | True | True | 10 | 10 |
| M[1,3],M[2,3] | 100 | False | True | True | 10 | 10 |
| M[1,3],M[3,3] | 95 | False | True | True | 10 | 10 |
| M[2,2],M[2,3] | 90 | False | True | True | 10 | 10 |
| M[2,2],M[3,3] | 85 | False | True | True | 10 | 10 |
| M[2,3],M[3,3] | 85 | False | True | True | 10 | 10 |
| M[1,1],M[1,2],M[1,3] | 84 | False | True | True | 10 | 10 |
| M[1,1],M[1,2],M[2,2] | 70 | False | True | True | 10 | 10 |
| M[1,1],M[1,2],M[2,3] | 84 | False | True | True | 10 | 10 |
| M[1,1],M[1,2],M[3,3] | 75 | False | True | True | 10 | 10 |
| M[1,1],M[1,3],M[2,2] | 80 | False | True | True | 10 | 10 |
| M[1,1],M[1,3],M[2,3] | 84 | False | True | True | 10 | 10 |
| M[1,1],M[1,3],M[3,3] | 80 | False | True | True | 10 | 10 |
| M[1,1],M[2,2],M[2,3] | 78 | False | True | True | 10 | 10 |
| M[1,1],M[2,2],M[3,3] | 73 | False | True | True | 10 | 10 |
| M[1,1],M[2,3],M[3,3] | 73 | False | True | True | 10 | 10 |
| M[1,2],M[1,3],M[2,2] | 78 | False | True | True | 10 | 10 |
| M[1,2],M[1,3],M[2,3] | 90 | False | True | True | 10 | 10 |
| M[1,2],M[1,3],M[3,3] | 85 | False | True | True | 10 | 10 |
| M[1,2],M[2,2],M[2,3] | 76 | False | True | True | 10 | 10 |
| M[1,2],M[2,2],M[3,3] | 72 | False | True | True | 10 | 10 |
| M[1,2],M[2,3],M[3,3] | 78 | False | True | True | 10 | 10 |
| M[1,3],M[2,2],M[2,3] | 82 | False | True | True | 10 | 10 |
| M[1,3],M[2,2],M[3,3] | 80 | False | True | True | 10 | 10 |
| M[1,3],M[2,3],M[3,3] | 74 | False | True | True | 10 | 10 |
| M[2,2],M[2,3],M[3,3] | 70 | False | True | True | 10 | 10 |
| M[1,1],M[1,2],M[1,3],M[2,2] | 64 | False | True | True | 10 | 10 |
| M[1,1],M[1,2],M[1,3],M[2,3] | 74 | False | True | True | 10 | 10 |
| M[1,1],M[1,2],M[1,3],M[3,3] | 70 | False | True | True | 10 | 10 |
| M[1,1],M[1,2],M[2,2],M[2,3] | 64 | False | True | True | 10 | 10 |
| M[1,1],M[1,2],M[2,2],M[3,3] | 60 | False | True | True | 10 | 10 |
| M[1,1],M[1,2],M[2,3],M[3,3] | 66 | False | True | True | 10 | 10 |
| M[1,1],M[1,3],M[2,2],M[2,3] | 70 | False | True | True | 10 | 10 |
| M[1,1],M[1,3],M[2,2],M[3,3] | 68 | False | True | True | 10 | 10 |
| M[1,1],M[1,3],M[2,3],M[3,3] | 62 | False | True | True | 10 | 10 |
| M[1,1],M[2,2],M[2,3],M[3,3] | 61 | False | True | True | 10 | 10 |
| M[1,2],M[1,3],M[2,2],M[2,3] | 68 | False | True | True | 10 | 10 |
| M[1,2],M[1,3],M[2,2],M[3,3] | 67 | False | True | True | 10 | 10 |
| M[1,2],M[1,3],M[2,3],M[3,3] | 67 | False | True | True | 10 | 10 |
| M[1,2],M[2,2],M[2,3],M[3,3] | 60 | False | True | True | 10 | 10 |
| M[1,3],M[2,2],M[2,3],M[3,3] | 61 | False | True | True | 10 | 10 |
| M[1,1],M[1,2],M[1,3],M[2,2],M[2,3] | 56 | False | True | True | 10 | 10 |
| M[1,1],M[1,2],M[1,3],M[2,2],M[3,3] | 55 | False | True | True | 10 | 10 |
| M[1,1],M[1,2],M[1,3],M[2,3],M[3,3] | 55 | False | True | True | 10 | 10 |
| M[1,1],M[1,2],M[2,2],M[2,3],M[3,3] | 51 | False | True | True | 10 | 10 |
| M[1,1],M[1,3],M[2,2],M[2,3],M[3,3] | 52 | False | True | True | 10 | 10 |
| M[1,2],M[1,3],M[2,2],M[2,3],M[3,3] | 51 | False | True | True | 10 | 10 |
| M[1,1],M[1,2],M[1,3],M[2,2],M[2,3],M[3,3] | 42 | False | True | True | 10 | 10 |

### A_4 path algebra, orientation RRL, field GF(2)  (monotone=True, injective=True)

| D | size | graded | SDjoin | SDmeet | #JI | #MI |
|---|------|--------|--------|--------|-----|-----|
| (split) | 120 | True | True | False | 10 | 12 |
| M[1,1] | 102 | False | True | False | 10 | 12 |
| M[1,2] | 112 | False | True | False | 10 | 12 |
| M[1,4] | 112 | False | False | False | 10 | 11 |
| M[2,2] | 110 | False | True | False | 10 | 11 |
| M[2,4] | 105 | False | False | False | 10 | 12 |
| M[4,4] | 114 | False | True | False | 10 | 11 |
| M[1,1],M[1,2] | 94 | False | True | False | 10 | 12 |
| M[1,1],M[1,4] | 94 | False | False | False | 10 | 11 |
| M[1,1],M[2,2] | 94 | False | True | False | 10 | 11 |
| M[1,1],M[2,4] | 90 | False | False | False | 10 | 12 |
| M[1,1],M[4,4] | 96 | False | True | False | 10 | 11 |
| M[1,2],M[1,4] | 100 | False | False | False | 10 | 11 |
| M[1,2],M[2,2] | 100 | False | True | True | 10 | 10 |
| M[1,2],M[2,4] | 100 | False | False | False | 10 | 12 |
| M[1,2],M[4,4] | 106 | False | True | False | 10 | 12 |
| M[1,4],M[2,2] | 102 | False | False | False | 10 | 11 |
| M[1,4],M[2,4] | 92 | False | False | False | 10 | 11 |
| M[1,4],M[4,4] | 100 | False | False | False | 10 | 10 |
| M[2,2],M[2,4] | 85 | False | False | False | 10 | 11 |
| M[2,2],M[4,4] | 104 | False | True | True | 10 | 10 |
| M[2,4],M[4,4] | 99 | False | False | False | 10 | 11 |
| M[1,1],M[1,2],M[1,4] | 82 | False | False | False | 10 | 11 |
| M[1,1],M[1,2],M[2,2] | 84 | False | True | True | 10 | 10 |
| M[1,1],M[1,2],M[2,4] | 85 | False | False | False | 10 | 12 |
| M[1,1],M[1,2],M[4,4] | 88 | False | True | False | 10 | 12 |
| M[1,1],M[1,4],M[2,2] | 86 | False | False | False | 10 | 11 |
| M[1,1],M[1,4],M[2,4] | 77 | False | False | False | 10 | 11 |
| M[1,1],M[1,4],M[4,4] | 84 | False | False | False | 10 | 10 |
| M[1,1],M[2,2],M[2,4] | 74 | False | False | False | 10 | 11 |
| M[1,1],M[2,2],M[4,4] | 88 | False | True | True | 10 | 10 |
| M[1,1],M[2,4],M[4,4] | 84 | False | False | False | 10 | 11 |
| M[1,2],M[1,4],M[2,2] | 88 | False | False | False | 10 | 10 |
| M[1,2],M[1,4],M[2,4] | 83 | False | False | False | 10 | 11 |
| M[1,2],M[1,4],M[4,4] | 90 | False | True | True | 10 | 10 |
| M[1,2],M[2,2],M[2,4] | 78 | False | False | False | 10 | 10 |
| M[1,2],M[2,2],M[4,4] | 94 | False | True | True | 10 | 10 |
| M[1,2],M[2,4],M[4,4] | 94 | False | False | False | 10 | 12 |
| M[1,4],M[2,2],M[2,4] | 75 | False | False | False | 10 | 11 |
| M[1,4],M[2,2],M[4,4] | 90 | False | False | False | 10 | 10 |
| M[1,4],M[2,4],M[4,4] | 74 | False | False | False | 10 | 10 |
| M[2,2],M[2,4],M[4,4] | 80 | False | False | False | 10 | 10 |
| M[1,1],M[1,2],M[1,4],M[2,2] | 72 | False | False | False | 10 | 10 |
| M[1,1],M[1,2],M[1,4],M[2,4] | 68 | False | False | False | 10 | 11 |
| M[1,1],M[1,2],M[1,4],M[4,4] | 74 | False | True | True | 10 | 10 |
| M[1,1],M[1,2],M[2,2],M[2,4] | 67 | False | False | False | 10 | 10 |
| M[1,1],M[1,2],M[2,2],M[4,4] | 78 | False | True | True | 10 | 10 |
| M[1,1],M[1,2],M[2,4],M[4,4] | 79 | False | False | False | 10 | 12 |
| M[1,1],M[1,4],M[2,2],M[2,4] | 64 | False | False | False | 10 | 11 |
| M[1,1],M[1,4],M[2,2],M[4,4] | 76 | False | False | False | 10 | 10 |
| M[1,1],M[1,4],M[2,4],M[4,4] | 62 | False | False | False | 10 | 10 |
| M[1,1],M[2,2],M[2,4],M[4,4] | 69 | False | False | False | 10 | 10 |
| M[1,2],M[1,4],M[2,2],M[2,4] | 62 | False | False | False | 10 | 10 |
| M[1,2],M[1,4],M[2,2],M[4,4] | 78 | False | True | True | 10 | 10 |
| M[1,2],M[1,4],M[2,4],M[4,4] | 67 | False | False | False | 10 | 10 |
| M[1,2],M[2,2],M[2,4],M[4,4] | 73 | False | False | False | 10 | 10 |
| M[1,4],M[2,2],M[2,4],M[4,4] | 61 | False | False | False | 10 | 10 |
| M[1,1],M[1,2],M[1,4],M[2,2],M[2,4] | 51 | False | False | False | 10 | 10 |
| M[1,1],M[1,2],M[1,4],M[2,2],M[4,4] | 64 | False | True | True | 10 | 10 |
| M[1,1],M[1,2],M[1,4],M[2,4],M[4,4] | 55 | False | False | False | 10 | 10 |
| M[1,1],M[1,2],M[2,2],M[2,4],M[4,4] | 62 | False | False | False | 10 | 10 |
| M[1,1],M[1,4],M[2,2],M[2,4],M[4,4] | 52 | False | False | False | 10 | 10 |
| M[1,2],M[1,4],M[2,2],M[2,4],M[4,4] | 51 | False | True | True | 10 | 10 |
| M[1,1],M[1,2],M[1,4],M[2,2],M[2,4],M[4,4] | 42 | False | True | True | 10 | 10 |

### A_4 path algebra, orientation RLR, field GF(2)  (monotone=True, injective=False)

| D | size | graded | SDjoin | SDmeet | #JI | #MI |
|---|------|--------|--------|--------|-----|-----|
| (split) | 120 | True | True | False | 10 | 12 |
| M[1,1] | 108 | False | True | False | 10 | 11 |
| M[1,3] | 116 | False | True | False | 10 | 11 |
| M[1,4] | 110 | False | False | False | 10 | 13 |
| M[2,3] | 100 | False | True | False | 10 | 14 |
| M[3,3] | 120 | True | True | False | 10 | 12 |
| M[3,4] | 108 | False | True | False | 10 | 11 |
| M[1,1],M[1,3] | 104 | False | True | True | 10 | 10 |
| M[1,1],M[1,4] | 98 | False | False | False | 10 | 12 |
| M[1,1],M[2,3] | 92 | False | True | False | 10 | 13 |
| M[1,1],M[3,3] | 108 | False | True | False | 10 | 11 |
| M[1,1],M[3,4] | 96 | False | True | False | 10 | 11 |
| M[1,3],M[1,4] | 94 | False | False | False | 10 | 11 |
| M[1,3],M[2,3] | 88 | False | True | False | 10 | 12 |
| M[1,3],M[3,3] | 116 | False | True | False | 10 | 11 |
| M[1,3],M[3,4] | 104 | False | True | False | 10 | 11 |
| M[1,4],M[2,3] | 92 | False | False | False | 10 | 14 |
| M[1,4],M[3,3] | 110 | False | False | False | 10 | 13 |
| M[1,4],M[3,4] | 86 | False | False | False | 10 | 12 |
| M[2,3],M[3,3] | 100 | False | True | False | 10 | 14 |
| M[2,3],M[3,4] | 90 | False | True | False | 10 | 12 |
| M[3,3],M[3,4] | 104 | False | True | True | 10 | 10 |
| M[1,1],M[1,3],M[1,4] | 76 | False | False | False | 10 | 10 |
| M[1,1],M[1,3],M[2,3] | 80 | False | True | False | 10 | 11 |
| M[1,1],M[1,3],M[3,3] | 104 | False | True | True | 10 | 10 |
| M[1,1],M[1,3],M[3,4] | 92 | False | True | False | 10 | 11 |
| M[1,1],M[1,4],M[2,3] | 84 | False | False | False | 10 | 13 |
| M[1,1],M[1,4],M[3,3] | 98 | False | False | False | 10 | 12 |
| M[1,1],M[1,4],M[3,4] | 76 | False | False | False | 10 | 12 |
| M[1,1],M[2,3],M[3,3] | 92 | False | True | False | 10 | 13 |
| M[1,1],M[2,3],M[3,4] | 82 | False | True | False | 10 | 12 |
| M[1,1],M[3,3],M[3,4] | 92 | False | True | True | 10 | 10 |
| M[1,3],M[1,4],M[2,3] | 74 | False | False | False | 10 | 12 |
| M[1,3],M[1,4],M[3,3] | 94 | False | False | False | 10 | 11 |
| M[1,3],M[1,4],M[3,4] | 76 | False | False | False | 10 | 11 |
| M[1,3],M[2,3],M[3,3] | 82 | False | True | False | 10 | 11 |
| M[1,3],M[2,3],M[3,4] | 80 | False | False | False | 10 | 11 |
| M[1,3],M[3,3],M[3,4] | 100 | False | True | True | 10 | 10 |
| M[1,4],M[2,3],M[3,3] | 92 | False | False | False | 10 | 14 |
| M[1,4],M[2,3],M[3,4] | 73 | False | False | False | 10 | 12 |
| M[1,4],M[3,3],M[3,4] | 82 | False | False | False | 10 | 11 |
| M[2,3],M[3,3],M[3,4] | 86 | False | True | False | 10 | 11 |
| M[1,1],M[1,3],M[1,4],M[2,3] | 60 | False | False | False | 10 | 11 |
| M[1,1],M[1,3],M[1,4],M[3,3] | 76 | False | False | False | 10 | 10 |
| M[1,1],M[1,3],M[1,4],M[3,4] | 62 | False | False | False | 10 | 11 |
| M[1,1],M[1,3],M[2,3],M[3,3] | 74 | False | True | True | 10 | 10 |
| M[1,1],M[1,3],M[2,3],M[3,4] | 72 | False | False | False | 10 | 11 |
| M[1,1],M[1,3],M[3,3],M[3,4] | 88 | False | True | True | 10 | 10 |
| M[1,1],M[1,4],M[2,3],M[3,3] | 84 | False | False | False | 10 | 13 |
| M[1,1],M[1,4],M[2,3],M[3,4] | 66 | False | False | False | 10 | 12 |
| M[1,1],M[1,4],M[3,3],M[3,4] | 72 | False | False | False | 10 | 12 |
| M[1,1],M[2,3],M[3,3],M[3,4] | 78 | False | True | False | 10 | 11 |
| M[1,3],M[1,4],M[2,3],M[3,3] | 68 | False | False | False | 10 | 11 |
| M[1,3],M[1,4],M[2,3],M[3,4] | 61 | False | False | False | 10 | 11 |
| M[1,3],M[1,4],M[3,3],M[3,4] | 68 | False | False | False | 10 | 10 |
| M[1,3],M[2,3],M[3,3],M[3,4] | 72 | False | True | True | 10 | 10 |
| M[1,4],M[2,3],M[3,3],M[3,4] | 69 | False | False | False | 10 | 11 |
| M[1,1],M[1,3],M[1,4],M[2,3],M[3,3] | 55 | False | False | False | 10 | 10 |
| M[1,1],M[1,3],M[1,4],M[2,3],M[3,4] | 50 | False | False | False | 10 | 11 |
| M[1,1],M[1,3],M[1,4],M[3,3],M[3,4] | 56 | False | True | True | 10 | 10 |
| M[1,1],M[1,3],M[2,3],M[3,3],M[3,4] | 64 | False | True | True | 10 | 10 |
| M[1,1],M[1,4],M[2,3],M[3,3],M[3,4] | 62 | False | False | False | 10 | 12 |
| M[1,3],M[1,4],M[2,3],M[3,3],M[3,4] | 51 | False | False | False | 10 | 10 |
| M[1,1],M[1,3],M[1,4],M[2,3],M[3,3],M[3,4] | 42 | False | True | True | 10 | 10 |

### A_4 path algebra, orientation RLL, field GF(2)  (monotone=True, injective=True)

| D | size | graded | SDjoin | SDmeet | #JI | #MI |
|---|------|--------|--------|--------|-----|-----|
| (split) | 120 | True | True | False | 10 | 12 |
| M[1,1] | 114 | False | True | False | 10 | 11 |
| M[1,3] | 105 | False | False | False | 10 | 12 |
| M[1,4] | 112 | False | False | False | 10 | 11 |
| M[3,3] | 110 | False | True | False | 10 | 11 |
| M[3,4] | 112 | False | True | False | 10 | 12 |
| M[4,4] | 102 | False | True | False | 10 | 12 |
| M[1,1],M[1,3] | 99 | False | False | False | 10 | 11 |
| M[1,1],M[1,4] | 100 | False | False | False | 10 | 10 |
| M[1,1],M[3,3] | 104 | False | True | True | 10 | 10 |
| M[1,1],M[3,4] | 106 | False | True | False | 10 | 12 |
| M[1,1],M[4,4] | 96 | False | True | False | 10 | 11 |
| M[1,3],M[1,4] | 92 | False | False | False | 10 | 11 |
| M[1,3],M[3,3] | 85 | False | False | False | 10 | 11 |
| M[1,3],M[3,4] | 100 | False | False | False | 10 | 12 |
| M[1,3],M[4,4] | 90 | False | False | False | 10 | 12 |
| M[1,4],M[3,3] | 102 | False | False | False | 10 | 11 |
| M[1,4],M[3,4] | 100 | False | False | False | 10 | 11 |
| M[1,4],M[4,4] | 94 | False | False | False | 10 | 11 |
| M[3,3],M[3,4] | 100 | False | True | True | 10 | 10 |
| M[3,3],M[4,4] | 94 | False | True | False | 10 | 11 |
| M[3,4],M[4,4] | 94 | False | True | False | 10 | 12 |
| M[1,1],M[1,3],M[1,4] | 74 | False | False | False | 10 | 10 |
| M[1,1],M[1,3],M[3,3] | 80 | False | False | False | 10 | 10 |
| M[1,1],M[1,3],M[3,4] | 94 | False | False | False | 10 | 12 |
| M[1,1],M[1,3],M[4,4] | 84 | False | False | False | 10 | 11 |
| M[1,1],M[1,4],M[3,3] | 90 | False | False | False | 10 | 10 |
| M[1,1],M[1,4],M[3,4] | 90 | False | True | True | 10 | 10 |
| M[1,1],M[1,4],M[4,4] | 84 | False | False | False | 10 | 10 |
| M[1,1],M[3,3],M[3,4] | 94 | False | True | True | 10 | 10 |
| M[1,1],M[3,3],M[4,4] | 88 | False | True | True | 10 | 10 |
| M[1,1],M[3,4],M[4,4] | 88 | False | True | False | 10 | 12 |
| M[1,3],M[1,4],M[3,3] | 75 | False | False | False | 10 | 11 |
| M[1,3],M[1,4],M[3,4] | 83 | False | False | False | 10 | 11 |
| M[1,3],M[1,4],M[4,4] | 77 | False | False | False | 10 | 11 |
| M[1,3],M[3,3],M[3,4] | 78 | False | False | False | 10 | 10 |
| M[1,3],M[3,3],M[4,4] | 74 | False | False | False | 10 | 11 |
| M[1,3],M[3,4],M[4,4] | 85 | False | False | False | 10 | 12 |
| M[1,4],M[3,3],M[3,4] | 88 | False | False | False | 10 | 10 |
| M[1,4],M[3,3],M[4,4] | 86 | False | False | False | 10 | 11 |
| M[1,4],M[3,4],M[4,4] | 82 | False | False | False | 10 | 11 |
| M[3,3],M[3,4],M[4,4] | 84 | False | True | True | 10 | 10 |
| M[1,1],M[1,3],M[1,4],M[3,3] | 61 | False | False | False | 10 | 10 |
| M[1,1],M[1,3],M[1,4],M[3,4] | 67 | False | False | False | 10 | 10 |
| M[1,1],M[1,3],M[1,4],M[4,4] | 62 | False | False | False | 10 | 10 |
| M[1,1],M[1,3],M[3,3],M[3,4] | 73 | False | False | False | 10 | 10 |
| M[1,1],M[1,3],M[3,3],M[4,4] | 69 | False | False | False | 10 | 10 |
| M[1,1],M[1,3],M[3,4],M[4,4] | 79 | False | False | False | 10 | 12 |
| M[1,1],M[1,4],M[3,3],M[3,4] | 78 | False | True | True | 10 | 10 |
| M[1,1],M[1,4],M[3,3],M[4,4] | 76 | False | False | False | 10 | 10 |
| M[1,1],M[1,4],M[3,4],M[4,4] | 74 | False | True | True | 10 | 10 |
| M[1,1],M[3,3],M[3,4],M[4,4] | 78 | False | True | True | 10 | 10 |
| M[1,3],M[1,4],M[3,3],M[3,4] | 62 | False | False | False | 10 | 10 |
| M[1,3],M[1,4],M[3,3],M[4,4] | 64 | False | False | False | 10 | 11 |
| M[1,3],M[1,4],M[3,4],M[4,4] | 68 | False | False | False | 10 | 11 |
| M[1,3],M[3,3],M[3,4],M[4,4] | 67 | False | False | False | 10 | 10 |
| M[1,4],M[3,3],M[3,4],M[4,4] | 72 | False | False | False | 10 | 10 |
| M[1,1],M[1,3],M[1,4],M[3,3],M[3,4] | 51 | False | True | True | 10 | 10 |
| M[1,1],M[1,3],M[1,4],M[3,3],M[4,4] | 52 | False | False | False | 10 | 10 |
| M[1,1],M[1,3],M[1,4],M[3,4],M[4,4] | 55 | False | False | False | 10 | 10 |
| M[1,1],M[1,3],M[3,3],M[3,4],M[4,4] | 62 | False | False | False | 10 | 10 |
| M[1,1],M[1,4],M[3,3],M[3,4],M[4,4] | 64 | False | True | True | 10 | 10 |
| M[1,3],M[1,4],M[3,3],M[3,4],M[4,4] | 51 | False | False | False | 10 | 10 |
| M[1,1],M[1,3],M[1,4],M[3,3],M[3,4],M[4,4] | 42 | False | True | True | 10 | 10 |

Key facts: the zigzag-A3 per-junction phase laws fail on all non-linear A_4 orientations;
for RLR, D = {wall M[2,3]}: #MI = 14 > 12 = split value with #JI = 10 fixed — the wall splits
the copoint at M[3,4] (mu_D = 2 > mu = 1); delta_D is non-monotone along the Boolean.

## Addendum 2 (22:40): relative copoint theory verified

- R1 (copoints = transversal complements of the minimal-support hypergraph): verified on all 96
  (D, N) pairs of A3 linear + A3 zigzag against the enumerated lattices.
- R3 (escape hypergraph at Fac-prime roots): the A4 RLR splitting example is reproduced exactly:
  C_H = E - {M[3,4], M[1,4], M[2,4]}, Esc_D(C_H) = {{M[2,3], M[4,4]}} via the F_D-conflation
  0 -> M[4,4] -> M[2,4] -> M[2,3] -> 0, mu_D(M[3,4]) = 2.
- Alternation depth of cl_D (Fac/Filt_D tower): D = empty gives 1, D = all gives 2 (DIJ);
  intermediate D reach depth 3 (RLR, D = {w(M[1,4])}, S = {M[1,4], M[2,2]}) and depth 4
  (RLR, D = {w(M[1,1]), w(M[1,4]), w(M[3,4])}, S = {M[1,1], M[2,2], M[3,4]}).
  So no bounded Fac/Filt_D normal form exists for intermediate exact structures.
See agents/codex/2026-07-02-2240-relative-copoint-theorem.md.

## Addendum 3 (2026-07-03 06:05): escape calculus verified

Effective local computation of Cop_D(N): escape pairs P(C_H, D) from conflation data + recursive
minimal supports w.r.t. the inside-closure cl_D^{C_H} + transversal complements + outer Max over
Coat(L_N). Verified 176/176 (D, N) pairs against enumerated ground truth (A3 RR 48/48, A3 RL
48/48, A4 RLR 50/50, A4 RRL 30/30). 109 recursion witnesses (inside-C_H firings needed), e.g.
linear A3, D = {w(S1), w(M[1,2])}, N = M[1,3], G = {M[1,1], M[2,3]}. Cover-addition size does NOT
characterize the SD phases (158/272, exceptions both ways).
See agents/codex/2026-07-03-0605-escape-calculus-verified.md.

## Addendum 4 (2026-07-03 06:40): CJI classification / relative standardness

Every CJI of T_D is Gen_D(B) for a D-brick B (Theorem J-A); Gen_D(M) is CJI iff [M]_D is not
jointly produced from below (Proposition J-P; single-generator steps are safe by Lemma J-S).
Conjecture J-C (every point closure is CJI, so CJI(T_D) = fusion classes): verified on all 278
stored lattices. Fusion occurs only in the non-hereditary case (k[x]/x^3; never for hereditary
A_n at any D). Two D-bricks can fuse (k[x]/x^3, D = {AR2}: M2 ~ M3 -> mod A).
See agents/codex/2026-07-03-0640-dbrick-cji-classification.md.

## Addendum 5 (2026-07-03 07:16): gap lemma; CJI refutations on the owner's loop algebra

Lemma G: minimal-length modules in any gap of T_D are D-bricks (relative DIRRT difftors2(a),
proof needs no semidistributivity). On Lambda = k(1->2, loop)/rad^2 (5 indecs, junction at the
het-top X with stems P1, P2): J-B and J-C' fail at D = {X-wall} (all five modules D-bricks, only
4 CJIs; the AR-firing imports the stems and the junction re-produces X); at D = all the DIRRT
picture is reproduced exactly (3 bricks <-> 3 CJIs, Gen(X) = mod Lambda join-reducible = owner's
counterexample). Unconditional: J-A, J-P, J-B'' (Fac-prime protection). Data:
data/loop_rad2_interpolation.json. See agents/codex/2026-07-03-0716-gap-lemma-and-cji-refutations.md.

## Addendum 6 (2026-07-03 07:40): SD assembly (Theorem S1)

Minimal JI-arrows over every cover of T_D are Gen_D(B) for D-bricks B in the gap, with
j v c = w; SD-join = per-cover uniqueness of that label, SD-meet = per-cover uniqueness of the
maximal copoint (escape calculus). Verified on all 53,605 covers of the 278 stored lattices.
SD-join failures (669 covers): mostly 2-element gaps {junction root, partner}; 656/669 involve an
original junction root with wall in D, the rest wall-created junctions.
See agents/codex/2026-07-03-0740-sd-assembly-s1.md.

## Addendum 7 (2026-07-03 09:10): split-projective down-degree (owner's conjecture SP)

For every C in T_D: #(lower covers) = #(split projectives of C), with a bijection
cover -> unique missed split projective. Verified on all 21,544 (C, D) pairs of the base
(zero violations). Split projectives can be D-produced from the rest (Lambda, D = {X-wall},
C = mod, x = P2), so covers sit deeper than single removals yet the count is D-independent.
See agents/codex/2026-07-03-0910-split-projective-down-degree.md.
