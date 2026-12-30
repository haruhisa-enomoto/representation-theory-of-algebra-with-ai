# Mesh feedback is a path-rotation incidence system

Date: 2026-08-26T11:33:47+09:00
Agent: codex
Status: proved/agent, using the independently sourced square-free AR theorem

## Result

Let `Γ` be a finite square-free translation quiver over `k`, with one chosen
nonzero polarization coefficient at every mesh pair, and let

```text
C = kΓ/(mesh relations)
```

be its graded mesh category.  Fix `m≥2`.  Correcting an irreducible arrow by
a homogeneous path class of length `m` changes the mesh relations in length
`m+1`.  The resulting linear map has a presentation by a finite gain graph
whose vertices are literal paths

```text
w : τx → x,       length(w)=m+1,
```

and whose edges are path rotations.  Every component of this graph is a path
or a cycle.  After the mesh relations among paths are imposed, the cokernel of
the actual correction map is a quotient of the direct sum of the
one-dimensional residues of the balanced rotation cycles.  In particular:

1. one-ended rotation chains, tree components, and unbalanced cycles give no
   correction obstruction;
2. every possible obstruction has a representative supported on one balanced
   periodic path-rotation cycle; and
3. a one-vertex rotation cycle has derivative equal to the sum of its two
   incidence coefficients.  When the two coefficients have been normalized
   equally, this is multiplication by `2`.

This is an exact reduction, not a claim that every balanced rotation cycle
survives the mesh quotient.  Mesh relations can kill cycle residues, but they
cannot create any further type of obstruction.

## 1. The square-free input

For a representation-finite algebra over an algebraically closed field,

```text
dimₖ Irr(X,Y) ≤ 1
```

for all indecomposable modules `X,Y`.  Thus every AR mesh can be indexed by
ordinary arrows rather than matrix blocks, and every polarization entry used
below is a scalar in `k×`.

This is the square-free theorem used by Bongartz--Gabriel in the proof of
their covering theorem.  Their definition and the exact application to
`ind A` are in *Covering Spaces in Representation-Theory*, §3.3 and the proof
of §3.6 (source pages 15 and 18 in the local page-delimited derivative).
Bautista--Brenner's exclusion of the valued `(2,2)` sectional configuration is
one of the finite-type inputs behind this result; see *On the Number of Terms
in the Middle of an Almost Split Sequence*, Corollary after Proposition 3 and
the proof of Proposition 4 (source pages 4--6).

No multiplicative-basis, standardness, contour, or form theorem enters this
input.

## 2. The derivative before quotienting paths

Use the convention that a mesh at a nonprojective vertex `x` has terms

```text
τx ──σa──▶ y ──a──▶ x
```

with `a:y→x`, its translated mate `σa:τx→y`, and coefficient
`λ(x,a)∈k×`.  Hence

```text
rₓ = Σₐ λ(x,a) · aσa.
```

Let `Ũₘ` be the free vector space on pairs `(b,p)`, where `b:u→v` is an
arrow and `p:u→v` is a literal path of length `m`.  Let `Ṽₘ₊₁` be the free
vector space on pairs `(x,w)`, where `x` is nonprojective and
`w:τx→x` is a literal path of length `m+1`.

Replace the arrow `b` by `b+t p` and retain the coefficient of `t` in every
mesh relation.  The corresponding column of the free derivative `D̃ₘ` has at
most two entries:

- if `b=σa` at the mesh `x`, it contributes
  `λ(x,a)·(x,ap)`;
- since the same `b` is an arrow entering its target `y`, it contributes
  `λ(y,b)·(y,pσb)` at the mesh `y`, when `y` is nonprojective.

If `y` is projective, the second entry is absent.  There are no other
occurrences: square-freeness makes the mate unique, and injectivity of `τ` on
nonprojective vertices makes an outgoing occurrence unique.

Conversely, a literal defect path `(x,w)` has a unique last arrow `a`; writing
`w=ap` attaches it to the unique correction pair `(σa,p)`.  It also has at
most one incidence on its other side, determined by its first arrow.  Thus
the bipartite incidence presentation of `D̃ₘ` has degree at most two at every
defect vertex.  Its connected components are paths and cycles.

