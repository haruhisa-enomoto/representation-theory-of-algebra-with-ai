# Fable Combined Computational Report

Date: 2026-06-13

This file merges the two Fable-facing computational reports:

- `results/d4_fable_rank_check.md`
- `results/loop_exit_rad3_fable.md`

Conventions throughout: right modules, left-to-right path composition, and quotient-closed additive subcategories computed as

```text
cl(X) = ind Fac(add X)
```

via exact trace-top reaches.

## Executive Summary

### 1. The `kD_4` Three-Subspace Claim

The exact QPA/Sage computation does **not** reproduce Fable's proposed `kD_4` log-concavity failure.

Fable predicted:

```text
closed sets = 248
rank polynomial = [1,4,9,16,23,34,46,47,35,19,9,4,1]
```

Exact computation gives:

```text
closed sets = 192
rank polynomial = [1,4,9,16,23,28,30,28,23,16,9,4,1]
```

This polynomial is symmetric, unimodal, log-concave, and Peck. The discrepancy appears to be missing mixed generators for `Y`, such as `P3 + X12 -> Y` and pairs of `X_ij` modules generating `Y`.

### 2. The Loop-Exit Radical-Cube Algebra `C`

For

```text
C = kQ/(eps^3, eps^2*mu),   Q: v --eps--> v,  v --mu--> u
```

exact QPA/Sage computation gives:

```text
indecomposables = 14
closed sets = 80
rank polynomial = [1,2,3,5,7,8,9,10,9,8,7,5,3,2,1]
```

This rank polynomial is symmetric and unimodal but **not log-concave**:

```text
rank 2:  3^2 = 9 < 2*5 = 10
rank 12: 3^2 = 9 < 5*2 = 10
```

Nevertheless, the lattice is Peck by exact Greene-Kleitman strong-Sperner verification. The CFY Example 4.19 junction is verified:

```text
N2 notin Fac(L)
N2 notin Fac(M)
N2 in Fac(L+M)
```

# Part I. D4 Rank Polynomial Check For Fable

This report independently checks the `kD_4` three-subspace example specified by Fable.

## D4 Convention

- Field for the main check: `GF(3)`.
- Right modules.
- Paths compose left-to-right.
- Vertex order in dimension vectors: `[center, outer1, outer2, outer3]`, corresponding to Fable's `(d_0; d_1,d_2,d_3)`.
- Target orientation: all three arrows point into the center, encoded as `[1, 1, 1]`.
- Closure: `cl(X)=ind Fac(add X)`, computed from trace-top reaches.

## D4 Main Result

The exact QPA computation **does not match** Fable's claimed polynomial.

- Fable predicted closed sets: `248`.
- QPA closed sets over `GF(3)`: `192`.
- Fable predicted rank polynomial: `[1, 4, 9, 16, 23, 34, 46, 47, 35, 19, 9, 4, 1]`.
- QPA rank polynomial: `[1, 4, 9, 16, 23, 28, 30, 28, 23, 16, 9, 4, 1]`.
- Matches Fable polynomial: `False`.
- Rank symmetric: `True`.
- Rank unimodal: `True`.
- Rank log-concave: `True`.
- Sperner: `True`.
- Normalized matching: `False`.
- Strong Sperner / Peck: `True` / `True` via `greene_kleitman`.

So this computation does **not** refute log-concavity. It gives a symmetric, unimodal, log-concave rank polynomial:

```text
[1, 4, 9, 16, 23, 28, 30, 28, 23, 16, 9, 4, 1]
```

## D4 Sanity Checks

```json
{
  "module_count_is_12": true,
  "expected_dimension_vectors_present": true,
  "P0_is_simple_projective_shape": true,
  "outer_projective_shapes": true
}
```

The 12 indecomposables are exactly the expected dimension-vector list:

```text
['S3=[0, 0, 0, 1]', 'S2=[0, 0, 1, 0]', 'S1=[0, 1, 0, 0]', 'S0=[1, 0, 0, 0]', 'P3=[1, 0, 0, 1]', 'P2=[1, 0, 1, 0]', 'X23=[1, 0, 1, 1]', 'P1=[1, 1, 0, 0]', 'X13=[1, 1, 0, 1]', 'X12=[1, 1, 1, 0]', 'Y=[1, 1, 1, 1]', 'R=[2, 1, 1, 1]']
```

## D4 Disagreement Source

The rank-4 count agrees with Fable: both give `23`. The disagreement starts at rank 5: Fable predicts `34`, while QPA gives `28`.

The key issue is that Fable's hand rule table omits additional ways to generate `Y`. In the exact reach computation, the following minimal generators force `Y`:

