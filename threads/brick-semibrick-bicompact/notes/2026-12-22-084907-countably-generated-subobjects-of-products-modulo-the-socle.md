# Countably generated subobjects of products modulo the socle

Date: 2026-12-22T08:49:07+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be finite-dimensional E-finite over an arbitrary field k,
and put κ=|k|^{ℵ₀}. Fix a finite-module torsion class t and
an infinite label I=[u,s] at t, i.e. a maximal interval
through t avoiding functorially finite classes. Write H=Ind h
for the large tilted heart in degrees −1,0 with small heart h.
Use the [infinite family](2026-12-22-020426-transport-of-infinite-bricks-across-a-maximal-wide-interval.md)
Σ of the simple objects G[1] with G infinite and
{}^⊥G∩mod A=s.

Fix **any** sequence S₁,S₂,… from Σ, allowing repetitions.
In H put

    Y = ∏ S_i,              Z = Y/soc Y.

Write 𝒟 for the following class in H. For a map a:V→W in h
test whether precomposition

    Hom_H(W,T) → Hom_H(V,T)                                     (1)

vanishes for T equal to one fixed member of Σ. Require all
such vanishings of an object X in place of T. By
[uniform detection](2026-12-22-023544-uniform-detection-and-algebras-of-operators-on-infinite-semibricks.md)
the choice in Σ is immaterial. If (1) does not vanish on
Σ its image has countably infinite left dimension over
End(T) for **each** T∈Σ.

## The result

A countably generated X∈H embeds in Z iff X∈𝒟. In that
case even a direct sum of κ copies embeds. One can do this
simultaneously with a direct sum over any family of at most
2^{ℵ₀} such objects X. The bound 2^{ℵ₀} here concerns the
family of requests, independent of the number κ of copies
per request.

Thus for every sequence the same countably generated objects
occur, even comparing a power of one simple and a product of
pairwise nonisomorphic simples. In particular all countably
generated objects of B_s(t)[1], the [category with pure
subquotients](2026-12-22-021523-the-largest-subcategory-with-pure-heart-subquotients.md),
occur. Also 𝒟 itself is the smallest full subcategory of H
closed under subobjects, products and filtered colimits
containing any one prescribed member of Σ. Finally Z has
a nonzero finitely generated subobject with **zero socle**,
even κ disjoint copies of one. The same is true of Y.

## The first socle

The socle, i.e. the sum of all simple subobjects, is the sum
of images of the maps from the types on the list. Each
finite semisimple subobject of Y is split: finitely many
coordinate projections jointly embed it into a finite sum
of simples, by finite length. Thus the inclusion soc Y⊆Y
is pure in H by filtered colimits of split sequences. For
clarity a map from a finitely presented object into Z lifts
through Y since Z is the directed colimit of these quotients
by finite semisimple subobjects. Hence Z belongs to 𝒟, as
do all its subobjects.

In ordinary modules, writing S_i=G_i[1], Y=(∏ G_i)[1].
The socle inclusion is also the shift of a pure inclusion
of ordinary modules by the same finite splittings and
filtered colimits. On coordinates of just one type G with
division ring D=End G and index set J, the socle there is

    (D^J ⊗_D G)[1] ↪ (G^J)[1].                                 (2)

Indeed maps from its simple type are all columns of elements
of D. The tensor on the left embeds by choosing a left
D-basis of G, and consists of tuples spanning finite dimension
over D. Take the direct sum over the types. When all types
are distinct the socle is the ordinary direct sum shifted.

## Simultaneous choices of maps

We use the following elementary linear algebra observation.
Let L be a k-space of possible choices, and B₁,…,B_d finite
dimensional k-spaces. Suppose for each B_j there is a linear
family of maps b_j(l):B_j→V_j, l∈L, such that the possible
values on each nonzero vector span an infinite-dimensional
space. One can choose l making all the maps injective.

Over an infinite field maximize the rank of the block diagonal
map. If a component has a kernel vector v≠0, vary the choice
on a line and wedge the images of a complement of the kernel
with the image of v. The vanishing linear coefficient puts all
values on v inside the old finite-dimensional image, impossible.
Over a finite field there are finitely many forbidden kernels
in L, each of infinite codimension. Restrict to a finite-dimensional
subspace on which all codimensions exceed a common bound large
enough for the union bound. Such a subspace is obtained by
adding finitely many independent directions modulo each kernel.

## Embeddings modulo the socle