After scaling a column, its two entries have the form

```text
v_head − gₑ v_tail,       gₑ∈k×.
```

The ordinary gain-graph calculation therefore says that a path component is
surjective, an unbalanced cycle is surjective, and a balanced cycle has a
one-dimensional cokernel.  A one-ended column is the unit pivot at the end of
a path component.

## 3. Passing to the mesh category cannot create residues

Let `R_U` be the space of degree-`m` mesh consequences among the literal
paths parallel to arrows, and let `R_V` be the degree-`m+1` mesh consequences
among the literal defect paths.  The actual correction and defect spaces are

```text
Uₘ = Ũₘ/R_U,             Vₘ₊₁ = Ṽₘ₊₁/R_V.
```

The derivative is well defined because replacing a mesh-zero path in an arrow
correction produces only mesh-zero composites.  If `Dₘ:Uₘ→Vₘ₊₁` is the
induced map, the elementary third-isomorphism calculation gives

```text
coker Dₘ  ≅  Ṽₘ₊₁ /(R_V + im D̃ₘ).                 (15.1)
```

Indeed the image of `Dₘ` is precisely the image in `Ṽₘ₊₁/R_V` of
`im D̃ₘ`; relations in `R_U` already map into `R_V`.  Before adding `R_V`,
the quotient by `im D̃ₘ` is the direct sum of the balanced-cycle lines.
Equation (15.1) says that the mesh relations merely take a quotient of this
sum.  This proves all assertions in the Result.

## 4. Why the edges are rotations

For a path `w=ap:τx→x`, the edge belonging to the correction `(σa,p)` joins

```text
(x,ap)   to   (y,pσ(σa)).
```

Thus it removes the last arrow of `w` and inserts its translated mate at the
beginning.  If `n=m+1`, then after `n` such moves, provided no projective
boundary has been met, every arrow has moved once and

```text
rotⁿ(x,w) = (τx, τw).                                (15.2)
```

This follows by writing
`w=a₀a₁⋯aₙ₋₁` with its consecutive vertices exposed and applying the mesh
mate bijection once at each end.  Formula (15.2) makes the remaining carrier
problem exact: it is the classification of balanced periodic mesh paths whose
cycle line is not a mesh consequence.

For a one-vertex rotation cycle both occurrences of the same correction land
in the same defect row.  Its column coefficient is their sum.  Equal
polarization normalization gives `1+1=2`, explaining the order-two block
without assigning a sign to an ordinary contour circuit.

## 5. Filtered use

For `A` representation-finite, take the finite AR skeleton and its categorical
radical `J`.  Iyama's mesh reconstruction identifies its associated graded
category with the mesh category of the AR species; the square-free theorem
reduces that species to the scalar situation above.  At radical order `m`,
the exact derivative of a simultaneous arrow correction is `Dₘ`.  The base
mesh errors lie in `J³`, and quadratic or mixed correction terms lie one
radical order deeper for `m≥2`.

These derivative and filtration statements also have an independent existing
Lean audit in
`AuslanderMeshCorrection.lean`,
`AuslanderMeshOutgoingCorrection.lean`,
`AuslanderMeshCorrectionHigher.lean`, and
`AuslanderMeshCorrectionIteration.lean`; no new Lean code was used here.
The present proof adds the missing human identification of their scalar
columns with literal path rotations.

Consequently a filtered mesh normalization can fail only along the periodic
rotation carriers of (15.2).  The next structural task is not a general
bridge/diamond census: it is to show that every surviving balanced periodic
mesh path either is killed by a mesh consequence or restricts on the
projective corner to the completed repeated-square fold of Claims 11--12.

## Canonical implications

- Replace the tentative matrix-valued mesh-feedback concern by the exact
  scalar path-rotation theorem.
- A future carrier classifier needs enumerate only surviving balanced
  periodic mesh paths, with projective-boundary paths eliminated
  automatically by one-ended pivots.
- The coefficient `2` is already intrinsic at a fixed rotation orbit; the
  remaining work is survival, completion, and projective-corner
  identification, not another local derivative calculation.