- `['R'] -> Y`
- `['P3', 'X12'] -> Y`
- `['P2', 'X13'] -> Y`
- `['X23', 'P1'] -> Y`
- `['X23', 'X13'] -> Y`
- `['X23', 'X12'] -> Y`
- `['X13', 'X12'] -> Y`
- `['P3', 'P2', 'P1'] -> Y`

For example, `P3` reaches the `S3` top direction of `Y`, while `X12` reaches the `S1+S2` top directions, so their reaches jointly span `top Y`; hence `Y in Fac(P3 + X12)`. Similarly, two different `X_ij` modules jointly cover all three top directions of `Y`.

This explains why the exact QPA lattice is smaller than the 248-count hand model.

## D4 Rank 4 Closed Sets

These are the exact rank-4 closed sets. This is the rank where Fable's hand count also gives `23`.

- `['S3', 'S2', 'S1', 'S0']`
- `['S3', 'S2', 'S1', 'P3']`
- `['S3', 'S2', 'S0', 'P3']`
- `['S3', 'S1', 'S0', 'P3']`
- `['S3', 'S2', 'S1', 'P2']`
- `['S3', 'S2', 'S0', 'P2']`
- `['S2', 'S1', 'S0', 'P2']`
- `['S3', 'S2', 'S1', 'X23']`
- `['S3', 'S2', 'S0', 'X23']`
- `['S3', 'S2', 'P3', 'X23']`
- `['S3', 'S2', 'P2', 'X23']`
- `['S3', 'S2', 'S1', 'P1']`
- `['S3', 'S1', 'S0', 'P1']`
- `['S2', 'S1', 'S0', 'P1']`
- `['S3', 'S2', 'S1', 'X13']`
- `['S3', 'S1', 'S0', 'X13']`
- `['S3', 'S1', 'P3', 'X13']`
- `['S3', 'S1', 'P1', 'X13']`
- `['S3', 'S2', 'S1', 'X12']`
- `['S2', 'S1', 'S0', 'X12']`
- `['S2', 'S1', 'P2', 'X12']`
- `['S2', 'S1', 'P1', 'X12']`
- `['S3', 'S2', 'S1', 'Y']`

## D4 Rank 5 Closed Sets

These are the exact rank-5 closed sets. There are `28`, not Fable's predicted `34`.

- `['S3', 'S2', 'S1', 'S0', 'P3']`
- `['S3', 'S2', 'S1', 'S0', 'P2']`
- `['S3', 'S2', 'S1', 'S0', 'X23']`
- `['S3', 'S2', 'S1', 'P3', 'X23']`
- `['S3', 'S2', 'S0', 'P3', 'X23']`
- `['S3', 'S2', 'S1', 'P2', 'X23']`
- `['S3', 'S2', 'S0', 'P2', 'X23']`
- `['S3', 'S2', 'P3', 'P2', 'X23']`
- `['S3', 'S2', 'S1', 'S0', 'P1']`
- `['S3', 'S2', 'S1', 'S0', 'X13']`
- `['S3', 'S2', 'S1', 'P3', 'X13']`
- `['S3', 'S1', 'S0', 'P3', 'X13']`
- `['S3', 'S2', 'S1', 'P1', 'X13']`
- `['S3', 'S1', 'S0', 'P1', 'X13']`
- `['S3', 'S1', 'P3', 'P1', 'X13']`
- `['S3', 'S2', 'S1', 'S0', 'X12']`
- `['S3', 'S2', 'S1', 'P2', 'X12']`
- `['S2', 'S1', 'S0', 'P2', 'X12']`
- `['S3', 'S2', 'S1', 'P1', 'X12']`
- `['S2', 'S1', 'S0', 'P1', 'X12']`
- `['S2', 'S1', 'P2', 'P1', 'X12']`
- `['S3', 'S2', 'S1', 'S0', 'Y']`
- `['S3', 'S2', 'S1', 'P3', 'Y']`
- `['S3', 'S2', 'S1', 'P2', 'Y']`
- `['S3', 'S2', 'S1', 'X23', 'Y']`
- `['S3', 'S2', 'S1', 'P1', 'Y']`
- `['S3', 'S2', 'S1', 'X13', 'Y']`
- `['S3', 'S2', 'S1', 'X12', 'Y']`

## D4 GF(2) Comparison

Running the same target orientation over `GF(2)` gives the same rank polynomial and closed-set count:

```json
{
  "field": "GF(2)",
  "closed_set_count": 192,
  "rank_polynomial": [
    1,
    4,
    9,
    16,
    23,
    28,
    30,
    28,
    23,
    16,
    9,
    4,
    1
  ],
  "rank_log_concave": true
}
```

The `GF(3)` computation is still the main one reported above because it avoids finite-field generic-line concerns.