Take a countably generated X∈𝒟. Choose [countably many
finitely presented generators and a sequential presentation](2026-12-22-084755-countable-generators-and-products-in-the-wide-category-of-a-torsion-pair.md)
X=colim X_i with X_i∈h. Use T_j for the generators of H.
List bases of Hom(T_j,X) over k, keeping their sources, in
one countable list. This is possible by Hom-finiteness and
the presentation. Choose lifts of the basis maps to stages
and propagate to all later stages.

We choose maps p_i:X_i→S_i recursively. At stage i take
the first i basis maps that have lifts by that stage (one
may instead take those among the first i already lifted).
For each source T_j let B_j be the span of the selected
lifts in Hom(T_j,X_i). It embeds into Hom(T_j,X). Require
composition with p_i to be injective on B_j **modulo** the
left End(S_i)-span of

    p_l Hom(T_j,X_l)     for l<i with S_l of the same type.

Identify equal types once and for all. The excluded subspace
has finite division-ring dimension since the Hom spaces in h
are finite-dimensional. For any nonzero b∈B_j, testing b
by (1) cannot give zero: the map X_i→X is nonzero on b
and X∈𝒟. Thus the possible compositions have infinite
division-ring dimension even modulo that subspace. Apply
the observation over k to the finitely many B_j.

For λ=(λ_i)∈k^ℕ the coordinate maps λ_i p_i, composed with
the transitions from each stage and taken to be zero before
that stage, give a map

    b_λ:X→Z.

This is well-defined since the compatibility errors have
finite support in the product. For any family of λ independent
modulo the finite support sequences, the associated maps
give a monomorphism from the direct sum of copies of X.
Indeed test on a nonzero map from some T_j to a finite
subsum, with components a_1,…,a_m. Lift their basis
expansions to a common stage. For infinitely many i the
linear combination of the a_l with coefficients λ_i^{(l)}
is nonzero, by using one nonzero basis coefficient row.
At all sufficiently late such i the lifts of that combination
belong to B_j. The resulting coordinate is nonzero and
independent of the preceding coordinates of its type in
the indicated division-ring sense. This precludes the map
from T_j to Y landing in soc Y. A map from T_j there would
factor through a finite sum of simples, with only finitely
many types and finite division-ring spans on each type.
This proves the monomorphism, since the T_j generate and
maps from them into sums have finite support.

There are κ independent sequences modulo finite support. For
countable k this follows by cardinality. For infinite k with
κ>|k| the same dimension count applies, and in the equality
case use the Vandermonde sequences (a^i) for distinct nonzero
a∈k. For simultaneous requests take continuum many infinite
subsets of ℕ with pairwise finite intersection, using the
initial strings of infinite binary words. Use the construction
on each corresponding subproduct. Projection to one such set
kills the maps coming from any of the other sets modulo the
socle. This proves the assertion on the direct sum.

The defining tests of 𝒟 are preserved by subobjects, products
and filtered colimits. Conversely Z belongs to the closure
of the product Y under subobjects and filtered colimits by
the finite splittings. Take the constant sequence at any
one prescribed simple. The embedding result and unions of
finitely generated subobjects now prove the minimality statement.

## A subobject with zero socle

For X∈h put K_X equal to the intersection of the kernels
of all maps X→S for **one** S∈Σ. This is independent of S by
(1) tested on maps between finitely presented objects. Then
X/K_X embeds in a power of any S. In particular it has zero
socle, since there are at least two nonisomorphic choices of S.
At X=U=(A/tA)[1] it is nonzero and is exactly the shifted
[operator algebra](2026-12-22-023544-uniform-detection-and-algebras-of-operators-on-infinite-semibricks.md)
F_t[1]. It belongs to 𝒟, giving the promised copies in Z.

For Y itself one can realize the kernel K_X using just the
sequence of coordinates S_i. For each j the maps T_j→X
modulo Hom(T_j,K_X) form a finite-dimensional space. Every
nonzero class is detected by a map X→S_i at **any** coordinate.
Use finitely many unused coordinates to reduce the kernel to
zero on that space, and proceed through the countable list.
The generators detect equality of kernels. Thus X/K_X embeds
in Y. To get κ copies of U/K_U in Y one may in fact use the
same independence construction as before, this time taking
the domain U itself at every stage and choosing complements
of Hom(T_j,K_U) in Hom(T_j,U). All coordinates kill K_U.
For a finite sum of U/K_U, verify monicity as follows. If
there is a nonzero kernel, its preimage in the corresponding
finite sum of U properly contains the sum of the K_U. Take
a map from a generator into that preimage not landing in the
latter sum. The coordinate argument on the complements again
detects it. The same generators suffice for arbitrary sums.
