# Stable brick Brauer–Thrall with one-dimensional radical square

Date: 2026-11-18T14:22:19+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Let A be basic and finite-dimensional over an algebraically closed
field. For a partition of its primitive idempotents into X and Z
write e and f for the idempotent sums and set

    C=eAe,       B=fAf,       H=fAe,       U=(rad B)H+H(rad C).

Work in the closed orthant with nonnegative projective g-coordinates
on X and nonpositive ones on Z. Zero coordinates are allowed throughout.

**Theorem.** If dim U≤1, then either the orthant contains a missing
integral g-vector, or there are only finitely many isomorphism classes
of indecomposable two-term presilting complexes with g-vector in it.
Consequently stable second brick Brauer–Thrall and Demonet's conjecture
hold for every algebra satisfying dim U≤1 in every partition. In
particular they hold if dimₖ(rad A)²≤1. More generally it suffices that
dimₖ f(rad A)²e≤1 for every such partition, with no restriction on the
diagonal part of the radical square. The global conclusion means
that a brick-infinite algebra in this class has infinitely many
ordinary bricks of one dimension vector stable at one integral weight.

## Projective differentials and their first layer

For fixed nonnegative multiplicities use W_z on the negative side
and V_x on the positive side. A differential from ⊕_z Ae_z⊗W_z to
⊕_x Ae_x⊗V_x is a matrix with entries in
e_zHe_x⊗Homₖ(W_z,V_x). There are no common projective summands, so
every differential is minimal. The group acting is the product of
the automorphism groups of the two projective terms. Its orbits
classify minimal complexes. The orbit is open exactly when the
complex is presilting: the cokernel of the infinitesimal changes of
bases is its degree-one self-Hom, and the stabilizer is smooth because
it is open in the linear space of commuting pairs. Every presilting
complex in the orthant has this form by disjointness of its two terms.
An integral vector in the orthant is in the two-term silting fan
exactly when this fixed-size matrix space has an open orbit, by the
two-term correspondence and presilting completion.

Choose vertexwise complements to U in H. Reduction to H/U is the
representation space of a bipartite quiver Q₀ with one arrow z→x
for each chosen basis element of e_z(H/U)e_x. Vertex changes of
bases act in the ordinary quiver way. Radical entries in changes of
the projective terms have zero effect on this quotient. The image of
an open orbit must be open there, by the open linear projection.
If Q₀ is non-Dynkin, its extended Dynkin subgraph gives a nonzero
dimension vector with Euler value at most zero. No representation
of that vector has open orbit, giving the required missing g-vector.
We may suppose Q₀ is Dynkin. If U=0, all indecomposables are already
among its finitely many indecomposable representations.

For dim U=1 choose a generator in its unique block e_j U e_i,
with i∈X and j∈Z. Both diagonal radicals annihilate U since each
acts nilpotently on its single line. Over a fixed Q₀-representation F
the additional coordinate is a matrix T:W_j→V_i.

## Removing the radical changes of bases

For c∈e_x(rad C)e_i, composition h↦hc defines a linear functional
on e_j(H/U)e_x with values in U=k. Apply it to the corresponding
block of F to get F^c_{jx}:W_j→V_x. Similarly for b∈e_j(rad B)e_z,
using h↦bh on e_z(H/U)e_i gives F^b_{zi}:W_z→V_i. Define additive
functors on Q₀-representations by

    P(F) = ⋂_{x,c} ker F^c_{jx} ⊆ W_j,
    Q(F) = V_i / Σ_{z,b} im F^b_{zi}.

The transformations with identity vertex matrices translate T by
the sum of the spaces of maps u F^c_{jx} and F^b_{zi} v, for arbitrary
vertex matrices u:V_x→V_i and v:W_j→W_z. These are all translations:
expand a radical change of either projective term as identity plus
radical entries. Terms with a radical on both sides and terms acting
on T vanish because the diagonal radicals annihilate U. Conversely
each listed matrix is achieved by an invertible identity-plus-radical
change. Compositions realize all sums.

The first translation space is exactly the space of maps W_j→V_i
vanishing on P(F). Such maps factor through the joint column of the
finitely many maps obtained from bases for c, and a map from its
image extends linearly to the direct sum of the V_x. The second
translation space consists of the maps with image in the indicated
sum of images, by lifting linearly to their direct sum of sources.
The quotient, via restriction and projection, is thus

    Homₖ(P(F),Q(F)).

The remaining group on this space is precisely Aut_{Q₀}(F), acting
through the two functors. Vertex matrices lift independently to
the projective terms and preserve the chosen splitting of H. Hence
isomorphism classes above F are classified by the orbits on this full
matrix space. Above an open orbit of F, existence of an open orbit of
the differential is equivalent to existence of an open orbit on this
quotient. Indeed the dimensions of an orbit and of the ambient space
both add the same base orbit dimension, and in the fibre both add
the translation space dimension. The fibre and total affine parameter
spaces are irreducible. These orbit arguments hold in any characteristic.