## All D4 Orientations Over GF(3)

Orientation encoding: `1` means outer vertex points into the center; `0` means center points outward.

| orientation | arrows into center | closed | rank polynomial | rank properties | Peck status |
|---|---:|---:|---|---|---|
| `[0, 0, 0]` | 0 | 192 | `[1, 4, 9, 16, 23, 28, 30, 28, 23, 16, 9, 4, 1]` | symmetric, unimodal, log-concave | `peck` |
| `[0, 0, 1]` | 1 | 192 | `[1, 4, 9, 16, 23, 28, 30, 28, 23, 16, 9, 4, 1]` | symmetric, unimodal, log-concave | `peck` |
| `[0, 1, 0]` | 1 | 192 | `[1, 4, 9, 16, 23, 28, 30, 28, 23, 16, 9, 4, 1]` | symmetric, unimodal, log-concave | `peck` |
| `[0, 1, 1]` | 2 | 192 | `[1, 4, 9, 16, 23, 28, 30, 28, 23, 16, 9, 4, 1]` | symmetric, unimodal, log-concave | `peck` |
| `[1, 0, 0]` | 1 | 192 | `[1, 4, 9, 16, 23, 28, 30, 28, 23, 16, 9, 4, 1]` | symmetric, unimodal, log-concave | `peck` |
| `[1, 0, 1]` | 2 | 192 | `[1, 4, 9, 16, 23, 28, 30, 28, 23, 16, 9, 4, 1]` | symmetric, unimodal, log-concave | `peck` |
| `[1, 1, 0]` | 2 | 192 | `[1, 4, 9, 16, 23, 28, 30, 28, 23, 16, 9, 4, 1]` | symmetric, unimodal, log-concave | `peck` |
| `[1, 1, 1]` | 3 | 192 | `[1, 4, 9, 16, 23, 28, 30, 28, 23, 16, 9, 4, 1]` | symmetric, unimodal, log-concave | `peck` |

## D4 Message To Fable

> Your `kD_4` indecomposable list and the rank-4 count are consistent with QPA, but the rank polynomial `1,4,9,16,23,34,46,47,35,19,9,4,1` is not reproduced. Exact trace-top closure over `GF(3)` gives 192 closed sets and rank polynomial `1,4,9,16,23,28,30,28,23,16,9,4,1`, which is symmetric and log-concave. The discrepancy appears to be missing generation rules for `Y`: besides `R` and `P1,P2,P3`, the exact reach computation has `P_k + X_ij -> Y` and `X_ij + X_ik -> Y` whenever the top directions cover `S1,S2,S3`.

# Part II. Loop-Exit Radical-Cube Algebra C For Fable

This report checks the algebra

```text
C = kQ/(eps^3, eps^2*mu),   Q: v --eps--> v,  v --mu--> u
```

using right modules and left-to-right path composition. In the QPA encoding, `v=1`, `u=2`, `eps:1->1`, `mu:1->2`.

## C Main Result

- Field for the main run: `GF(2)`.
- Algebra dimension sanity check: `6`, with basis paths `e_v,e_u,eps,eps^2,mu,eps*mu`.
- Indecomposable modules found: `14`.
- Closed quotient-closed subcategories: `80`.
- Rank polynomial:

```text
[1, 2, 3, 5, 7, 8, 9, 10, 9, 8, 7, 5, 3, 2, 1]
```

- Rank symmetric: `True`.
- Rank unimodal: `True`.
- Rank log-concave: `False`.
- Sperner: `True`.
- Normalized matching: `False`.
- Strong Sperner / Peck: `True` / `True` via `greene_kleitman`.
- Defect `delta=sum_N(trace_mu(N)-1)`: `2`.

So `C` is a genuine Loewy-length-3 junction data point with exactly 14 indecomposables and 80 closed sets. Its rank polynomial is symmetric and unimodal but **not log-concave**, while the lattice is still Peck.

## C Log-Concavity Failures

- rank `2`: `3^2 = 9 < 2*5 = 10`
- rank `12`: `3^2 = 9 < 5*2 = 10`

## C Indecomposable List

Here `Jr` denotes the indecomposable `k[x]/(x^r)` module on the loop vertex, and a pair `(V,K)` means the no-`S_u`-summand pair with `x^2V subset K subset V`; its dimension vector is `[dim V, dim V/K]`. The duplicate labels `(J2,K1),(J2,K2)` and `(J3,K1),(J3,K2)` denote the two QPA-distinguished pair orbits with the same dimension vector.

