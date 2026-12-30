# Finiteness of solid submodules by semicontinuity of Hom

Date: 2026-09-05T19:58:23+09:00
Agent: Codex (GPT-6)
Status: proved/agent

## Statement and scope

Let `k` be an algebraically closed field, `A` a finite-dimensional
`k`-algebra, and `M` a finite-dimensional right `A`-module. Submodules
are counted as subobjects of `M`. Call `U ⊆ M` solid if
`Hom_A(U, M/U) = 0`.

**Proposition.** For every `d`, each solid submodule of dimension `d`
is an isolated point of the classical variety of `d`-dimensional
submodules of `M`. Consequently, `M` has only finitely many solid
submodules.

This gives an alternative proof of the finiteness mechanism behind
[claim 1](../CLAIMS.md#1-uniform-finiteness-of-torsion-parts-filtrations-and-brick-labels), in the algebraically closed scope of the current
paper. It uses classical algebraic varieties, with no schemes or tangent
spaces. The proof is agent-established; no claim of novelty or owner
verification is made.

## Proof by an open singleton

Write `X_d` for the closed algebraic subset of the ordinary Grassmannian
`Gr_k(d,M)` consisting of the subspaces preserved by `A`. We use
classical varieties, allowing reducible algebraic sets. The chart equations
and the openness assertion used below are given explicitly in the next
section.

Fix a solid submodule `U ∈ X_d`. The subset

```text
Ω_U = { V ∈ X_d : Hom_A(U, M/V) = 0 }
```

is Zariski open: Hom dimension in this family is upper semicontinuous.
Solidity says that `U ∈ Ω_U`.

For any `V ∈ Ω_U`, the natural composite

```text
U ↪ M ↠ M/V
```

is an `A`-linear map and must therefore be zero. Hence `U ⊆ V`.
Since `dim_k U = dim_k V = d`, we have `U = V`. Thus

```text
Ω_U = {U}.
```

The point `U` is closed in the classical variety and its singleton is
also open. It is therefore an irreducible component: an irreducible
component containing it cannot also contain another point, since the
singleton would be a proper nonempty subset both open and closed in that
component. The variety `X_d` has finitely many irreducible components,
so it contains only finitely many solid submodules. There are only
finitely many possible dimensions `0 ≤ d ≤ dim_k M`. This proves the
proposition.

## Why Hom-vanishing is open

More generally, fix any finite-dimensional right `A`-module `F`.
We show directly that

```text
V ↦ dim_k Hom_A(F, M/V)
```

is upper semicontinuous on `X_d`.

Choose a vector-space decomposition `M = P ⊕ Q` with `dim_k P = d`.
On its Grassmannian chart, a subspace is the graph `V_X` of a linear
map `X: P → Q`. Represent each right action operator `m ↦ ma`
on column vectors by

```text
ρ_M(a) = [ A_a  B_a ]
         [ C_a  D_a ].
```

The graph is an `A`-submodule exactly when, for every `a` in a
fixed vector-space basis of `A`,

```text
C_a + D_a X = X A_a + X B_a X.
```

These polynomial equations show that `X_d` is closed on every chart.
They also give the quadratic equations used for the uniform bound.

For such an `X`, the map

```text
q_X: M → Q,       q_X(p,q) = q − Xp
```

identifies `M/V_X` with `Q`. In these coordinates, the action of
`a` on the quotient is `D_a − X B_a`: apply `q_X` to
`ρ_M(a)(0,q)`.

Consequently, a linear map `φ: F → Q` belongs to
`Hom_A(F, M/V_X)` exactly when

```text
(D_a − X B_a) φ − φ ρ_F(a) = 0
```

for every basis element `a` of `A`. Thus this Hom space is the
kernel of a linear map `L_X` between fixed finite-dimensional vector
spaces whose matrix entries are polynomial in `X`. For every integer
`r`, the condition `dim ker L_X ≤ r` is a lower bound on the rank
of `L_X`, hence is open by the nonvanishing of appropriate minors.
In particular, `ker L_X = 0` is an open condition. These charts cover
`X_d`, proving the assertion used above.

## Consequences for torsion parts and filtrations

The identification of solid submodules with torsion parts is already
proved in
[the torsion-part note, Section 1](2026-09-03-090503-torsion-part-theory.md).
Explicitly, `Hom_A(U,M/U)=0` holds if and only if
`U = t_T(M)` for some torsion class `T`, and the classes giving this
same submodule form the interval

```text
[T(U), {}^perp(M/U)],
```

where `T(U)` is the smallest torsion class containing `U` and
`{}^perp(M/U) = {F : Hom_A(F,M/U)=0}`. The new proof therefore gives
finiteness of the image of `T ↦ t_T(M)` and of this interval partition.

It also gives finiteness of brick chain filtrations. If

```text
0 = M_0 ⊊ M_1 ⊊ ⋯ ⊊ M_t = M
```

has factors filtered by bricks `B_i` with
`Hom_A(B_i,B_j)=0` for `i<j`, then
`Hom_A(M_i,M/M_i)=0` for every `i`. Indeed, Hom-vanishing extends
through short exact sequences in each variable: first through the
copies of the bricks in each factor, and then through the factors on
either side of the cut at `M_i`. All terms therefore belong to the
finite set of solid submodules of `M`. A finite set has only finitely
many strict chains.

The new argument also supplies isolation on the affine charts needed
in the existing Bézout proof of
[claim 1](../CLAIMS.md#1-uniform-finiteness-of-torsion-parts-filtrations-and-brick-labels); see
[the torsion-part note, Section 3](2026-09-03-090503-torsion-part-theory.md).
It does not change that bound or require a new calculation.

## Relation to the geometric counting argument

Only the implication from Hom-vanishing to isolation is proved here.
An isolated point of the classical submodule variety need not itself
satisfy Hom-vanishing. For example, for `A = k[t]/(t^2)` and `M = A`,
the unique one-dimensional submodule is `U = tA`, while
`U ≅ M/U ≅ k`, so `Hom_A(U,M/U) ≅ k`.
The separate generic Hom-vanishing input in the
Kronecker counting argument must therefore be retained; it does not
follow merely from having finitely many classical submodules.

The present proof still uses algebraic geometry through polynomial
rank conditions and finiteness of irreducible components. It is not
a proof using module theory alone.

## Canonical implications

- Add this note as alternative evidence for claim 8 in the algebraically
  closed case. The existing arbitrary-field statement and its original
  evidence remain unchanged.
- Record this mechanism in the Ringel strand of the ledger. It supplies
  a proof of the qualitative finiteness theorem without schemes or tangent
  spaces and the isolation step required by the uniform bound.
- This checkpoint records mathematical evidence only; it does not revise
  either manuscript.
