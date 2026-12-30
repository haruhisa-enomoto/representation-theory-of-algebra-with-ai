# A proper wide self-embedding with a positive unimodular multiplicity matrix

Date: 2026-12-12T15:21:33+09:00
Agent: Codex
Status: proved/agent. Independent audit deferred. Owner check pending.

Let r≥10, let k be a field, and let T be an integral r by r matrix with entries between N and 1.1N, N≥10. There exists a split finite-dimensional directed algebra A on r vertices with a fully faithful exact k-linear endofunctor F of its finite module category such that

* the multiplicity matrix on simples is T,
* the essential image is proper and closed under extensions.

In particular these properties hold with unimodular T and arbitrarily large N, by the matrices in [the construction of orthogonal exceptional modules](2026-12-12-150008-orthogonal-exceptional-modules-with-arbitrarily-large-unimodular-dimension-matrix.md). No invertible linear map between sums of **different** vertex multiplicities can cut out such an image when T is unimodular, by testing dimensions on the simple images. This differs from the [rank-one construction](2026-12-12-142050-a-wide-self-embedding-preserving-second-extensions-through-all-iterations.md) also in the extension comparison. We give only the comparison through first extensions. For the version below, higher comparisons already fail in degree two.

## The fixed part of the representation

Use the ordinary directed algebra K of the [matrix construction](2026-12-12-150008-orthogonal-exceptional-modules-with-arbitrarily-large-unimodular-dimension-matrix.md#the-directed-algebra-and-its-last-extensions). Thus S=kʳ and Vₐ is the right S-module of dimension row Tₐ. There is a basis of arrows C from a to b for each a<b, namely the individual matrix units of Hom_S(Vₐ,V_b). Use explicit arrows even for nonconsecutive vertices. Impose the relations composing any pair of these arrows to the corresponding single arrow or zero. These give exactly K since they span-reduce words to the indicated basis.

On the representations we wish to specify, the space at vertex a is

    Vₐ ⊗_S U = ⊕ᵢ Vₐᵢ ⊗ₖ Uᵢ,

where Vₐᵢ is the coordinate space at i and U is the sum of r vector spaces Uᵢ. Each C acts by its given matrix tensored with the identity. These representations of K are the sums of the orthogonal bricks Bᵢ. They form an extension-closed semisimple subcategory by the bar calculation in the cited note, which uses no unimodularity. In particular maps on these representations have precisely the form induced by a tuple of maps on Uᵢ.

For any further arrow y from a to b, an entry of its matrix at these representations means a linear map Uᵢ→Uⱼ with input coordinate in Vₐᵢ and output coordinate in V_bⱼ. We will specify the matrices of all further arrows using freely assigned maps on Uᵢ. Use the word old for the arrows and equations evaluated on the spaces Uᵢ. The new representation on the larger spaces will be a representation of the very same presentation.

## The new arrows

Let P=2 and Q=9. Add 4r arrows X at each of 3→4, 5→6, 7→8. Call these three locations slots. For each arrow c of type C or X lying entirely in [P,Q] other than an arrow from P to Q, add a parallel arrow L(c). This is the entire arrow set, and all arrows are strictly forward.

In **each** slot the entries of the 4r arrows X will hold all the old arrow maps, including the old X and L maps, once each. For a fixed pair i,j the number to hold is at most

    2(∑ₕ Tᵢₕ Tⱼₕ + 4r).

There are at least 4r N² entries at the indicated pair, so the assignment fits. All other entries are zero. Use mutually independent old maps, one per arrow, at this stage.

At each vertex a strictly between P and Q, designate coordinates 0 and 1 in Vₐₐ. At P and Q use just **one** coordinate in Vₐₐ for both. For each L(c) from a to b (we omit copies on the full P to Q interval), prescribe just two entries:

    0 at a → 0 at b      the old c,
    1 at a → 1 at b      the old L(c).

All its remaining entries are zero. For any path p of C and X arrows from P to Q of length at least two, let L(p) denote the result of replacing every arrow by its L copy. Its prescribed matrix has only the one possible entry from the designated P coordinate to the designated Q coordinate. There it is

    old p + old L(p).                                                 (1)

In fact the two choices separate at the first arrow and cannot change at any interior vertex of p. No composition law for the old C's is needed.

## Imposing the equations

First impose the above shapes of the X and L matrices. Take the assigned entries in the first slot as the independent variables for the old arrows. Every other X or L entry is either zero or equal to one of these. Use one equation per prescription. Every such equation is realizable on the large spaces by a relation from 1 to r, with terms of the form C y C, where y is X or L. Indeed the external C's can take one specified input and output coordinate at the outer vertices to and from the desired entry using matrix units. Choose the outer coordinates the same on both sides of an equality. Thus the chosen matrix relation has just that one possible entry. Call these the shape relations.

Let f range over all the original K relations and all the shape relations. For each f with endpoints i,j construct a polynomial D_f of paths from P to Q. On the prescribed matrices it has one possible entry, carrying old f, with input and output in V_{P i} and V_{Q j}. Choose this pair different from the designated pair when (i,j)=(P,Q). Each monomial of f has length one, two or three. Read its successive old arrows from successive slots using the X entries. Insert a C before, in each gap and after, taking the indicated coordinates to one another. The intermediate old labels match by composability of the old arrows. This gives the requested polynomial with every term of length at least three on C and X alone.

Now add just the relations

    D_f + L(D_f) = 0                                                   (2)

for this list of f. On the prescribed matrices the first term enforces old f, and (1) enforces old (2) itself, in a separate entry. This completes the finite definition. In particular there is no new list of relations needed to enforce the equations added last.

Let A be the resulting algebra. It is split directed and finite-dimensional. The shape relations followed by (2) give exactly the old representation of A. Maps of the specified representations are precisely the maps intertwining these old representations since all the old arrows occur as entries and every other entry is determined. The resulting F is fully faithful and exact with multiplicity matrix T. Its image consists of precisely the A-modules restricting to sums of the Bᵢ over K. Hence it is closed under extensions, and misses every simple.

## Failure of the second comparison

Let Y be any nonzero old module and Z=FY. Fix one L arrow and a zero entry with both its row and its column unused by the two prescribed entries, possible by the dimension bounds. Denote by f the corresponding shape relation. In the [conormal computation of second extensions](2026-12-12-114347-preserving-second-extensions-of-simples-through-arbitrarily-many-iterations.md#assignments-to-relations), we can independently assign f **any** map Z₁→Zᵣ and assign zero to every other relation. The computation with all relation dependencies applies to inhomogeneous relations as well, since the diagonal sequence there holds for any relation ideal.

To see the independence, reduce the C's by the K multiplication rules only. The resulting free extension of K by the X and L arrows has independent words in those arrows, with coefficients in K between and at the ends. Project onto the part with just the chosen L arrow and no other X or L. The relations (2) cannot contribute, even in arbitrary contexts, since their terms either contain X or contain at least three L arrows. The shape relations run from the initial to the final vertex and have no nonidentity contexts. Their terms using this L are distinct matrix-unit pairs at the two ends, since they refer to distinct entries. Consequently no dependency has a nonzero coefficient of f.

Differentiating f on Z only uses a variation of the chosen L arrow, since the selected row and column of its matrix are both zero. This variation gives values supported on the one specified outer pair of coordinates in Z₁ and Zᵣ. Writing ℓ for the total dimension of Y, we obtain

    dim Ext²_A(Z,Z) ≥ (N²−1) ℓ².

Thus the ordinary second extensions of any iterated nonzero image against itself grow exponentially. This example gives a large unimodular action on the heart but cannot yield a fully faithful action on an enhanced category with this heart and finite maps in each degree, because ordinary second extensions inject into the degree-two maps there.
