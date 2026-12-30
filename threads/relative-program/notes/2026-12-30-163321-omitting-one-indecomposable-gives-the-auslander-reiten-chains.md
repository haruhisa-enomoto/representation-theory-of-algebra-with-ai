# Omitting one indecomposable gives the Auslander–Reiten chains

Date: 2026-12-30T16:33:21+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

## 1. An example of the whole graph, in every finite type

Let C be an idempotent complete extriangulated category of
finite type, Hom-finite over a commutative Artinian ring with
bilinear extensions. As usual families include sums, summands
and isomorphic objects. In the [graph of hereditary categories](2026-12-30-161238-a-hereditary-category-is-determined-by-its-two-boundaries.md)
draw an arrow from the injectives to the projectives of each full
hereditary subcategory with inherited realizations and enough
of both. If x is indecomposable let Aₓ be the family of all
indecomposables except x, closed additively.

**Theorem.** Ignoring loops, the entire graph on these vertices is

    Aₓ → Aᵧ       precisely when      y=τ⁻¹x    and    y≠x.

Here τ⁻¹ is defined on the noninjective indecomposables. Aₓ
satisfies the approximation condition exactly when x is not
a fixed point of τ. All components giving matches at this size
are precisely the chains of the partial AR translation starting
at a projective and ending at an injective, with length zero
allowed. Thus if all indecomposables except p are given, where
p is projective, the partner omits the injective reached by
following p along τ⁻¹. No directed cycle gives a match.

For example take representations of 1→2→3. Write ij for the
interval from i to j and i for a simple. One whole component is

    all except 3   →   all except 2   →   all except 1.

The nonsplit rows are

    3 → 23 → 2,                  2 → 12 → 1.

Indeed each is almost split by the formula
Hom([i,j],[r,s])≠0 iff r≤i≤s≤j, with dimension one when
nonzero. In the first row every map from 3 to an object other
than 3 extends over 23, and every map to 2 from an object
other than 2 lifts through 23. The second row has the same
property. The middle family is closed in neither direction.
The two end families have no direct arrow.

## 2. The relative extensions

There are enough projectives and injectives and AR duality in
C by the [enlargement theorem](2026-12-29-125106-enlarging-a-hereditary-extriangulated-structure.md)
applied to the split substructure. For a family A containing
all injectives keep just the extensions killed by pushing to A.
Write Eᴬ for this structure. Its injectives are precisely A
and there are enough since a left A-approximation can be made
an inflation by appending an inflation into an injective.
The AR pairing gives

    D Eᴬ(z,x) = (C/[A])(x,τz),                                   (1)

using zero for projective z. Indeed the annihilator of the
pushforward tests on the dual side consists of the maps
factoring through A. Here [A] is the object ideal. Formula (1)
also gives the other boundary and enough projectives. The
projectives are all indecomposables except the types τ⁻¹x
for x outside A. Alternatively use the finite generator argument
in Eᴬ to see sufficiency.

Suppose first x is not injective. Apply (1) to A=Aₓ.
The only potentially nonzero extension group on indecomposables
is Eᴬ(y,x) for y=τ⁻¹x, and this group is indeed nonzero by the
identity of x in the quotient. Take a minimal left
A-approximation x→a and its conflation x→a→z. Every summand
of z must be of type y, since a summand on which the extension
vanishes would split off and contradict minimality. The
conflation does not split, so z≠0.

If y≠x we have z in A. Thus Eᴬ on C is hereditary with injectives
A and projectives Aᵧ. For completeness, copresentations of
length one give surjectivity of Eᴬ(v,w)→Eᴬ(u,w) for any
Eᴬ-inflation u→v by lifting maps into injectives. Hence the
first term of every projective deflation is projective, giving
the other presentations. Now any other nonloop outgoing arrow
from A would also have a target containing x. By rigidity in
Eᴬ it must omit y, so it is the same arrow. If y=x then z is
outside A and even the approximation condition fails. No
nonloop arrow can occur, as its target would contain x and
give x an A-copresentation by the boundary theorem.

