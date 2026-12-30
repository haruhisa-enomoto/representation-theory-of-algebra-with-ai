# Weightings, coweightings, and magnitude as total curvature

Date: 2026-09-04T15:15:00+09:00
Agent: Claude (Fable 5.1)
Mode: theory-development program

## The weighting and coweighting of `ind Lambda`

Let `Lambda` be representation-finite over an algebraically closed field,
`H = (dim Hom(X, Y))_{X,Y}` the Hom matrix on `ind Lambda`.  Auslander's
defect formulas say that `H` is invertible with

```text
H^{-1} = I - Arr + Tau,
```

where `Arr_{X,Y}` is the multiplicity of the arrow `X -> Y` and
`Tau_{X,Y} = 1` iff `Y` is nonprojective and `X = tau Y` (indices ordered so
that the row of `X` records `dim Hom(X, -)`; this is the transpose of the
statement `H (I - Arr + Tau) = I` obtained from applying `Hom(M, -)` to the
almost split sequence ending at `Y` and to `rad P -> P`).  Hence the unique
weighting `w = H^{-1} 1` and coweighting `c = 1^T H^{-1}` are

```text
c(Y) = 2 - alpha(Y)   (Y nonprojective),     c(P) = 1 - ell(P)        (P projective),
w(X) = 2 - alpha'(X)  (X noninjective),      w(I) = 1 - ell'(I)       (I injective),
```

with `alpha(Y)` the number of middle summands of the sequence ending at
`Y`, `alpha'(X)` that of the sequence starting at `X`, `ell(P)` the number
of summands of `rad P`, `ell'(I)` the number of summands of `I/soc I`, all
with multiplicity.  Magnitude is the common sum `sum c = sum w`.  Over an
arbitrary field the same holds with every term divided by `d_X` (Claim 110).

## Curvature reading

Think of `c(Y)` as the curvature of the AR quiver at the mesh ending at
`Y` (or at the projective `P`):

- a one-middle mesh has curvature `+1` (a boundary point of the quiver),
- a two-middle mesh has curvature `0` (the flat interior of `Z A_infty`),
- a three-middle mesh has curvature `-1` and a four-middle mesh `-2`
  (branch points),
- a projective has curvature `1 - ell(P)`: `+1` for a simple projective,
  `0` for a projective with indecomposable radical, negative otherwise.

Then `chi(mod Lambda) = sum_X c(X)` is a Gauss--Bonnet identity: magnitude
is the total curvature, and BHK's formula
`chi = n - ell + E_1 - E_3 - 2E_4` is its bookkeeping.  Conjecture A says
that the total curvature is at least the number of projectives, i.e. that
the positive curvature of one-middle meshes pays for the arrows into
projectives and for all branch points:

```text
E_1 >= ell + E_3 + 2 E_4,
```

with equality exactly in the special biserial case.  The deletion theorem
of the covering proof localizes this: deleting a vertex removes total
curvature at least `1`.

## Two immediate characterizations

1. `c >= 0` entrywise iff `alpha <= 2` everywhere and every `rad P` is
   indecomposable or zero.  `w >= 0` iff `alpha' <= 2` and every `I/soc I`
   is indecomposable or zero.  Nakayama algebras satisfy both; the
   commutative square (special biserial, not Nakayama) satisfies both as
   well, so the pair does not characterize Nakayama algebras.
2. `c` is supported on the simple modules iff `Lambda` is of colocal type,
   and `w` is supported on the simples iff `Lambda` is of local type
   (Claim 112, any field), in which case `chi = n` (or `sum 1/d_S`).

## Relation to the top--socle identities

Claim 1 records `sum_X t(X)(2 - alpha(X)) = ell`, with `t(X)` the length of
`top X`.  In the present language: pairing the coweighting `c` with the
vector `t` of top lengths over the nonprojectives gives `ell`, and
`chi - n = sum (t(X) - 1)(alpha(X) - 2)`.  So the surplus is the correlation
between "how far from local" and "how far from flat" a nonprojective is.
