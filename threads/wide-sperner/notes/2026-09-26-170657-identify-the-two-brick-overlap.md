# The two-brick overlap is the maximal-brick orthogonal category

Date: 2026-09-26T17:06:57+09:00
Agent: codex
Status: proved/agent

Retain the hypotheses and notation of
[`2026-09-26-165632-two-brick-overlap-reduction.md`](2026-09-26-165632-two-brick-overlap-reduction.md).
Thus `A` is representation-finite over `C`, a radical ideal affects
exactly the bricks `S,T`, and `St(S)` has no greatest member. After
duality if needed, the unique nonsplit orthogonal-brick extension is

    0 -> X -> T -> S -> 0.

The preceding note constructed two new coatoms, `H_+` containing
`T` and `H_-` omitting it, and smaller wide categories with

    H_-=Filt(S) direct-sum E,
    H_+ intersect H_-=Filt(S) direct-sum F,
    greatest St(T)=Filt(T) direct-sum D.

Here `D` is the two-sided Hom-orthogonal category of `T`, `B` is
the Serre subcategory of `H_+` obtained by deleting its simple `S`,
`rk B=rk E=n-2`, and `rk D=rk F=n-3`.

This note strengthens the numerical equality `w_D=w_F` to

    D=F                                               (1)

as actual full wide subcategories of `mod A`. It also determines
all containments between the three star families. General two-brick
strong-Sperner transfer remains open.

## 1. A three-dimensional coarse cone

Use the common real projective Grothendieck space and the quotient
g-fan refinement from the preceding note. Its two new rays
`rho_+,rho_-` define `H_+,H_-`. Their span

    sigma_0=cone(r_+,r_-)

is a fine cone whose semistable category is
`K=Filt(S) direct-sum F`, of rank `n-2`.
Its affected simple set is `{S}`. The semistable rank formula makes
its coarse carrier a three-dimensional cone `tau`.

The coarse carriers of `rho_+` and `rho_-` have dimension two,
because each of their semistable categories has just the affected
simple `S`. They are faces of `tau`. They are distinct: otherwise
`sigma_0` would be contained in their common two-dimensional face,
contradicting the carrier dimension three.

As `tau` is simplicial, write its old rays as `u,v,w`, with

    r_+ in relint cone(u,v),
    r_- in relint cone(u,w).                           (2)

This notation includes a relabelling of its old rays. There are no
other rays of the fine fan inside `tau`: a coarse fan has no
additional ray in one of its cones, and the whole refinement adds
only `rho_+,rho_-`.

Take a transverse affine section of `tau`. Its triangle has vertices
`u,v,w` (after positive rescaling), with the two added points on
the edges `uv,uw`. The fine cone `sigma_0` gives the edge between
the two added points. It cuts off the triangle at `u` and leaves
the convex quadrilateral with vertices `r_+,v,w,r_-`.

The remaining triangulation must choose exactly one of the diagonals

    cone(r_+,w)       or       cone(r_-,v).             (3)

Both are interior two-cones of `tau`, so the chosen one has coarse
carrier `tau`. This uses only the restriction of a simplicial fan
refinement to one coarse cone.

## 2. The other diagonal has T simple

View the class of `S` as a linear functional on the weight space.
Both `r_+,r_-` evaluate to zero on `S`. But this functional does
not vanish identically on `span tau`.

Indeed, the coarse semistable category at the interior of `tau` is

    W_(A/I)(tau)=Filt_(A/I) S(F),                     (4)

by removing the affected simple `S` from `K`. The classes of the
`n-3` simple objects of `F` are linearly independent, by the
Grothendieck-group injection in tau reduction. Their common
annihilator has dimension three and contains `span tau`, so is
exactly that span. If `S` vanished there, its class would be in
their linear span. This contradicts the independence of the simple
classes `{S} union S(F)` of `K`.

Write `r_+=a u+b v` and `r_-=c u+d w` with all four coefficients
strictly positive. Evaluation on `S` gives

    a u(S)+b v(S)=0,       c u(S)+d w(S)=0.

None of `u(S),v(S),w(S)` is zero, by the previous paragraph.
In particular, `v(S)` and `w(S)` have the same nonzero sign.
Every interior weight of either candidate diagonal in (3) therefore
has nonzero value on `S`. Thus `S` is not semistable there.