## Line actions and two finite posets

Write an open-orbit F as ⊕ F_h⊗k^{m_h} with distinct Q₀-indecomposables
F_h. These form a finite list with Ext¹(F_h,F_l)=0 for every pair,
including h=l, by the hereditary arrow complex. All multiplicities
on this list, including arbitrary zero coordinates, again give an
open-orbit representation. There are only finitely many choices of
lists since Q₀ is Dynkin. Each F_h is a brick.

Assume every integral vector in the orthant has an open-orbit
differential. If P(F_h) and Q(F_h) are both nonzero, Aut(F_h)=k×
acts trivially on their nonzero matrix space. This gives no open orbit
at the vector of F_h, a contradiction. The two active index sets are
therefore disjoint. If there is an index h with P(F_h)≠0 and an index
l with Q(F_l)≠0, consider F_h⊕F_l. All cross maps between these
summands vanish under both functors. The image of the automorphism
group on the two spaces consists of independent scalar matrices.
Its orbits in the nonzero matrix space have dimension at most one.
Thus both P(F_h) and Q(F_l) must be lines. This proves the line
assertion for the entire list when both kinds of index are present.
If either kind is absent, the fibre is zero in every multiplicity and
its indecomposable lifts are just the individual F_h.

Order the source indices by h≤h′ when some F_h→F_h′ acts nontrivially
on their P-lines. This is transitive by composition on lines, and
two distinct indices cannot be related both ways because the resulting
endomorphism is an invertible scalar on the brick F_h. Define the
sink order in the same way with Q. After choosing bases, the induced
linear maps for each comparison fill its scalar line. At arbitrary
multiplicities the groups induced on ⊕P(F_h)⊗k^{m_h} and
⊕Q(F_l)⊗k^{m_l} are the two independent incidence matrix groups.
Indeed every allowed block lifts separately through its Hom space,
and a matrix of such lifts with invertible diagonal multiplicity
blocks is invertible on the Krull–Schmidt sum. Blocks involving
inactive summands can be set to zero off the diagonal. The matrix
between the two sides is unrestricted.

## Finite type of the remaining matrix problem

This last orbit problem is the prinjective module problem for a
bipartite poset. Reverse each of the two orders and put every element
of the first before every element of the second. Use left modules
over its incidence algebra, with projective restriction to the first
side and injective restriction to the second. Morphisms of two
indecomposable projectives on the first side, or two indecomposable
injectives on the second, run opposite to the incidence order and
give exactly the allowed blocks above. For one generator h and one
cogenerator l the cross action is specified by a functional on the
incidence line h→l. With sums of such terms it gives arbitrary
matrices in all cross positions. The normalized path basis makes the
two changes of basis precisely ordinary block composition. These
identifications preserve isomorphisms and direct sums.

For these multiplicities the prinjective Tits form is the dimension
of the two incidence matrix groups minus the dimension of the full
matrix space. Explicitly, sum the squares of all multiplicities, add
the products for strict comparisons within each side, and subtract
the products for every cross pair. An open orbit requires this
integer to be positive at each nonzero multiplicity vector because
the common scalar always stabilizes the matrix. Thus the form is
weakly positive.

The finite-type criterion for bipartite posets now gives finitely
many indecomposable prinjectives. The exact input can also be read
through minimal corners. If the type were infinite, a minimal induced
infinite bipartite subposet would be critical by [von Höhne and Simson,
Theorem 1.2](https://doi.org/10.1006/jabr.1997.7261). Its incidence algebra
is prin-critical, including existence of a preprojective component,
by [Kasjan, p. 304 following Definition 3.1](https://matwbn.icm.edu.pl/ksiazki/cm/cm76/cm76212.pdf).
The restriction of our form to this subposet is its prinjective form,
as is also seen from the dimension formula for the same matrices.
It is weakly positive, contrary to Kasjan's Theorem 2.10(3). This
argument uses the specified bipartition, including nonsimple
projective and injective restrictions on their respective sides.

Every decomposition in the reduced matrix problem lifts to a direct
sum of differentials. Use the corresponding direct sums of the
representations F_h and of representatives of their maps P(F)→Q(F),
choosing representatives in Hom(W_j,V_i) blockwise. All other lifts
of the same reduced orbit are isomorphic to this one. Inactive types
split off with zero added matrix and supply only the finite original
list. Hence there are finitely many indecomposable presilting
differentials over each compatible list and finitely many on the
whole orthant. This proves the orthant assertion.

Finally there are finitely many partitions. If every integral
g-vector is present and all their U have dimension at most one,
A has only finitely many indecomposable two-term presilting complexes,
so is τ-tilting finite and brick-finite. Otherwise a missing integral
vector gives an ordinary common-weight stable family by the
[missing-vector theorem](2026-11-18-113801-missing-g-vectors-and-stable-bricks-over-arbitrary-fields.md).
The numerical consequences use U⊆f(rad A)²e.
