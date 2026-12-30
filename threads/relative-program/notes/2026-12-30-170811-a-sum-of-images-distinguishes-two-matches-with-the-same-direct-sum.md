# The sum of the two ends can forget the match

Date: 2026-12-30T17:08:11+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

## 1. A small ambiguity in infinite type at a finite count

Work over any field. Take the quiver with four arrows pointing
from the four leaves into a common sink. At size six there are
exactly **179 quotient-closed families and 179 submodule-closed
families**. Each match is given by one hereditary category, with
the convention that a split category gives a loop.

Let I,P denote the injectives and projectives. Write R_S for the
module with a copy of the field on the central sink and on the
leaves in S, with identity maps on its support. Use 12 for {1,2}
and 34 for {3,4}. Here are two of the matches.

    add(I,R₁₂)  →  add(P,R₃₄),
    add(I,R₃₄)  →  add(P,R₁₂).

**Even the ordinary direct sum of the two basic generators, with
multiplicities retained, is the same in these two examples.**
The four families are distinct. Also the two orbits of the
[operations s and q](2026-12-30-151554-two-approximation-operations-and-their-finite-orbits.md) consist of
just the two ends in each case. Thus adding up all the objects
of that orbit has the same ambiguity. The construction below
distinguishes the two matches simply by specifying a sum of
images. It begins with neither closed family.

Even the intersection of the two object ideals tells them
apart. Take the natural surjection from the sum of the leaf
projectives at 1 and 2 to R₁₂. It factors through both ends
of the first pair. It cannot factor through the quotient-closed
end of the second pair, since then R₁₂ would have to belong to
that family. In these two examples the common summands of the
ends give no information at all. There are none in either pair.

Choosing just one vertex of each component can also break
symmetry. For 1→2 the component of the injectives has exactly
the two vertices omitting the two different simples, by the
[single omission theorem](2026-12-30-163321-omitting-one-indecomposable-gives-the-auslander-reiten-chains.md).
Vector space duality followed by relabelling interchanges them.
Hence there is no choice of a vertex in each matched component
invariant under equivalences and passage to the opposite.

For infinite k the category has infinite representation type.
Take four distinct lines in a two-dimensional space as the leaf
inclusions. An endomorphism preserving the first three lines
is scalar, so these modules are indecomposable and the fourth
line gives infinitely many distinct isomorphism classes with the
first three fixed. The calculation of 179 is independent of
this observation.

## 2. Begin with a sum of images

Allow any finite set L of leaves. For a representation V write
fᵢ:Vᵢ→V₀ for its arrows to the central sink 0. Choose a nonempty
subset K of L and take the ordinary subspace

    H_K(V) = ∑_{i∈K} im fᵢ  ⊆  V₀.

Retain the short exact sequences of representations on which
H_K gives an exact sequence of vector spaces. One can make
several such choices at once. This instruction determines both
sides of the corresponding hereditary arrow when the families
below are closed.

Let S=L∖K. Beside R_S use the module C_K with a copy of k on
each leaf in K, zero on the other leaves, central space

    kᴷ / k(∑_{i∈K} eᵢ)

and arrows induced by the coordinate vectors eᵢ. For a singleton
this is the leaf simple. For a pair it is R_K up to a sign change.
Each C_K is indecomposable, since preservation of the one
relation forces all the leaf scalars to agree, and the images
span the central space.

The two elementary identities are

    Hom(V,R_S) = D(V₀ / H_K(V)),
    Hom(C_K,V) = ker( ⨁_{i∈K} Vᵢ → V₀ ).

The first follows by writing the functional at the centre. The
second specifies one relation among the leaf images. On a short
exact sequence, exactness of H_K is equivalent to exactness
of either of these two expressions, by the short exact sequences
defining the quotient and kernel.

Thus for a collection 𝒦 of nonempty subsets the tests are
simultaneously the injective and projective tests for

    T = add(I, R_{L∖K} for K in 𝒦),
    U = add(P, C_K     for K in 𝒦).                              (1)

If T is quotient-closed and U submodule-closed these tests give
a hereditary arrow T→U. Indeed take an embedding into T and
append a left T-approximation. The cokernel lies in T, and the
projective test follows from the injective test. Dually take a
surjection from U and append a right U-approximation. This is
exactly the [boundary criterion](2026-12-30-161238-a-hereditary-category-is-determined-by-its-two-boundaries.md).
The hereditary category has every representation as an object.
In particular s(T)=U and q(U)=T, since U gives enough projectives
for the retained sequences and T enough injectives.

## 3. All choices with just one or two additional types

For a family marking all arrows and vertices of the star, count
the number of types in addition to the |L|+1 injectives on the
quotient side or the |L|+1 projectives on the submodule side.
Suppose this number is zero, one or two.

**Classification.** The common parameters are the collections
𝒦 of that cardinality consisting of nonempty subsets of L.
For two subsets require that they be nested or disjoint.
The bijections are precisely (1).

