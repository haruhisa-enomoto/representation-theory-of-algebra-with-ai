# Brick-chain filtration finiteness over fields

Date: 2026-08-12T20:21:40+09:00
Agent: Codex (GPT-5)

## Target and current-source check

Ringel asks whether a finite-length module can have infinitely many brick-chain
filtrations in *Brick chain filtrations*, arXiv:2411.18427v4, TeX lines
613--618.  His later note *The brick chain complexity of an artin algebra*,
arXiv:2606.27879v1, TeX lines 137--139, asks the weaker type-level question:
for a fixed module, is the set of bricks occurring in the types of all its
brick-chain filtrations always finite?

The checked arXiv versions are current as of 2026-08-12: the former was last
revised on 2026-06-26 and the latter has only its 2026-06-26 initial version.
Targeted searches for the exact questions and for a quiver-Grassmannian
solution found no later resolution.

The argument below answers both questions affirmatively for every
finite-dimensional algebra over an arbitrary field.  It does not by itself
cover the full stated setting of arbitrary Artin algebras.

## Solid submodules are finite in number

Let `A` be a finite-dimensional algebra over a field `k`, and let `M` be a
finite-dimensional `A`-module.  Call a submodule `U` **solid in `M`** when

```text
Hom_A(U,M/U)=0.
```

For each integer `d`, the `d`-dimensional `A`-submodules of `M` form a closed
projective subscheme `Gr_A(d,M)` of the ordinary Grassmannian.  At the point
represented by `U`, its Zariski tangent space is canonically

```text
T_U Gr_A(d,M) = Hom_A(U,M/U).
```

Indeed, a first-order deformation of `U` is the graph, modulo `epsilon^2`, of
a `k`-linear map `U -> M/U`; invariance under `A` is exactly the condition
that this map be `A`-linear.

Thus a solid submodule is a point with zero tangent space.  Its local maximal
ideal `m` satisfies `m/m^2=0`, so Nakayama's lemma gives `m=0`; the point is an
isolated reduced point.  A finite-type projective scheme has only finitely many
isolated points, since its underlying noetherian space has only finitely many
irreducible components.  There are only finitely many possible values of `d`.
Consequently:

> A fixed finite-dimensional `A`-module has only finitely many submodules `U`
> satisfying `Hom_A(U,M/U)=0`.

No algebraic-closedness assumption is used.

## Solid filtrations are finite in number

Call a proper filtration

```text
0=M_0 < M_1 < ... < M_r=M
```

solid when, for `F_i=M_i/M_{i-1}`, one has
`Hom_A(F_i,F_j)=0` whenever `i<j`.  We prove by induction on `dim_k M` that
`M` has only finitely many solid filtrations.

Consider a solid filtration of length at least two and put `N=M_{r-1}`.  The
successive factors `F_1,...,F_{r-1}` filter `N`, while solidity gives
`Hom_A(F_i,F_r)=0` for all `i<r`.  Repeated application of left exactness of
`Hom_A(-,F_r)` yields

```text
Hom_A(N,M/N)=Hom_A(N,F_r)=0.
```

Hence `N` is one of the finitely many solid submodules of `M`.  For each such
proper `N`, the truncated filtration is a solid filtration of `N`, and there
are only finitely many of those by induction.  The one-step filtration adds
only one further possibility.  This proves the claim.

Ringel's Proposition 10.1 (arXiv:2411.18427v4, TeX lines 1486--1501) says that
a filtration is a brick-chain filtration exactly when it is solid and every
factor is homogeneous.  Therefore brick-chain filtrations form a subset of a
finite set of solid filtrations.  Moreover, the brick type of a nonzero
homogeneous module is unique by Ringel's Lemma 9.7 (TeX lines 1446--1462).
It follows that only finitely many bricks can occur among all the types.

## Exact conclusion and residual scope

For every field `k`, every finite-dimensional `k`-algebra `A`, and every
finite-dimensional `A`-module `M`:

1. `M` has only finitely many brick-chain filtrations;
2. only finitely many isomorphism classes of bricks occur in their types.

This settles the 2024 filtration question and the 2026 brick-set question for
finite-dimensional algebras over fields.  Ringel states both papers for Artin
algebras.  The argument above uses the projective scheme of `k`-linear
subspaces and therefore leaves open the genuinely non-field Artin-base case.
Artin algebras whose underlying set is finite are trivially covered, but no
claim is made here for every module-finite algebra over an arbitrary infinite
commutative Artinian base.

## Canonical implications

- Add the finite-dimensional-over-a-field theorem to the paper-resolution
  claim catalog.
- Retain Ringel's full Artin-algebra question as open at the residual
  non-field-base scope; do not list the paper-stated question as fully
  resolved in the exclusion registry.
