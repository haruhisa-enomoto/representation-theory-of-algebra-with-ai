# One-periodic folding does not lower the Cartan problem

Date: 2026-08-10T03:38:03+09:00

Agent: codex

## Status

The determinant formula and its consequence for the standard Han--Chen
partial-resolution compiler are proved/agent.  The `A_4` interval example is
an exact illustrative calculation over an arbitrary field.  It produces a
negative Cartan determinant but also exposes the smaller radical-square-zero
orbit algebra of infinite global dimension.  No counterexample is obtained.

## 1. Setup

Let `Gamma` be a split basic finite-dimensional algebra with `n` simples and
finite global dimension.  Put

```text
Delta = k[epsilon]/(epsilon^2),
Lambda = Gamma tensor_k Delta.
```

For perfect complexes `X_1,...,X_m` over `Gamma`, let `N_i=Fold(X_i)` be
their one-periodic folds, regarded as `Lambda`-modules.  Set

```text
N=direct_sum_i N_i,
M=Lambda direct_sum N,
A=End_Lambda(M).
```

Assume the displayed summands are basic and have residue field `k`; this is
the situation in the Han construction and in the example below.  Define the
total orbit-Hom matrix

```text
T_ji = sum_(r in Z) dim_k Hom_D^b(Gamma)(X_j,X_i[r]).       (1)
```

Only finitely many summands in (1) are nonzero.

## 2. Determinant formula

The fold exact sequence gives, for each `i`,

```text
0 -> N_i -> Q_i -> N_i -> 0,                              (2)
```

where `Q_i` is a finite direct sum of indecomposable projective
`Lambda`-modules.  Apply `Hom_Lambda(M,-)` to (2).  In the Cartan matrix
`H=C(A)`, replace the column indexed by `N_i` by

```text
2 column(N_i) - column(Q_i).                              (3)
```

For a row indexed by a projective `Lambda`-summand, (3) is zero.  For a row
indexed by `N_j`, it is

```text
dim_k stableHom_Lambda(N_j,N_i)=T_ji,                     (4)
```

where the last equality is the standard one-periodic folding equivalence.
Doing this for all `m` fold columns multiplies the determinant by `2^m` and
turns the matrix into block lower-triangular form

```text
[ C(Lambda)   0 ]
[     *       T ].                                       (5)
```

Since

```text
C(Lambda)=2 C(Gamma),
```

(5) gives the exact formula

```text
det C(A)=2^(n-m) det C(Gamma) det T.                      (6)
```

In particular, in the equal-rank situation `m=n` used by a full folded
collection, and whenever `det C(Gamma)=1`,

```text
det C(A)=det T.                                           (7)
```

The matrix `T` is itself the Cartan matrix of

```text
C=A/AeA isomorphic_to stableEnd_Lambda(N),                (8)
```

where `e` is the idempotent for the `Lambda` summand.

## 3. Why the Han certification is determinant-neutral

Chen's partial-resolution theorem is applied in the Han construction after
showing that the algebra `C` in (8) has finite global dimension.  If the
`X_i` form an exceptional collection, `T` is unitriangular after ordering,
so (7) gives determinant one.

Conversely, if `det T=-1` and one tries to verify the same finite-global-
dimension hypothesis on `C`, then `C` itself is already a finite-dimensional
algebra with

```text
gldim(C)<infinity,       det C(C)=-1.
```

That is the original counterexample, before the partial-resolution algebra
`A` is formed.  Thus the standard Han--Chen theorem cannot turn a merely
triangulated negative-orientation input into an easier Cartan
counterexample: in its certifiable regime it relocates the entire Cartan
problem to the stable orbit endomorphism algebra.

This differs sharply from Han's Hochschild application.  There the directed
exceptional algebra `C` has finite global dimension and determinant one,
while the phantom survives in the quotient singularity category.  The
Hochschild pathology and the finite-global-dimension condition live in
different pieces.  For the Cartan sign, formula (7) puts both questions in
the same matrix `T`.

## 4. The first negative folded example and its obstruction

Let `Gamma=kA_4` for the linearly oriented quiver

```text
0 -> 1 -> 2 -> 3.
```

Write `I_ab` for the interval module supported on `a,...,b`, and take

```text
X=(I_02, I_11, I_13, I_22).                              (9)
```

These four objects generate `D^b(Gamma)`: `I_11=S_1` and `I_22=S_2`, then
the standard interval short exact sequences recover `S_0` from `I_02` and
`S_3` from `I_13`.  Direct Hom and `Ext^1` calculation in the hereditary
category gives

```text
Hom = [1 0 0 0]       Ext^1 = [0 0 1 0]
      [0 1 0 0]               [0 0 0 1]
      [1 1 1 0]               [0 0 0 0]
      [1 0 0 1],              [0 0 0 0],

T=Hom+Ext^1
 =[1 0 1 0]
  [0 1 0 1]
  [1 1 1 0]
  [1 0 0 1],

det T=-1.                                                   (10)
```

The orbit algebra with Cartan matrix `T` has five radical arrows

```text
I_02 -> I_13,
I_11 -> I_22,
I_13 -> I_02,
I_13 -> I_11,
I_22 -> I_02.
```

Every product of two radical arrows is zero: its target total-Hom space is
zero, or it is a positive-degree self-extension of an exceptional interval
module.  Hence this orbit algebra is the radical-square-zero algebra on a
quiver containing both the two-cycle

```text
I_02 <-> I_13
```

and the oriented four-cycle through all four vertices.  It has infinite
global dimension.  This is exactly why the Chen finite-global-dimension gate
fails despite the fact that (9) thickly generates `D^b(Gamma)`.

For reference, the corresponding eight-summand algebra

```text
End_Lambda(Lambda direct_sum Fold(X))
```

has dimension `75` and Cartan determinant `-1`; the determinant follows
already from (7)--(10).  A QPA discovery probe found Fibonacci growth in the
minimal resolutions of its fold-side simples, rather than termination.  That
bounded computation is not needed for the obstruction: the smaller orbit
algebra above already proves that the standard Chen hypothesis is absent.

## 5. Campaign consequence

One-periodic folding remains potentially useful only if accompanied by a new
finite-global-dimension theorem that does **not** require the negative orbit
endomorphism algebra `C` to have finite global dimension.  The published
Han--Chen route is otherwise equivalent-strength for the Cartan sign.

A better pathology compiler must separate orientation from the ordinary
finite-global-dimension gate, rather than placing both in `stableEnd(N)`.

## Canonical implications

- Equal-rank one-periodic folding preserves the determinant of the total
  orbit-Hom algebra.
- The standard Chen certification cannot produce the first Cartan
  counterexample from a negative total-Hom matrix; it assumes that this
  smaller negative-Cartan algebra already has finite global dimension.
- The `A_4` interval generator is the first exact negative folded input, but
  its orbit endomorphism algebra is radical-square-zero on oriented cycles
  and therefore has infinite global dimension.
