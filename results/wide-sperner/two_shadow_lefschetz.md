Date: 2026-09-26T10:32:30+09:00
Agent: codex
Status: verified-computationally for the twelve F_2 presentations below

# A fixed raising operator on twelve wide lattices

Let `S(W)` be the simple-object semibrick and `G(W)` the summand set of
the unique gen-minimal tau-rigid perpendicular generator. On the rational
vector space with basis the wide subcategories, define

    L[V,U] = [G(V) proper-subset G(U)] + [S(U) proper-subset S(V)]

when `rk V=rk U+1`, and zero otherwise. Brackets denote a zero-or-one
indicator; an edge satisfying both conditions has coefficient two.
The [operator note](../../threads/wide-sperner/notes/2026-09-26-103230-two-shadow-raising-operator.md)
proves its support and product formula.

Every map `L^(n-2i):V_i -> V_(n-i)` is invertible for the presentations
below. The even middle map is the identity. The 28 maps strictly below the
middle have checked modular inverse certificates; sixteen of these maps
have `i>0`.

| Presentation key | Rank sizes | Sizes of certified maps, starting at i=0 |
|---|---|---|
| outfork | 1, 8, 14, 8, 1 | 1, 8 |
| linear_a4 | 1, 10, 20, 10, 1 | 1, 10 |
| linear_a4_l3 | 1, 9, 17, 9, 1 | 1, 9 |
| star_d4 | 1, 12, 24, 12, 1 | 1, 12 |
| cycle4_l3 | 1, 12, 24, 12, 1 | 1, 12 |
| linear_a5 | 1, 15, 50, 50, 15, 1 | 1, 15, 50 |
| fork5_rad2 | 1, 10, 27, 27, 10, 1 | 1, 10, 27 |
| d5 | 1, 20, 70, 70, 20, 1 | 1, 20, 70 |
| preproj_a3_k | 1, 12, 22, 12, 1 | 1, 12 |
| preproj_a4 | 1, 26, 66, 26, 1 | 1, 26 |
| commutative_square | 1, 11, 22, 11, 1 | 1, 11 |
| e6 | 1, 36, 204, 351, 204, 36, 1 | 1, 36, 204 |

## Inputs and exact scope

The input is `data/wide-sperner/two_shadow_probe.json`, with SHA-256
`f823a53085c247f0e1630d7fde5dcaca97e22f0215ffe5cfc329adecb0c3e080`.
Its [manifest](two_shadow_probe.md) specifies the twelve quivers, relations,
QPA provenance, field and right-module conventions, complete AR knitting,
and verification of the `S`, `G` and wide encodings. That package supplies
the categorical input; the present program performs no new module
operations. The operator coefficient field is `Q`, while the algebras
and modules underlying the posets are over `F_2`.

The new calculation proves a property of this specified operator, stronger
than the existence of some matching. It does not prove the universal
operator assertion. The analytic product theorem extends successful base
instances to finite direct products over `F_2`. It makes no assertion
about extension of the module field to `C`.

## Generation and verification

Program: [two_shadow_lefschetz.py](../../experiments/wide-sperner/two_shadow_lefschetz.py).
From the repository root, after reproducing the parent input if needed:

```text
uv run python experiments/wide-sperner/two_shadow_lefschetz.py
uv run python experiments/wide-sperner/two_shadow_lefschetz.py --verify
```

Generation builds adjacent matrices by deleting one element from the
stored `G` and `S` faces. It computes their products and inverses over
the prime field of order `1000003`. The verifier instead compares pairs
of adjacent-rank encodings directly, checks containment of every retained
edge, and counts weighted paths. It then checks both products of each
endpoint matrix and its supplied inverse against the identity. The
verifier does not recompute a determinant or perform elimination.

Thus a certificate establishes invertibility modulo a prime and hence a
nonzero integer determinant, which proves invertibility over `Q`.
Integer arithmetic uses NumPy `int64`, with an explicit bound on every
matrix multiplication preventing overflow. No floating-point rank test,
random choice, sampling parameter or search cutoff is used.

Backend: Python 3.12.11 and NumPy 2.5.1. The prime is checked by trial
division. The output records the parent input hash and the zero-based wide
ordering inherited from it. Generation and standalone verification passed.

Output: `data/wide-sperner/two_shadow_lefschetz.json`, local and untracked,
370111 bytes. SHA-256:
`d3479a1ce549ecf5c91561c66eaf9502fe1da6130ffa763e508d7892fc8dedea`.
The timestamp changes on regeneration; the matrices and their inverses
are deterministic for the recorded input ordering.
