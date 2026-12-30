# Exact Cartan borders after retaining factorization objects

Date: 2026-10-25T02:31:43+09:00
Agent: /root
Status: verified-computationally for the displayed scalar matrices and
symbolic identities. The modules, Hom dimensions, basicness and resolution
arguments are proved/agent, not independently audited or owner-checked.

The constructions use right modules over Q and source-row Hom matrices.
The fixed coefficient data are d=318351, s=297 and t=446. The tower
length m=d−4=318347 is chosen by the exact retained-S2 determinant
equation, without a parameter search. All rows below use this m.

| Operation on R+Z+E | Simples | Algebra dimension | Determinant |
|---|---:|---:|---:|
| Retain S2 | 6 | 32265147889086145 | −1 |
| Retain A | 6 | 32265249332907189 | −202503072888 |
| Exchange Z for A | 5 | 32265249332270475 | −188780957 |

The [terminal-simple border](../../threads/cartan-determinant-counterexample/notes/2026-10-25-023143-retaining-the-terminal-simple-gives-an-exact-two-defect-determinant-formula.md)
has determinant m+3−d. In order (P0,P1,P2,Z,E,S2), its exact
source-row Hom matrix at the chosen length is

```text
318352 318351 318350      0       101347995607      0
318353 318352 318351      1       101348313961      0
318355 318354 318352      1       101348632314      1
     1      1      1      1             318355      0
101348632602 101348314252 101347677552 318351 32264438446430612 318351
318351 318351 318351      1       101348313956      1
```

This algebra has no Gabriel loops, but its global dimension is infinite:
the [full current approximations](../../threads/cartan-determinant-counterexample/notes/2026-10-25-023143-the-loopless-negative-unit-tower-retains-an-actual-cut-target-return.md)
give an actual return through H(rad P1) and H(T_w), with
H=Hom_B(R+Z+E+S2,-). It is not a CDC counterexample.

The [uniform activation proof](../../threads/cartan-determinant-counterexample/notes/2026-10-25-023910-every-activation-of-the-first-cut-target-retains-the-negative-unit-return.md)
also permits every actual j:T_w->W_m in q_j=(p,j), rebuilding the
evaluation ideal and evaluator. It proves that the entire basic matrix
above is unchanged and that all these algebras still have infinite
global dimension. This extension is symbolic proved/agent evidence;
the scalar program does not enumerate or compute those module maps.

The [attached-row border](../../threads/cartan-determinant-counterexample/notes/2026-10-25-023143-retaining-the-attached-row-has-an-even-cartan-determinant.md)
has determinant 2(m+1)(s+1−d) for every positive m. Its Z exchange
has determinant −(2s−1)(m+2). Both are nonunits for this coefficient
source at every positive m; their exclusions do not rely on transferring
the former evaluator loop to a different generator.

The [augmentation-row border](../../threads/cartan-determinant-counterexample/notes/2026-10-25-023143-the-augmentation-row-border-has-an-exact-unit-obstruction.md)
retains the unknown a_w=dim Hom_R(X_f,T_w). Its determinant is exactly

```text
(m+4−2d)a_w+2dt+2d+mt−3m−2t−6.
```

The proved bounds t+1≤a_w≤sd place this determinant between
472111420 and 566661220 at m=2d−5. At m=d−4 it is congruent to
−2670 modulo d=318351, so is again neither 1 nor −1. No value of
a_w is guessed or computationally certified.

For an arbitrary permitted first quotient W with N=T_w,D=A_C,
the retained-S2 determinant is beta(W)+1+(d−1)gamma(W), with the
two Hom defects defined in the terminal-simple proof. The program
checks its scalar Schur expansion only. This identity gives no
finite-global-dimension conclusion for an arbitrary W.

Regenerate from the repository root:

```text
uv run python experiments/cartan-determinant-counterexample/retained_factorization_cartan.py
```

The [program](../../experiments/cartan-determinant-counterexample/retained_factorization_cartan.py)
embeds the scalar formulas and writes
`data/cartan-determinant-counterexample/2026-10-25-retained-factorization-cartan.json`.
It checks all displayed Schur matrices, determinants, full ranks,
nonnegative entries, dimensions, and the symbolic nonunit bounds.
It performs no algebra/module operations or projective-resolution
computations. Its exact scope is these supplied formulas, not a census.

Backend: Python 3.12.11, SymPy 1.14.0, exact integer arithmetic.
Program SHA256: `c3e5d7f6d8166d33aec732ef7ed473829f8fa04189907ebaedb34958b3bddf50`.
Output SHA256: `699e79f10f976d8198ef009d01dd62de61d9ca8ce99252068ba508d1b41c7e87`.
