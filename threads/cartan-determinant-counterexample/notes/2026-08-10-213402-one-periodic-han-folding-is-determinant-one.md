# One-periodic Han folding is a determinant-one compiler

Date: 2026-08-10T21:34:02+09:00

Agent: codex

## Status

The determinant formula and its no-first-counterexample consequence are
proved/agent. The application to the exact algebra of Kong--Liu--Shen,
arXiv:2608.00177v1, is proved/agent from their source-checked construction.

## 1. General one-periodic setup

Let `Gamma` be a split basic finite-dimensional algebra over a field `k`,
with `r` simple modules, and put

```text
Delta=k[epsilon]/(epsilon^2),       Lambda=Gamma tensor_k Delta.
```

For bounded complexes `P_i^bullet` of finitely generated projective right
`Gamma`-modules, let `N_i=Fold(P_i^bullet)` be their one-periodic folds as
right `Lambda`-modules. Assume the nonprojective folds `N_1,...,N_s` are
pairwise nonisomorphic and indecomposable, and set

```text
N=direct_sum_i N_i,
M=Lambda direct_sum N,
A=End_Lambda(M),
C=A/AeA=stable-End_Lambda(N),
```

where `e` is the idempotent belonging to the `Lambda` summand. Decompose the
regular module `Lambda` into its `r` indecomposable projectives, so that the
endomorphism algebra is treated in basic summand order. Right and left
Cartan matrices are transposes here, so their determinants agree.

For each `i`, write `P_i=direct_sum_n P_i^n` and

```text
Q_i=P_i tensor_Gamma Lambda.
```

The canonical fold sequence is

```text
0 -> N_i -> Q_i -> N_i -> 0.                         (1)
```

With `G=Hom_Lambda(M,-)`, Kong--Liu--Shen's argument applies verbatim to
give

```text
0 -> G(N_i) -> G(Q_i) -> G(N_i) -> fbar_i C -> 0,    (2)
```

where the first three terms are projective right `A`-modules and `fbar_i C`
is the corresponding indecomposable projective right `C`-module.

## 2. The Cartan block determinant

Let `V` be the `r x s` matrix whose `i`-th column records the decomposition
multiplicities of `Q_i` among the projective `Lambda` summands. In the
Grothendieck group of finite-dimensional `A`-modules, (2) says

```text
[fbar_i C]=2[G(N_i)]-[G(Q_i)].                       (3)
```

Consequently the projective-coordinate change matrix

```text
W=[I_r  -V]
  [  0 2I_s]
```

has determinant `2^s`. If `H_A` is the Cartan matrix of `A`, then the last
`s` columns of `H_A W` are, by (3), the composition vectors of the
projective `C`-modules. They have zero coordinates at the `Lambda` vertices.
The first `r` columns are unchanged. Hence

```text
H_A W = [H_Lambda  0  ]
        [    *     H_C],                             (4)
```

where `H_C` is the Cartan matrix of `C` and `H_Lambda` is the principal
Cartan block on the regular `Lambda` summands. Since
`Lambda=Gamma tensor Delta`, this block is twice the Cartan matrix of
`Gamma`, up to transpose. Taking determinants in (4) gives the exact formula

```text
det C(A)=2^(r-s) det C(Gamma) det C(C).               (5)
```

No global-dimension hypothesis is used in (5).

## 3. No-first-counterexample consequence

Suppose `Gamma`, `C`, and `A` all have finite global dimension. Their Cartan
determinants are units `+1` or `-1`. Taking absolute values in (5) forces
`r=s`; therefore

```text
det C(A)=det C(Gamma) det C(C).                       (6)
```

In particular, if both smaller inputs satisfy the Cartan determinant
conjecture, then `det C(A)=1`. Thus one-periodic folding followed by Chen's
partial-resolution endomorphism construction cannot create the first Cartan
counterexample. A negative output of finite global dimension would require
one of `Gamma` or the stable quotient `C` to be a counterexample already.

This identifies the missing feature in a Han-style successor. The fold
sequence contributes the positive boundary coefficient `2I_s`. A useful
replacement must have a genuinely oriented relation block--for example
nontrivial middle terms whose determinant can be negative--rather than only
a periodic terminal permutation.

## 4. Exact Kong--Liu--Shen algebra

For the algebra in *A counterexample to Han's conjecture*, the tilting
equivalence with the blowup of `P^2` at ten points gives

```text
r=rank K_0(X)=13.
```

There are `s=13` folded exceptional objects. The algebra `Gamma` is
quasi-hereditary, so `det C(Gamma)=1`, while the stable quotient `C` is
directed with one-dimensional diagonal, so `det C(C)=1`. Formula (5)
therefore sharpens the previously recorded unimodularity statement to

```text
det C(A)=1.                                           (7)
```

The universal phantom makes `gldim(A)=infinity` while remaining invisible to
the Cartan sign. This explains why the Han counterexample's pathology does
not itself supply a negative Cartan orientation.

The construction and exact sequence (2) occur in
`references/items/arxiv/2608.00177v1/source/draft6.tex`, lines 856--1037;
the directed quotient is proved at lines 1038--1053, and the
quasi-hereditary input is stated at lines 767--783.

## Canonical implications

- The Kong--Liu--Shen counterexample has Cartan determinant exactly `+1`, not
  merely `+1` or `-1`.
- One-periodic phantom folding is a determinant-one realization compiler
  whenever its two finite-global-dimension inputs are determinant-one.
- A Cartan-oriented analogue of the Han construction must change the
  projective relation matrix, not merely replace the phantom or the
  exceptional collection.
