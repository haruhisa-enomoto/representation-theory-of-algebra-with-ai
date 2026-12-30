# Lollipop Supersolvability Family

This file records exact QPA/Sage computations for

```text
A_r = kQ/(a x, x^r),  Q: 1 --a--> 2,  x: 2 -> 2.
```

Conventions: right modules, and `a x` means first `a`, then `x`. The quotient-closed lattice is computed as `cl(X)=ind Fac(add X)` from trace-top masks over `GF(2)`.

## Main Pattern

The computations support the following theorem candidate.

For `r >= 2`, the lattice has `2r+1` indecomposable generators, `(r+1)(r+2)` closed sets, and rank polynomial

```text
(1 + q + ... + q^r)(1 + q + ... + q^(r+1)).
```

For `r=2` the dependency graph is acyclic. For every computed `r >= 3`, the dependency graph has a directed cycle, so this family gives nonsupersolvable but rank-palindromic, log-concave, strongly Sperner/Peck examples. Normalized matching fails for every computed `r >= 3`, so the Peck claim uses the exact Greene-Kleitman check, not the sufficient normality criterion.

## Scope

- `r` range: `2` to `12`
- Exact Peck mode: `auto`
- GAP timeout per case: `240` seconds
- QPA-successful cases: `11`
- Formula matches among successful cases: `11/11`
- Closed-set parametrization matches among successful cases: `11/11`
- Nonsupersolvable successful cases: `10`
- Peck successful cases: `11/11`

## Table

| r | indecs | closed | rank formula | supersolvable | normal | Peck | method |
|---:|---:|---:|---|---|---|---|---|
| 2 | 5 | 12 | yes | yes | yes | yes | `normalized_matching` |
| 3 | 7 | 20 | yes | no | no | yes | `greene_kleitman` |
| 4 | 9 | 30 | yes | no | no | yes | `greene_kleitman` |
| 5 | 11 | 42 | yes | no | no | yes | `greene_kleitman` |
| 6 | 13 | 56 | yes | no | no | yes | `greene_kleitman` |
| 7 | 15 | 72 | yes | no | no | yes | `greene_kleitman` |
| 8 | 17 | 90 | yes | no | no | yes | `greene_kleitman` |
| 9 | 19 | 110 | yes | no | no | yes | `greene_kleitman` |
| 10 | 21 | 132 | yes | no | no | yes | `greene_kleitman` |
| 11 | 23 | 156 | yes | no | no | yes | `greene_kleitman` |
| 12 | 25 | 182 | yes | no | no | yes | `greene_kleitman` |

## Closed-Set And Mutual Dependency Pattern

The closed sets match the following parametrization in every computed case. Let `U_m` denote the indecomposable with dimension vector `[0,m]`, and let `W_m` denote the indecomposable with dimension vector `[1,m]`. Then every closed set is exactly one of:

```text
{U_1,...,U_i}                                         for 0 <= i <= r,
{U_1,...,U_i, W_0}                                    for 0 <= i <= r,
{U_1,...,U_i, W_0, W_s, W_{s+1},...,W_t}              for 1 <= s <= t <= r and i in {t-1,t}.
```

This gives `(r+1) + (r+1) + 2*binomial(r+1,2) = (r+1)(r+2)` closed sets and is the main proof target behind the observed rank formula.

For the computed nonsupersolvable cases, the mutual-dependency vertices are exactly the indecomposables with dimension vectors

```text
[1, m] for 2 <= m <= r.
```

These modules all have top vector `[1, 1]`, and they form a complete mutual-dependency graph. A directed dependency cycle is visible already among dimension vectors `[0, 2]`, `[1, 2]`, and one of the other `[1, m]` modules.