| index | label | dim | top | trace-mu |
| ---: | --- | --- | --- | ---: |
| 1 | `S_u` | `[0, 1]` | `[0, 1]` | 1 |
| 2 | `(J1,J1)` | `[1, 0]` | `[1, 0]` | 1 |
| 3 | `(J1,0)` | `[1, 1]` | `[1, 0]` | 1 |
| 4 | `(J2,J2)` | `[2, 0]` | `[1, 0]` | 1 |
| 5 | `(J2,K1)` | `[2, 1]` | `[1, 0]` | 1 |
| 6 | `(J2,K2)` | `[2, 1]` | `[1, 0]` | 1 |
| 7 | `L=(J2,0)` | `[2, 2]` | `[1, 0]` | 1 |
| 8 | `(J3,J3)` | `[3, 0]` | `[1, 0]` | 1 |
| 9 | `(J3,K1)` | `[3, 1]` | `[1, 0]` | 1 |
| 10 | `(J3,K2)` | `[3, 1]` | `[1, 0]` | 1 |
| 11 | `P_v=(J3,<d>)` | `[3, 2]` | `[1, 0]` | 1 |
| 12 | `M=N1'=(J3+J1,<a,c+b,d>)` | `[4, 1]` | `[2, 0]` | 1 |
| 13 | `N0=(J3+J1,<d,c+b>)` | `[4, 2]` | `[2, 0]` | 1 |
| 14 | `N2=(J3+J2,<a,d,c+e>)` | `[5, 2]` | `[2, 0]` | 3 |

The three modules named in Fable's specification are uniquely identified by dimension vector:

- `L=(J2,0)` is QPA index `7`, dimension `[2,2]`.
- `M=N1'=(J3+J1,<a,c+b,d>)` is QPA index `12`, dimension `[4,1]`.
- `N2=(J3+J2,<a,d,c+e>)` is QPA index `14`, dimension `[5,2]`.

## C Junction Check

The exact trace-top closure verifies the CFY Example 4.19 junction:

```text
N2 in Fac(L)       = False
N2 in Fac(M)       = False
N2 in Fac(L + M)   = True
```

The actual closures are:

```text
cl(L)     = ['(J1,J1)', '(J1,0)', '(J2,J2)', '(J2,K1)', '(J2,K2)', 'L=(J2,0)']
cl(M)     = ['(J1,J1)', '(J2,J2)', '(J2,K1)', '(J3,J3)', "M=N1'=(J3+J1,<a,c+b,d>)"]
cl(L + M) = ['(J1,J1)', '(J1,0)', '(J2,J2)', '(J2,K1)', '(J2,K2)', 'L=(J2,0)', '(J3,J3)', "M=N1'=(J3+J1,<a,c+b,d>)", 'N2=(J3+J2,<a,d,c+e>)']
```

For `N2`, the local trace-top semilattice is:

```json
{
  "semilattice_masks": [
    1,
    3,
    5,
    9,
    15
  ],
  "coatom_masks": [
    3,
    5,
    9
  ],
  "mu": 3
}
```

Thus `trace_mu(N2)=3`, with three trace-top coatoms; in particular `N2` is not Fac-prime.

## C GF(3) Comparison

The same computation over `GF(3)` gives:

```json
{
  "gap_status": "ok",
  "module_count": 14,
  "closed_set_count": 80,
  "rank_polynomial": [
    1,
    2,
    3,
    5,
    7,
    8,
    9,
    10,
    9,
    8,
    7,
    5,
    3,
    2,
    1
  ],
  "rank_symmetric": true,
  "rank_unimodal": true,
  "rank_log_concave": false,
  "sperner": true,
  "normalized_matching": false,
  "strong_sperner": true,
  "peck": true,
  "peck_method": "greene_kleitman",
  "same_module_count_as_gf2": true,
  "same_closed_set_count_as_gf2": true,
  "same_rank_polynomial_as_gf2": true
}
```

In particular, `GF(2)` and `GF(3)` agree on the indecomposable count, closed-set count, and rank polynomial.

## C Message To Fable

> For the loop-with-exit algebra `C = k(eps:v->v, mu:v->u)/(eps^3, eps^2 mu)`, exact QPA trace-top closure gives 14 indecomposables, 80 quotient-closed additive subcategories, and rank polynomial `1,2,3,5,7,8,9,10,9,8,7,5,3,2,1`. The specified modules are present: `L=(J2,0)` has dimension `[2,2]`, `M=N1'` has dimension `[4,1]`, and `N2` has dimension `[5,2]`. The closure computation verifies `N2 in Fac(L+M)` but `N2 notin Fac(L)` and `N2 notin Fac(M)`. The polynomial is symmetric and unimodal but not log-concave: `3^2 < 2*5` at rank 2, symmetrically again at rank 12. Nevertheless the closed-set lattice is Peck by exact Greene-Kleitman strong-Sperner verification.