For an injective x the family Aₓ is inflation-closed since
every inflation from x splits. For a noninjective x it contains
all injectives and misses x, so is not inflation-closed. The
opposite statement characterizes projectives. This proves the
theorem, since the partial bijection τ⁻¹ in finite type consists
of chains between the stated ends and cycles. This argument
allows irreducible endomorphisms. It does not require the
almost split conflation itself to give the relative copresentation.

## 3. Several omitted objects

Let D₀ be any set of noninjective indecomposables with

    D₀ ∩ τ⁻¹D₀ = ∅.

Use A for the complement of D₀ and B for the complement of τ⁻¹D₀,
both closed additively. Then there is an arrow A→B. The full
list of outgoing neighbours of A, including A itself, is easy to
describe. In C/[A] order the omitted indecomposables by taking
the transitive closure of

    x ≼ y    if    (C/[A])(x,y) ≠ 0.                               (2)

This is a partial order. For each upper set Y in D₀, keep the
members of D₀ outside Y omitted, and move the omitted objects
of Y by τ⁻¹. Explicitly the new family X_Y omits

    (D₀ ∖ Y) ∪ τ⁻¹Y.                                              (3)

Every outgoing neighbour occurs exactly once in this list.
The order by extension vanishing in H(A,B) is inclusion Y⊆Z,
so is a distributive lattice. In a component giving the matching
it is precisely the interval [A,B] and there is an arrow
X_Y→X_Z exactly for Y⊆Z.

Indeed by (1) the last term of any minimal Eᴬ-injective
copresentation lies in add(τ⁻¹D₀), by the same minimality
argument as for one object. This family is in A, so Eᴬ is
hereditary with injectives A and projectives B. Thus
H(A,B) is this structure on C. Every vertex receiving an
arrow from A is precisely a rigid family of size |A| here.
For such a vertex X take Y to be the omitted types from D₀
which now belong to X. For x in Y, rigidity forces τ⁻¹x to
be absent by (1). Counting gives exactly (3). The rest of
rigidity by (1) says (C/[A])(Y,D₀∖Y)=0, which is the upper
set condition.

To check that (2) has no nontrivial cycles, one can also see
the structure of the quotient directly. The category C/[A]
identifies via Δx=Eᴬ(−,x)|A with the torsion class of defects
of the Eᴬ-deflations in A in mod A. This is the [defect
equivalence](2026-12-29-122346-the-two-parts-of-a-defect-and-one-sided-ar-translation.md#1-separating-the-parts)
applied to Eᴬ. Every object outside A up to indecomposables
belongs to B. Consequently every member of this torsion class
is projective in it by the [projective defect calculation](2026-12-30-162033-the-common-defect-on-two-finite-families.md#2-projectives-on-the-two-sides).
In detail, the class is the tensor annihilator of C(B,A)
since a map between injectives is a deflation in Eᴬ iff every
map to its target from B lifts. Thus all its short exact
sequences split. Any nonzero map between its indecomposables
is onto, since its image and cokernel are in the torsion class
and the image therefore splits off the target. Lengths strictly
decrease on nonisomorphisms. This proves antisymmetry.

Finally Eᴬ(X_Z,X_Y)=0 says (C/[A])(Y,D₀∖Z)=0 by (1).
For upper sets this is equivalent to Y⊆Z, using the identities
on Y. Apply the [rigid interval theorem](2026-12-30-161238-a-hereditary-category-is-determined-by-its-two-boundaries.md#6-the-order-inside-one-arrow)
for the assertion in a component giving the matching. Outside
such components the assertion about the order concerns the
structure H(A,B) itself. For instance a two-cycle in §1 gives
arrows in both directions in the ambient graph.

The algebra of a basic generator of C/[A] is hereditary. Indeed
in the identified torsion class every map is an epimorphism
onto its image followed by a split monomorphism. Thus the image
of any map of covariant representables is representable, by
factorization through that image. A submodule of a finite
projective over the corresponding Artin algebra is an image of
this form, hence projective.

## Canonical implications

In finite type the graph of hereditary categories on families
missing one object recovers the partial AR translation up to
loops. The matching at that size pairs the respective omissions
along its chains. For omitted noninjectives disjoint from their
inverse translates, the outgoing neighbours form a distributive
lattice in the maximal outgoing hereditary category. Its labels
are the omitted objects and its order uses the additive quotient
by the retained family.
