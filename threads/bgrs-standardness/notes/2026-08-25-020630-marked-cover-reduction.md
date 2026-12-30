Date: 2026-08-25T02:06:30+09:00
Agent: codex
Type: theory

# Marked-cover reduction for stable-contour transport

## First-layer coefficients form a monomial bimodule

Assume that the centered critical-wall normalization has been performed, so
products of preferred stable representatives vanish whenever the
corresponding ray product is zero.  Work at the first remaining radical
layer.  Let `P=vec(A)`, and let `N` be the associated-graded layer containing
the defect.  For every endpoint pair, use the lower rays in that layer as a
basis of `N(x,y)`.

The left and right `kP`-actions on this basis are monomial:

```text
sigma * omega = one basis ray or 0,
omega * tau   = one basis ray or 0.                         (1)
```

Moreover every nonzero action is injective on basis elements.  Indeed, if
`sigma omega_1=sigma omega_2!=0`, ray cancellation gives
`omega_1=omega_2`, and similarly on the right.  Thus `N` is a monomial
`P`-bimodule whose structure maps are partial injections.

The first defect is a normalized Hochschild--Mitchell cocycle

```text
c in Z^2(kP,N),                                             (2)
```

and it vanishes on ray-zero products.  An elementary lowering correction is
a one-cochain `h`, and the equation which removes the layer is `c=dh`.
The rows belonging to ray-zero products must nevertheless remain in this
equation: there `c=0`, so they impose the homogeneous condition `dh=0`.
Discarding those rows would allow a contour correction to reintroduce a
critical zero product.

Evidence status: **proved/agent**.  This is the filtered conjugacy equation
with the critical-wall result used to remove its zero-product part.

## The marked simplicial complex

The dual of the cochain complex has a useful literal description.  A marked
`n`-simplex consists of a nonzero composable tuple

```text
(rho_1,...,rho_n; omega),                                   (3)
```

where `omega` is a basis ray in `N` parallel to the product
`rho_1...rho_n`.  Internal faces compose adjacent upper rays.  An outer face
divides `omega` by `rho_1` or `rho_n`; it exists precisely when the
corresponding action in (1) is nonzero, and its mark is unique by
cancellation.

For `n=2`, the three possible faces are exactly the previously recorded
gate faces

```text
left, right, output.
```

The output face always exists for a nonzero upper product.  A missing outer
face is a zero structure map in (1).  Two face occurrences which determine
the same marked `1`-simplex form a fold.  Thus the earlier triangular gate is
the normalized marked bar complex of the monomial bimodule `N`, not merely an
analogy.

Evidence status: **proved/agent**.

## Unbranched saturated components are covers

Call a connected marked component **saturated unbranched** if, after killing
an ideal `I` of rays which act by zero,

1. every remaining outer face exists;
2. no two distinct face germs have the same marked face; and
3. the component is closed under the face and degeneracy maps over
   `P/I`.

Then its projection, obtained by forgetting `omega`, is a simplicial covering

```text
X_N -> S(P/I),                                               (4)
```

where `S(P/I)` is the normalized simplicial frame.  The proof is just unique
horn lifting.  Existence is saturation, uniqueness is cancellation plus the
no-fold condition, and the associativity `3`-gates give compatibility of the
lifted binary compositions.  Equivalently, reconstruct sheet objects from
the marked edge germs; unique `2`-horn fillers define their composition and
the lifted `3`-simplices prove associativity.  This gives a covering base
category whose normalized nerve is `X_N`.

This observation identifies the exact issue in the earlier surface approach:
one does not need to turn a surface face poset into a cleaving subcategory of
`P`.  Away from missing faces and folds, the marked gate complex is already a
cover of a ray-category quotient.

Evidence status: **proved/agent** for the stated saturated criterion.

## Roiter vanishing passes to every cover

Let `Q` be a ray category with no infinite chain and with at most three arrows
starting and stopping at each object.  BGRS, Section 8.2, pp. 263--265,
identifies `H^2(Q,Z)` with contour functions modulo exact contour functions.
Roiter's theorem, BGRS 8.3, p. 265, gives

