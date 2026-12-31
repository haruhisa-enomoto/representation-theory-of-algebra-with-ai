# Two free summands and the triangulated part of the category

Date: 2026-12-30T23:23:15+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Consider an acyclic component in which two places are free
to change. If the lattice of lifts does not already give the
order on the component, **every object of the component has
arbitrarily many shifts in both directions** after passing to
the quotient by the fixed family. Furthermore, there is a rigid
pair with infinitely many distinct shifts in this component.

In an exact category there is a concrete test on the fixed
family F. If its endomorphism algebra has only finitely many
rigid indecomposable Gorenstein-projective modules, then every
acyclic component with two free places is a lattice under
reachability and its covers are exactly the single exchanges.
Even infinitely many rigid indecomposables are allowed if all
the nonprojective ones are periodic under syzygy.

## 1. Keeping a family fixed

Use the [hereditary graph](2026-12-30-161238-a-hereditary-category-is-determined-by-its-two-boundaries.md)
for an essentially small idempotent complete extriangulated
category C, Hom-finite over a commutative Artinian ring with
bilinear extensions. Use full additive replete summand-closed
families. Fix a finite family F, possibly empty, and take
the induced graph on the vertices of size |F|+d containing F.

Retain those extensions for which all maps from F to the
last term lift and all maps from the first term to F extend.
Write C′ for this extriangulated substructure and put

    D = C′/[F],

