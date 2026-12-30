# Loop-Exit Radical-Cube Algebra C For Fable

This report checks the algebra

```text
C = kQ/(eps^3, eps^2*mu),   Q: v --eps--> v,  v --mu--> u
```

using right modules and left-to-right path composition. In the QPA encoding, `v=1`, `u=2`, `eps:1->1`, `mu:1->2`.

## Main Result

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

## Log-Concavity Failures

- rank `2`: `3^2 = 9 < 2*5 = 10`
- rank `12`: `3^2 = 9 < 5*2 = 10`

## Indecomposable List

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

## Junction Check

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

## GF(3) Comparison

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

## Message To Fable

I would send the following correction/update:

> For the loop-with-exit algebra `C = k(eps:v->v, mu:v->u)/(eps^3, eps^2 mu)`, exact QPA trace-top closure gives 14 indecomposables, 80 quotient-closed additive subcategories, and rank polynomial `1,2,3,5,7,8,9,10,9,8,7,5,3,2,1`. The specified modules are present: `L=(J2,0)` has dimension `[2,2]`, `M=N1'` has dimension `[4,1]`, and `N2` has dimension `[5,2]`. The closure computation verifies `N2 in Fac(L+M)` but `N2 notin Fac(L)` and `N2 notin Fac(M)`. The polynomial is symmetric and unimodal but not log-concave: `3^2 < 2*5` at rank 2, symmetrically again at rank 12. Nevertheless the closed-set lattice is Peck by exact Greene-Kleitman strong-Sperner verification.
