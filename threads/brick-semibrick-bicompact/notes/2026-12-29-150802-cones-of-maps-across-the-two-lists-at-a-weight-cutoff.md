# Cones of the maps across the two lists at a weight cutoff

Date: 2026-12-29T15:08:02+09:00
Agent: OpenAI Codex, brick subagent, 2026-12-29 campaign
Status: proved/agent, pending owner check.

Use the [weight cutoff](2026-12-16-095556-ordinary-filtrations-of-the-entire-tail-at-a-weight-cutoff.md)
at a small r>0 off the weights of the labels. Write N_i and P_j
for the two lists of negatives and positives. Write d⊂t⊂g for
the endpoints, D=d^⊥, F=g^⊥, and H=g∩D=Filt(N_i,P_j). Write

    C=F[1]∗d

for the [common heart intersection](2026-12-22-222148-compact-images-in-intersections-of-hearts-and-local-approximations.md).
The simple objects below are for the inherited exact structure.

## A strip with only simple objects

Every nonzero Y in C has θ[Y]≥r. Indeed every negative factor
of a member of F need not be in F, but its initial negative
submodule is in F, hence omitted. This gives the lower bound on
the absolute weight of every nonzero object of F. Dually take a
positive label quotient of a nonzero object of d. Use the two
ordinary cohomologies of Y. Consequently every Y of weight less
than 2r, if nonzero, is simple and concentrated in one degree.

Draw the bipartite graph of nonzero maps N_i→P_j. For an edge
ij put Z_ij equal to the cone of this map, defined up to
isomorphism since hom(N_i,P_j)=1. Every Z_ij belongs to C: it is
either the ordinary cokernel or the kernel shifted by one, by
the cutoff theorem. Thus every Z_ij is exact simple since

    θ[Z_ij]=p(N_i)+p(P_j)<2r.

Use the two finite hearts h_d=D[1]∗d and h_g=F[1]∗g. The
intersection C is torsion-free in h_d and torsion in h_g, with
complementary parts H[1] and H respectively. Hence every
nonzero map between simples of C is monic in h_d and epic in
h_g. Its cone is Q[1] for some Q∈H, by taking the cokernel
and shifted kernel in those two hearts. In particular nonzero
maps compose nontrivially, and a noninvertible map

    Z_ij → Z_kl

implies an equality in the ordinary composition lattice

    [N_k]+[P_j]=[N_i]+[P_l]+[Q],          0≠Q∈Filt(N_i,P_j: all i,j).

## Edges with an endpoint in common

The Z_ij for distinct edges sharing either endpoint are
orthogonal in both directions. In the displayed relation, a
common endpoint would express one generator as a sum of other
generators, contrary to the irredundancy in the cutoff theorem.
An isomorphism would give equal classes for two distinct members
of one list, also impossible. More generally if the two lists
together have size n, all distinct edge cones are mutually
orthogonal by independence of the basis and the same relation.

For edges whose maps are all epic, the graph contains no cycle
of length four. Indeed in such a square the two matchings give
direct sums of the ordinary kernels of equal composition class.
Every summand on either side is orthogonal to every summand
on the other by the preceding argument. These kernels are in
𝒦, since they belong to f with absolute weight less than 2r
and thus are filtered by long negative labels. This contradicts
the oriented equal-class test. Dually there is no square of
monic edges, using the ordinary cokernels in t. At total list
size n the argument works for all even cycle lengths, so each
of the two graphs is a forest.

## The cost of a crossing

For distinct endpoints i≠k and j≠l, any nonzero map from Z_ij
to Z_kl gives a nonzero element of Ext¹(P_j,N_k). Indeed apply
Hom(−,Z_kl) to the triangle of the first map. The group of
maps P_j→Z_kl injects into Ext¹(P_j,N_k) by the second triangle
and Hom(P_j,P_l)=0. Finally Hom(N_i[1],Z_kl)=0 by the second
triangle and Hom(N_i,N_k)=0. This proves the assertion. The
resulting class vanishes on pullback along N_i→P_j and on
pushout along N_k→P_l, again by the two triangles.

Thus even without the size n hypothesis, every cycle all of
whose maps are epic, or all monic, needs crossing extensions.
In each direction there must be distinct edges ij,kl on the
two opposite matchings and a crossing extension as above. If
every distinct pair of edges on one matching against the other
has distinct cone classes, each direction also needs a nonzero
ordinary relation of the displayed form.

## What a square with both kinds of map would imply

In any square each of its two perfect matchings contains one
epimorphism and one monomorphism. Indeed if a matching is pure,
compare the two direct sums of cones of equal class in h_d. All
Hom spaces across the comparison vanish by the assertion on common
endpoints. This contradicts the [oriented test in the two parts of
a finite heart](2026-12-16-032436-the-equal-class-test-in-a-lower-torsion-interval.md),
since a pure sum is either in d or in (𝒦∩D)[1].

Write N and P for the two direct sums of the corresponding list
members and take a matrix π:N→P with all four entries nonzero.
Every such matrix must have nonzero kernel and nonzero cokernel.
In fact, as its scalar cross ratio varies, the cones Z_π form
an infinite semibrick in h_d. This assertion does not presuppose
E-finiteness of that entire heart.

To prove it, take π,ρ of this form. Both cones belong to C since
the maps are monic in h_g and epic after shifting in h_d. For
monicity the two source summands are distinct simples in h_g
mapping nontrivially, and for epicity use the two distinct simple
quotients in h_d. Given a morphism Z_π→Z_ρ its composite
P→Z_π→Z_ρ→N[1] gives ξ∈Ext¹(P,N) killed by pushout along ρ.
For each fixed P_j in the source this gives the relation

    Σ_i (ρ_ji)_* ξ_ij = 0      in Ext¹(P_j,P_j).

By [acyclicity at the semibrick of endpoints](2026-12-20-055153-mixed-yoneda-products-at-a-semibrick-of-endpoints.md),
each summand is zero, using trace injectivity to pass between
pullback and pushout. The cutoff theorem gives injective pushout
for each entry of ρ, so ξ=0.

Consequently every morphism of cones is induced by a commutative
square with vertical maps α:N→N and β:P→P. Indeed its restriction
to P lifts to β by ξ=0, and βπ then factors through ρ. A morphism
vanishing on P is zero since Hom(N[1],Z_ρ)=0, by injectivity
of postcomposition with ρ on End N. The two vertical maps are
diagonal by the semibrick properties. Thus only scalars occur
on a single cone and there is no nonzero morphism at unequal
cross ratios.

If any one cone were pure, using it in the appropriate orientation
in h_d again contradicts the equal-class test against another
ratio. For the shifted case its kernel is in f with absolute
weight less than 4r and so lies in 𝒦. Moreover, writing K_π and
D_π for ordinary kernel and cokernel, one has

    Ext¹(D_π,K_ρ)=0

for every pair of ratios on this family. Any such class yields
a map of cones, by composing their canonical epimorphism and
monomorphism in h_d. Even for a single cone a nonzero map of
this form could not be invertible.

The same argument with rectangular matrices rules out any pure
member of a family of maps between the two lists with nonzero
entries throughout a complete bipartite subgraph having at least
two vertices on each side.