A quotient-closed family marking everything contains the
injectives. Each leaf simple is a quotient, and the injective
at the centre is R_L. To get a surjection onto R_L take a
separate summand witnessing each marked arrow and a functional
on the central direct sum nonzero on each of these images.
The dual assertion follows by choosing one vector at each marked
leaf whose arrow image is nonzero. It embeds the corresponding
projective. A nonzero central space gives the central simple.

**Quotients.** In an indecomposable other than a leaf simple,
the arrows are injective since their kernels split off. Identify
the leaf spaces with subspaces of the centre. If they are totally
ordered, a basis respecting the flag splits the object into
thin representations R_S. Otherwise there are two incomparable
subspaces. A functional killing the first but nonzero on the
second gives a quotient R_S with S proper. Interchanging them
gives a different proper S. Thus any indecomposable that is
neither injective nor a thin R_S forces at least three additional
types counting itself.

Two thin types R_S and R_{S'} force R_{S∪S'} by summing the
central coordinates. Conversely there are no other forced
types besides the injectives. To see this first remove the
image of any injective summand in a quotient. That image is
injective, hence splits off, since the ambient path algebra is
hereditary. In a quotient of powers of the two thin modules,
let W,W' be the images of the two central spaces. They span
the target centre. The image of a leaf is zero, W, W' or
W+W' according to membership in the two sets. Split off the
leaf kernels and choose a basis respecting both W and W'.
The resulting thin summands have precisely the possible
supports S, S' and S∪S'. This also proves the one-type case.
For two distinct proper sets the condition is therefore that
they be nested or have union L, as stated after taking
complements.

**Submodules.** For a representation V write

    Z = ker( ⨁_{i∈L} Vᵢ → V₀ ).

Up to splitting off projectives, V is determined by Z inside
the sum of the leaf spaces. Indeed a complement to the span
of the leaf images splits off copies of the central simple.
At each leaf take a complement to the projection of Z. The
images of these complements are independent of one another and
of the remaining representation because all relations lie in
the projected spaces. They split off leaf projectives.

If K is a minimal support of a nonzero vector z∈Z, V contains
C_K as a submodule. Use the lines of its nonzero coordinates.
Any second independent relation on them would yield a nonzero
one of smaller support by cancellation at a leaf. If there are
two minimal supports this gives two distinct such submodules.
If there is a unique minimal support, projection of Z to any
one of its leaves is injective. So even for a nonminimal
support the lines of a vector of Z have just one relation,
by this injectivity. Finally if all nonzero vectors have the
same support K, all its projections there are injective and
a basis of Z gives a sum of copies of C_K up to projectives.
Thus a nonprojective indecomposable outside the displayed
list of C_K's would again force at least three additional types.

If K,K' intersect but neither contains the other, then
C_{K∪K'} embeds in C_K⊕C_{K'}. Use both coordinate inclusions
on common leaves and just one elsewhere. A relation must be
constant on K and on K', hence on their union. This gives
the required injection at the centre. If the sets are disjoint,
a submodule of sums of these two modules and projectives has a
space of relations which separates as a direct sum over the
two sets. Indeed it is the intersection of the original space
of relations with the sum of the chosen leaf subspaces. In
the nested case K⊂K', the original space of relations is
Z_K⊕Z_{K'}, the two multiplicity spaces. Its projections to
leaves of K are injective. On leaves of K'∖K their common kernel
is Z_K. In the submodule take a basis of its relations adapted
to the intersection with Z_K. The projected bases give copies
of C_K and C_{K'} up to projectives, by the splitting argument
above. The same reasoning works for a single set. This completes
the proof of the classification. ∎

## 4. Counting in the four-leaf star

Mark the vertices and arrows used by at least one member.
Closing a family inside this marked subquiver is equivalent to
closing it in the original category, since submodules and
quotients preserve each imposed zero. Every marked isolated
vertex supplies just its simple. The centre must be present
at size six.

Let r be the number of marked arrows, l the number of additional
marked isolated leaves. On the active star with r leaves the
number of additional types required in §3 is

    e = 6 − l − (r+1) = 5 − r − l.

For e=1 there are 2ʳ−1 choices. For r=3 and e=2 there are
18 choices. Among the 21 pairs of nonempty subsets, precisely
the three pairs of distinct two-element subsets are excluded.
For r=2 there are just three nonprojective types and three
noninjective types. Indeed two subspaces of the centre always
admit a common adapted basis, so this star has just six types
in total. Thus for r=2 we can also include e=3, when the whole
star is forced. For r=1 the analogous total is three types.

Here is the contribution, including the choices of the r active
and l isolated leaves. The middle column gives the counts for
fixed markings in the stated order of l.

    r       possible l      choices per marking      contribution
    1          3                    1                    4
    2        0,1,2                1,3,3                 60
    3         0,1                  18,7                100
    4          0                   15                   15

Their sum is 179. In the full category on any marked subquiver
all the sequences used in §2 remain short exact sequences in
the original category. Thus the same arrows apply there.
Whole subquivers and isolated vertices use split structures.
In particular these are the matches in the original graph.

## Canonical implications

A neutral sum-of-images test gives all the matches with at
most two extra types in any marked star. The four-leaf example
shows that replacing an orbit by the direct sum of its generators
can lose the match even with finite counts and ordinary modules.
