# The folded corner parameter is a loop

Date: 2026-08-25T22:18:46+09:00
Agent: codex
Status: proved/agent after the common-cut repair
Restored: 2026-08-26T00:00:42+09:00

## Retraction and restoration notice

An earlier version was correctly retracted: its two-sentence alternating-ray
argument did not prove the common-cut lemma.  Claim 41 now supplies that
lemma by an independent proof: a common cut reduces to an unramified bridge,
and claim 40 excludes an interior point on its full generator.  Section 1
below has been replaced by that proved input.  The invalid alternating-chain
argument is not reinstated.  The exact census and conditional branches were
then rerun and re-audited, restoring Proposition 133.

## Proposition 133

Let `P=ray(A)` for a basic finite-dimensional representation-finite algebra
over an algebraically closed field.  In the order-two folded contour of
claims 31--34, write the two sides as

```text
u                         and                         R²,
```

where `R:x→x` represents the corner parameter `ρ`, `u` is the simple
noiseless cycle supplied by claim 34, and

```text
u=ρ²,                     ρ³≠0,                     ρ⁴=0.       (133.1)
```

Then `ρ` is represented by a quiver loop at `x`.  It is the unique loop at
`x`.  Consequently the full quiver on the folded support is the
penny-farthing quiver: an oriented simple cycle with one loop at its base.

No penny-farthing theorem, disjointness theorem, multiplicative-basis
theorem, standardness theorem, or result of BGRS is used as an input.  The
only classification input is the two-object corollary in Section 4 below,
checked directly against the independent Bongartz--Gabriel list.

All path products in this note are written from left to right.

## 1. Corners and the four-arm reduction

We first record two elementary reductions.

**Corner inheritance.**  If `e` is an idempotent of a representation-finite
algebra, then `eAe` is representation-finite.  Indeed, for an indecomposable
`eAe`-module `V`, induce to `Ae⊗_{eAe}V` and decompose this module into
indecomposable `A`-modules.  Applying `e` gives back `V`; hence `V` is one of
the nonzero indecomposable summands of `eM` for an indecomposable `A`-module
`M`.  There are only finitely many possibilities.

**Common-cut theorem.**  Claim 41 proves that a nondeep essential contour in
a representation-finite ray category has no common internal object.  Its
proof is Proposition 136 in
`2026-08-26-000042-unramified-bridges-have-no-interior.md`: endpoint-chain
control retains the cut while reducing to a primitive bridge, and the exact
affine-`D̃₇` theorem of claim 40 says that the remaining unramified bridge
generator has no interior point.

Assume now, for contradiction, that `ρ` is not a quiver loop.  A quiver path
representing it leaves `x`; choose an internal vertex `z`.  Let `β:x→z` and
`μ:z→x` be the full Hom generators.  Endpoint-chain comparability and the
definition of ray composition say that their maximal nonzero product is the
full corner-radical ray `ρ`, so in the relative corner

```text
ρ=βμ,                    β:x→z,                    μ:z→x.       (133.2)
```

Choose a nonbase vertex `y` of the simple cycle and cut

```text
u=λα,                    λ:x→y,                    α:y→x.       (133.3)
```

Claim 34 says that `λ` and `α` are the full generators of their Hom-spaces;
`β` and `μ` were chosen as the full generators in the preceding paragraph.
Moreover `ρ` cannot factor through `y`, because every such
factorization has corner valuation at least that of the full return
`λα=ρ²`.

Consider the full three-object corner `N` on `{x,y,z}`.  The four displayed
morphisms are arrows of its relative quiver.  For `β,μ`, a factorization
through `y` would factor `ρ` through `y`; endpoint factorizations would
increase its corner valuation.  For `λ,α`, a factorization through `z`
would replace one proper segment of `u` by a path through `z`.  The resulting
representative of `ρ²` and `R²` would have the internal common cut `z`, so
the common-cut lemma would interlace the original contour, a contradiction.
Thus the relative quiver contains

```text
             y
          λ ↗ ↘ α
            x
          β ↘ ↗ μ
             z,                                             (133.4)
```

with no loop at `x`.

## 2. The exact three-point census

Pass to the radical-square-zero quotient of `N`.  Its separated graph must
be a disjoint union of Dynkin graphs: otherwise a representation-infinite
hereditary separated-quiver category supplies infinitely many modules, and
the usual top--socle realization inflates them to the radical-square-zero
corner and then to `N`.

There are only four optional arrows once `(133.4)` is fixed and parallel
arrows are excluded:

```text
a loop at y,       a loop at z,       y→z,       z→y.
```

Exact LDL tests on the separated Cartan matrices leave precisely five
labelled possibilities:

```text
no optional arrow;
one loop at one leaf;
one arrow between the leaves, in either direction.             (133.5)
```

Up to leaf symmetry and duality these are the three familiar shapes: the
bare four-arm, the crossed four-arm, and the four-arm with one leaf loop.
The complete sixteen-case enumeration is asserted by
`three_point_base_loop_shapes.py`; no diagram is selected by hand.

## 3. A leaf loop creates a forbidden second fold

First suppose the optional loop is at the cycle vertex `y`.  Delete `z`.
In the two-object corner on `{x,y}`, the morphism `ρ` becomes a quiver loop
at `x`, because it cannot factor through `y`.  The fold `(u,ρ²)` remains,
and claim 34, applied inside this representation-finite corner, excludes a
loop at its nonbase vertex `y`.  This is a contradiction.

Now suppose the optional loop is `ε:z→z`.  Put

```text
d=μβ ∈ rad² N(z,z).
```