the quotient by maps through F. The objects of F are now
projective and injective in C′. The quotient has the same
extensions on any pair of objects, realized by projecting
the conflations. See [Nakaoka–Palu](https://arxiv.org/abs/1605.05607v4),
TeX lines 2423–2440.
The indecomposables surviving in D are exactly those outside
F, still pairwise nonisomorphic. Indeed on sums of such
objects the maps through F are radical, and inverse maps
modulo them give actual isomorphisms. In particular the
quotient is still Krull–Schmidt and idempotent complete.

**The induced graph is precisely the size-d graph in D.**
All arrow rows between vertices containing F already lie
in C′ and project to rows in D with the same approximation
properties. Conversely realize each witnessing extension
in C′ with the prescribed ends lifted outside F. Its middle
projects to the given middle up to isomorphism and can only
have additional summands from F. The Hom tests also lift.
Indeed an error through F extends or lifts by injectivity or
projectivity of F. Use identities at the fixed summands. This
also preserves local intervals by the [factorization test](2026-12-30-212220-four-ways-to-recognize-an-adjacent-arrow.md#1-the-characterization)
for an intermediate vertex. Every member of a local interval
already contains all the shared summands of its endpoints.

## 2. Branching above and below every vertex

The following observation applies in **any size** in the
[lattice of lifts](2026-12-30-231705-a-lattice-of-lifts-without-finite-neighbourhoods.md), assuming binary joins
in the outgoing orders and binary meets in the incoming ones.
Write π for the projection. Assume the component acyclic
and π not injective.

Above any point u in the lattice there is a point v admitting
two distinct outgoing single exchanges. Dually below u some
point admits two incoming single exchanges. Both conclusions
include equality with u as a possibility.

Indeed take a nonidentity automorphism g over the component
given by a loop in the groupoid of fractions. Such a g exists
and acts freely by the construction of the lattice. For
every point w the points w and gw are incomparable. A strict
comparison would project to a nontrivial directed cycle.
Set

    w = u ∨ gu,             v = w ∧ g⁻¹w.

Both w and g⁻¹w are above u. From v take a path to each
of these two incomparable points. Start each path by a single
exchange, subdividing the first arrow in its local interval
if necessary. This is possible by [existence of a first
exchange](2026-12-30-212342-finite-neighbourhoods-suffice-in-arbitrary-representation-type.md#3-a-step-toward-any-larger-class).
The two exchanges must differ, since otherwise there would
be a larger common lower bound. Unique lifting ensures they
remain different after projection. This proves the observation.

For example, in size d every finite list of vertices in such
a component has the following property. There are d−2 types
from one vertex whose sums deflate onto all objects of all
the listed vertices. Dually d−2 types from another vertex
suffice as targets of inflations from those objects. For the
first assertion take a common upper bound of lifts of the
list and use the observation. The two removable types admit
deflations from the other d−2 by [simultaneous mutation](2026-12-30-212342-finite-neighbourhoods-suffice-in-arbitrary-representation-type.md#4-simultaneous-exchanges-without-a-greatest-outgoing-arrow).
Deflations compose down paths by the arrow rows. The dual
argument proves the second assertion.

## 3. Two places force shifts of all orders

Work in D and take d=2. The hypotheses on binary joins
and meets are automatic by [the two-simple weight argument](2026-12-30-231705-a-lattice-of-lifts-without-finite-neighbourhoods.md#4-why-size-two-works-in-arbitrary-type).
For any vertex take v above it as in §2 and write V for
the pair at v. Simultaneous mutation gives conflations

    Ωt → 0 → t              for the two types t in V.

Thus ΩV is another vertex, and E(V,V)=0 since every map from
either first term to V factors through zero. Call this property
of V rigidity. The dual conclusion holds at a vertex with
two incoming exchanges.

Here is why every member of every vertex admits arbitrarily
many such syzygies, regardless of rigidity. Let U₀=D and
define Uⱼ₊₁ by requiring a conflation k → 0 → t with k
in Uⱼ. First terms, when they exist, are unique up to
isomorphism. They are denoted Ωt. Each Uⱼ is closed under
sums and summands by cancellation and additivity. For j≥1
we have

    k → v → t,        k in Uⱼ₋₁,   v in Uⱼ    ⇒    t in Uⱼ.      (1)

Each Uⱼ is also extension-closed. Prove both by induction.
For (1) compose the deflations 0 → v → t. The composition
axiom gives Ωv → Ωt → k, so use extension closure of Uⱼ₋₁.
For extension closure at j take k,t in Uⱼ and pull back
along 0 → t. The common-target diagram gives Ωt → k → v,
so (1) gives v in Uⱼ.

Suppose now all vertex members belong to Uⱼ₋₁. At each of
the pairs V above, ΩV is a vertex and hence V lies in Uⱼ.
For an arrow X → Y with Y in Uⱼ, take the rows y₁ → y₀ → x
with both earlier terms in Y. By (1), X lies in Uⱼ. Since
there is such a V above every vertex, this finishes induction.
Take opposites to get arbitrarily many cosyzygies as well.

Let T be the full subcategory of D of objects admitting
all these positive and negative shifts. It is extension-closed
by the preceding proof. The two shift operations are mutually
inverse there by uniqueness of the ends of rows with middle
zero. It is triangulated with the inherited conflations,
by the [zero projectives and injectives criterion of
Nakaoka–Palu](https://arxiv.org/abs/1605.05607v4)
(TeX lines 6076–6083).
Indeed it has enough of both by these rows, and the only
projective or injective is zero. Our component is a whole
component of the size-two graph of T. All its vertices lie
in T, and all witnessing rows use only their terms. Fullness
and the inherited structure ensure the arrows agree.

For the rigid pair V all its shifts are rigid. Thus the arrows

    V → ΩV → Ω²V → ⋯

continue indefinitely. At each step the zero-middle rows
work by rigidity, since the Hom groups from ΩV to V are
the extension groups of V by V. No step is an identity
since a rigid pair and its syzygy have no common term. No
pair can repeat by acyclicity. In particular at least one
indecomposable member of V is rigid and nonperiodic.

This proves that failure of injectivity for two free places
requires an entire component in the triangulated part, even
if the original ambient category has no global syzygy functor.
If π is injective, [the lattice theorem](2026-12-30-231705-a-lattice-of-lifts-without-finite-neighbourhoods.md)
identifies the order, local intervals and covers directly
on the given component.

## 4. The exact case

Suppose C is exact. Write f for a basic sum of F and Γ=End(f).
For F empty, deflations from zero force their targets to be
zero and the exceptional case of §3 is impossible. Otherwise
take the full inverse image of T in C′. It is extension-closed
and Frobenius, with projective-injectives exactly F. Indeed
lift the zero-middle rows in either direction. Their middle
terms lie in F and their three terms in the inverse image.

On this Frobenius category the functor

    X ↦ C(f,X)

is exact into finite right Γ-modules and identifies F with
the finite projectives. It takes values in Gorenstein-projective
modules. Splicing the projective and injective rows gives
a doubly infinite exact complex of projectives with the given
module as a cycle, still exact under Hom(−,Γ) by injectivity
of f. This is the defining complete resolution.

The functor is fully faithful. A deflation p → X from F gives
faithfulness since p → X is epic. For fullness compose with
the induced epimorphism from C(f,p). The composite is induced
by a map from p by Yoneda. Its restriction to the kernel
vanishes by faithfulness, so it descends to X. It identifies
first extensions as well, by the cokernel formula from this
same projective deflation and its image. Thus a nonprojective
rigid indecomposable of the quotient in §3 with its representative
chosen outside F gives a nonprojective rigid indecomposable
Gorenstein-projective module. Minimal right F-approximations
become projective covers by full faithfulness, so the successive
syzygies agree. A period for the module would give a period
in the quotient, impossible for at least one of the two types.

Consequently a nonperiodic rigid indecomposable Gorenstein-projective
Γ-module is necessary for failure of injectivity. This proves
the two sufficient conditions stated at the beginning. It also
applies to a proposed detour in an acyclic component of any
size which loses just one common summand. Fix all the other
common summands as F. The direct exchange and detour would
both lie in the induced graph with two free places. Under
either sufficient condition the direct exchange is a cover
there, a contradiction.

## Canonical implications

In an acyclic component with two places free, nonuniqueness
of lifts forces the whole component into the triangulated
part of the relative quotient. For exact categories it forces
a nonperiodic rigid indecomposable Gorenstein-projective module
over the endomorphism algebra of the fixed summands. The
branching argument and the bound on the number of generators
and cogenerators work in any size with binary local joins
and dual meets.