The chosen diagonal has dimension two and coarse carrier dimension
three. The rank formula says its semistable category has exactly
one affected simple. It must be `T`.
The diagonal cannot contain `rho_-`, since passing to that ray
would put `T` in `H_-`, which does not contain it. Hence the chosen
diagonal is

    sigma_T=cone(r_+,w).

Its wide has rank `n-2` and has `T` simple. The greatest member of
`St(T)` has the same rank, so

    W_A(sigma_T)=Filt(T) direct-sum D.                 (5)

Both `sigma_0` and `sigma_T` have interior weights in the interior
of the same coarse cone `tau`. Removing the affected simple `T`
from (5), and comparing with (4), gives

    Filt_(A/I) S(D)=Filt_(A/I) S(F).

These two semibricks are therefore identical as `A/I`-modules and
as inflated `A`-modules. Taking their extension closures in `mod A`
proves (1).

The only literature inputs are the source-checked g-fan and reduction
facts cited in the preceding note. In particular the injection of
Grothendieck groups is part of the same reduction theorem, not an
assumed linear independence of arbitrary collections of bricks.

## 3. The source vertex X in B

The simple objects of `B` are `X` and those of `D`. For a simple
`Z` of `D`, apply `Hom(Z,-)` to the extension in the introduction.
The vanishings

    Hom(Z,S)=0,       Ext^1(Z,T)=0

imply `Ext^1(Z,X)=0`. Thus `X` is a source vertex in a basic
algebra model of `B`; as before, self-loops are allowed. Its corner
after deleting `X` is the vertex quotient, whose module category
is the Serre subcategory `D`.

The Serre-corner theorem consequently identifies

    j:wide(D) -> St_B(X),
    j(U)=Filt_B({X} union S(U)),                      (6)

as an induced order isomorphism with rank shift one. In particular,
`U' subset j(U)` for `U',U in wide(D)` if and only if `U' subset U`.

## 4. All containment edges between the three families

Write their embeddings into the new layer as

    b(V)=Filt_A({S} union S(V)),     V in wide(B),
    e(W)=Filt(S) direct-sum W,       W in wide(E),
    t(U)=Filt(T) direct-sum U,       U in wide(D).

The maps `b,e` agree exactly on `wide(D)`, by (1), and `t` is
disjoint from both. Each embedding preserves and reflects order,
with rank shift one.

For the two `S`-families, the only cross-family containments are
those supplied by the shared principal ideal `wide(D)`:

    b(V) subset e(W) iff V subset D and V subset W,
    e(W) subset b(V) iff W subset D and W subset V.    (7)

For example, a `b(V)` contained in `e(W)` is in `H_+ intersect H_-`;
the star identifications give the first condition and then the
ordinary inclusion in `E`. The other direction is the same argument.

No member of an `S`-family lies below a member of the `T`-family:
it contains the object `S`, while the greatest `T`-star member
does not. A member of the `T`-family cannot lie below `e(W)`, since
`H_-` does not contain `T`. The remaining cross edges are exactly

    t(U) subset b(V) iff X belongs to V and U subset V.  (8)

For necessity, the Serre-corner quotient deleting `S` maps `T`
to `X` and is the identity on `B`; apply it to the inclusion.
For sufficiency, `b(V)` contains `S,X,U`, hence the extension `T`
and its indicated filtration and direct-sum category.

Thus (7)--(8), together with the three internal orders, determine
the entire induced order of the new layer. They contain no further
unknown algebra-level containment relation.

In particular, the families

    {t(U) : U in wide(D)},
    {b(j(U)) : U in wide(D)}

together form an induced copy of `wide(D) times {0<1}`, with ranks
shifted by one. Its rank center is `n/2`. Under the smaller-rank
induction hypothesis this is a strongly Sperner centered piece.
The remaining vertices have not been shown to form a strongly
Sperner centered piece, so removing this product does not complete
the transfer.

## Canonical implications

Strengthen claim 49 by identifying its overlap category with `D` and
by recording the complete order description (7)--(8). The numerical
rank-polynomial identity and cut bound from the preceding note
remain valid. The centered product just exhibited gives genuine
containment edges; it does not justify a matching for the remainder.

The unresolved step is now a matching problem for this explicit
gluing of `wide(B)`, `wide(E)`, and a further copy of `wide(D)`.
No general two-brick transfer or full campaign resolution is claimed.