```text
H^2(Q,Z)=0                                                  (5)
```

for every abelian group `Z`.  The same applies to every base-category cover
of every quotient of `Q`: quotients and covers do not create an infinite
chain, and their local arrow valencies do not increase.

There is also a topological verification which removes any concern about an
infinite connected cover.  Fischbacher's theorem says that the fundamental
group of `Q` is free and that its universal cover is interval-finite.  The
universal cover is simply connected and satisfies (5); the universal
coefficient theorem, applied also with the injective cogenerator `Q/Z`, gives
`H_1=H_2=0` for its normalized chain complex.  If `Y` is an intermediate
cover with deck subgroup `H`, then `H` is free.  The low-degree
Cartan--Leray sequence gives

```text
H_2(Y,Z)=H_2(H,Z)=0,              H_1(Y,Z)=H_ab,
```

and `H_ab` is free abelian.  Universal coefficients therefore give
`H^2(Y,Z)=0` for every abelian coefficient group.

Consequently a saturated unbranched marked component contributes no
*independent stable-contour* degree-two obstruction.  Its scalar contour
function is exact on the cover, and the resulting sheetwise arrow correction
pushes down to the corresponding monomial coefficient component.  That
correction is not automatically in the kernel of the ray-zero rows.  The full
standardness problem is therefore relative: after the stable part is made
exact, one must choose its primitive so that it preserves the already centered
critical walls.

Evidence status: **proved/literature + proved/agent**.  The cited vanishing
and covering facts are literature inputs; their application to (4) and the
low-degree argument are proved here.

## What remains: the relative critical-wall boundary

Unit-pivot a marked stable `2`-cell with only its output face.  A cell with
output and one outer face is a signed transport link; spanning-tree
contractions reduce collections of such cells to their even/odd graph
holonomy.  The exact signed-holonomy lemma solves the odd case by a square
root and isolates the even compatibility.  A full three-face stable component
which is saturated and unbranched is exact by the covering argument above,
but its chosen primitive has a boundary on the zero-product rows.

Let `C^2_st` denote the nonzero-product rows and `C^2_0` the ray-zero rows.
At the relevant layer the differential has the two restrictions

```text
C^1 --d_st--> C^2_st,              C^1 --d_0--> C^2_0.     (6)
```

The cover argument proves exactness for the stable cocycle under `d_st`.
Two stable primitives differ by `ker d_st`; the remaining task is to arrange
simultaneously

```text
d_st h=c_st,                       d_0 h=0.                 (7)
```

Thus the actual obstruction is the class of `d_0 h` modulo
`d_0(ker d_st)`.  The critical-wall and signed-holonomy calculations describe
this relative connecting class.  This formulation prevents the invalid
sequential argument "kill zeros, then normalize contours" from silently
reintroducing zero products.

It remains to prove the following ray-geometric assertion.

> **Relative saturation-or-fold lemma.** After stable marked-cover
> contractions, the relative map `d_0: ker d_st -> C^2_0` is a signed-graph
> incidence map.  A failure of this description gives a minimal self-folded
> return, which is an order-`q` bicycle unless it contains a closed ray chain
> or a fixed cleaving affine fork.

This is narrower than the earlier labeled-surface theorem.  Stable surfaces
in the honest-cover locus are already killed by Roiter vanishing; no
face-poset cleaving realization is required.  What survives is their relative
boundary on the finite family of critical walls.

## Canonical implications

- Replace the proposed face-poset cleaving theorem by the more intrinsic
  marked-cover criterion.
- Every saturated unbranched stable component is exact by Roiter vanishing on
  covers, before imposing the critical zero-row constraints.
- The global unresolved geometry is the relative map from stable primitives
  to the finite critical-wall rows; the target statement is that this map is
  signed-graphic except at bicycle folds.
- The fold lemma must retain the absorption exponent: the existing
  chord-or-thin statement has not yet been shown to apply directly to the
  transit orientation of a critical singular pair.
