# Outer cycle types are localized by the heart window

Date: 2026-08-11T00:51:01+09:00
Agent: codex

## Result

Use the setting and notation of claims 28--29, and write

```text
a = lowest vector-bundle shift in the heart,
b = highest vector-bundle shift in the heart,
d = maximum shift in the copreaisle generator C,
e = minimum shift in the preaisle generator G.
```

Then:

```text
C_{=d} torsion-only  ==>  d >= b,
G_{=e} torsion-only  ==>  e <= a.
```

There is also an asymmetric refinement of claim 29.

- If `C_{=d}` has any torsion summand, its torsion vertices already contain
  an oriented Ext-cycle, whose thick closure contains a sphere-like torsion
  sheaf. If the slice is mixed, `thick(C_{=d})` is big.
- If `G_{=e}` has any vector-bundle summand, its vector-bundle vertices
  already contain an oriented Ext-cycle.

Consequently a torsion-only outer slice can occur only at or beyond the
corresponding extreme of the heart's vector-bundle window. In particular,
if `e>=a+1`, the bottom finite controller has a vector-bundle Ext-cycle.

## The torsion-only top slice

Suppose `C_{=d}` is torsion-only. Claim 28 gives `d>=a+1`. Claim 27 reduces
the last nontrivial aisle condition to

```text
H_{d-1}(U) = {E in coh X | Hom(E,C_{=d})=0}.
```

It contains `H_a(U)`, hence contains a vector bundle. Since every twist
fixes `C_{=d}`, this narrow class and its wide closure are twist-invariant.
Elagin's criterion makes the wide closure big.

Assume for contradiction that `d<=b-1`. The wide closure is proper. Indeed,
if it were all of `coh X`, the narrow-sequence relation

```text
wide(H_{d-1}(U)) subset H_d(U)
```

and monotonicity would give `H_{b-1}(U)=coh X`. For a vector bundle `F` with
`F[b]` in the heart, this puts `F[b-1]` in `U`, while `F[b-1]` is also in
`V[-1]`; its identity contradicts t-structure orthogonality. Thus the wide
closure is a proper nonzero big core. It is admissible, contradicting claim
26. Therefore `d>=b`.

## The torsion-only bottom slice

Suppose `G_{=e}` is torsion-only. Claim 28 gives `e<=b-1`, and the dual
finite-perpendicular formula becomes

```text
H_{e+1}(V) = {E in coh X | Hom(G_{=e},E)=0}.
```

This class contains `H_b(V)`, hence a vector bundle, and is twist-invariant.
Its wide closure is big. If `e>=a+1`, the dual narrow-sequence relation would
show that this wide closure is proper: equality with `coh X` would propagate
to `H_{a+1}(V)=coh X`; for a vector bundle `E` with `E[a]` in the heart, the
identity of `E[a]` would then have source in `U` and target in `V[-1]`.
Claim 26 again excludes a proper big core. Hence `e<=a`.

## Cycle-type refinement

Write an arrow `X -> Y` when `Ext^1(X,Y)` is nonzero. Serre duality gives

```text
Ext^1(vector bundle, torsion)=0.
```

In the top graph of claim 29 every vertex has an incoming arrow. An incoming
arrow to a torsion vertex must therefore come from another torsion vertex.
Following predecessors produces a torsion cycle. In the bottom graph every
vertex has an outgoing arrow. An outgoing arrow from a vector bundle must
end at another vector bundle, so following successors produces a
vector-bundle cycle. The sphere-like and bigness assertions follow from
Elagin's tube and big-subcategory criteria.

## Scope

The argument does not exclude a torsion-only top slice in degree `d>=b` or a
torsion-only bottom slice in degree `e<=a`. Nor does a torsion cycle by itself
make a mixed finite controller compatible with its admissible thick
subcategory. These are the two remaining outer-slice configurations.

## Canonical implications

- Outer torsion cycles are forced outside the interior of the heart's
  vector-bundle window.
- A mixed top slice is already a finite big subcategory, while a bottom slice
  containing a vector bundle already has a finite vector-bundle Ext-cycle.
- The remaining localization problem is to control controller summands at
  or beyond the heart's two extreme shifts.