It is nonzero because `βdμ=ρ²`.  Since a vertex corner is a truncated
polynomial chain and `ε` is its first radical ray, `d=ε^q` for some `q≥2`.
The paths `μβ` and `ε^q` form an essential contour in the relative quiver:
the length-two path `μβ` has two irreducible letters, so no proper contextual
replacement can enter or leave it.  It is nondeep because the radical
whisker `β(μβ)μ=ρ²` is nonzero.

Claim 31 forces `q=2`.  Claim 32 applied to this second fold says that its
seam `βμ` is zero.  But `βμ=ρ≠0`.  Thus the leaf-loop shape is impossible.

The same argument gives a fact needed below.  In the crossed shape the ray
`d=μβ` is the radical generator of `N(z,z)`: if its corner valuation were
`q≥2`, the contour `μβ` versus a repeated parameter path would again be a
nondeep essential fold with the nonzero seam `βμ`.

## 4. The crossed shape is nilpotent absorption

Up to duality, let the extra arrow be

```text
γ:z→y.                                                   (133.6)
```

We use one small independent two-object consequence.  Let `C` be the full
corner on `{x,y}` and put `D=rad C(y,y)`.  Under `(133.1)`--`(133.3)`, the
ideal generated by `D` has zero `(x,x)` component:

```text
(CDC)(x,x)=0.                                             (133.7)
```

This is an exact corollary of Bongartz--Gabriel's classification of maximal
representation-finite algebras with two simple modules.  Their theorem says
that every such algebra is a quotient, up to opposite, of the displayed
list.  Filtering the list by the relative quiver in this paragraph and by
`λα=ρ²`, `ρ³≠0`, `ρ⁴=0` leaves item 14, item 14 bis in characteristic two,
and their common quotient.  In item 14, `D=0`.  In item 14 bis, `D` is the
single marked seam `s=αλ=αρλ`; hence

```text
λsα=λαρλα=ρ²ρρ²=0,
```

and all further products through `D` vanish as well.  This proves `(133.7)`.
The theorem and list are on published pages 368--373 of K. Bongartz and
P. Gabriel, *Covering spaces in representation-theory*; the filter uses the
relations printed with items 14 and 14 bis on page 373.  This is the only
finite classification kernel in the proof.

Let `I=NDN`.  Every element of `I(x,x)` already has the form covered by
`(133.7)`, because the full two-object corner contains all morphisms with
endpoints in `{x,y}`, even those represented by paths through `z`.
Consequently `I(x,x)=0`.  Quotient by `I`.  This preserves `ρ³`, and it also
preserves the path

```text
h=μλ,
```

because `βhα=ρ³≠0`; it preserves the three arrows as well.  The corner at
`y` is now semisimple.

The arrow `γ` is the full generator of `N(z,y)`, while `h` is nonzero and
strictly below it.  Since `d=μβ` generates the radical at `z`, endpoint-chain
control gives

```text
h=d^nγ,                    n≥1.                         (133.8)
```

It follows that `k=βγ` is nonzero.  The arrow `λ` is the full generator of
`N(x,y)`, and `k` is strictly below it; since the target corner is
semisimple, for some `p≥1` one has

```text
k=ρ^pλ.                                                  (133.9)
```

Associativity now gives the whole crossed-arm argument in one line:

```text
h=(μβ)^nγ
 =μ(βμ)^{n-1}βγ
 =μ(βμ)^{n-1+p}λ
 =(μβ)^{n+p-1}h.                                      (133.10)
```

The exponent `n+p-1` is positive.  The endomorphism `d=μβ` is radical and
nilpotent, so `(133.10)` forces `h=0`, contradicting `βhα=ρ³`.  The crossed
shape is impossible.

## 5. The bare four-arm has an affine `D̃₆` quotient

Only the bare shape remains.  Quotient first by the harmless ideal from
`(133.7)`, and then by the return ray `ρ²`.  The surviving path rays give
the monomial category on the arrows `(α,λ,β,μ)` with relations

```text
0=(βμ)²=λα=αλ=αβμλ.                                  (133.11)
```

This quotient is exact, not merely a proposed presentation.  Every path not
in the monomial ideal of `(133.11)` is a distinct corner-chain ray and is a
subpath of one of the nonzero products forced by `ρ³≠0`; hence no additional
relation among the displayed monomial basis paths is inherited from `N`.

There is a seven-object occurrence functor from an acyclic affine `D̃₆`
quiver to `(133.11)`.  Its three central occurrence vertices have null-root
weight `2`, and its four leaves have weight `1`.  The exact checker verifies
all of the following:

1. the occurrence graph has affine Cartan null root `(2,2,2,1,1,1,1)` and
   every proper principal Cartan matrix is positive definite;
2. every occurrence path survives `(133.11)`; and
3. all left and right Hom-bifunctor naturality equations admit a retraction
   which is the identity on the occurrence paths.

Thus the occurrence functor is cleaving, and the affine one-parameter family
transfers to `(133.11)`.  The bare shape is representation-infinite, the
last contradiction.

We conclude that the assumption made before `(133.2)` was false.  The corner
parameter `ρ` is a quiver loop.  Claim 34 already proved uniqueness and the
absence of every other arrow on the folded cycle, completing Proposition
133.

## Exact machine audit

The deterministic command

```text
uv run python \
  experiments/normalization-form-theory/three_point_base_loop_shapes.py
```

was run under Python 3.12.11.  It asserts the five labelled survivors in
`(133.5)`, the affine `D̃₆` Cartan calculation, all surviving occurrence
words, and the complete Hom-bifunctor retraction.  The solved retraction has
21 selected coefficients among 46 exact Boolean equality classes.  No
floating-point calculation or randomized choice occurs.

## Canonical implications

- Close the folded base-loop residue left by claim 34.
- Admit the complete local penny-farthing quiver and the relations already
  proved in claim 32.
- Re-audit disjointness of distinct folded carriers and global simultaneous
  normalization using the now-completed supports.
