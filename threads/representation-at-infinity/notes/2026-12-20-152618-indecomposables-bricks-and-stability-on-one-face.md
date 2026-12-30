# Indecomposables, bricks and stability on one face

Date: 2026-12-20T15:26:18+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Work over algebraically closed k in arbitrary characteristic. Use
[the face theorem and its notation](./2026-12-20-152504-full-exact-embeddings-and-the-size-of-endomorphism-rings.md).
For a finite-dimensional k-algebra A write ∂₍br₎(A) for limits of
finite bricks escaping every finite list, and ∂₍θ₎(A) for such limits
of θ-stable modules. As in the [stable-ray construction](./2026-12-20-150052-universality-on-one-stable-ray.md),
stable means weight zero and strictly negative weight on each
nonzero proper submodule. For semistability allow equality.

**Theorem.** Let Q be a finite connected acyclic wild quiver. There
are a single vector d of negative Euler square and a single weight θ
such that for every finite-dimensional k-algebra A there is a fully
faithful exact k-linear functor L into mod kQ with the following
properties. Its dimension vector on X is r|X|d for some fixed r≥1.
The profiles of its images give a closed exposed face j(C(A)) of
C(kQ), affinely isomorphic to C(A), with equivalent categories of
tests point by point. Within this face,

    j(C(A)) ∩ ∂(kQ)       = j(B(A)),
    j(C(A)) ∩ ∂₍br₎(kQ)   = j(Z(A)),
    j(C(A)) ∩ ∂₍θ₎(kQ)    = ∅.

Here B(A) is the whole closed convex hull of the indecomposable
boundary, and Z(A) is the set approximable by X with
dim End_A(X)/|X|²→0. All points of the first two intersections
can be approached using θ-semistable indecomposables, respectively
θ-semistable bricks, of dimensions nd with n→∞. Thus j(B(A)) is
itself an exposed face relative to B(kQ) when nonempty.

The stable-ray embedding of C(A) from the earlier note is a
*different* embedding. In particular the difference between the
two pictures persists when the weight and the dimension ray are
identical.

## 1. The empty slots

Start with the three-arrow Kronecker quiver and d=(1,1),
θ=(1,−1). Use r copies of the space of X at both vertices and
arrows (1,T,B) with T the upper block shift and B the single
bottom row (1,R₂,…,R_{r−1},0). Store generators of A acting on X
and reserve three zero slots. This is a fully faithful exact
functor. Indeed the two operators generate the matrix units and
the stored operators in a corner, by [the polynomial calculation](./2026-12-20-150052-universality-on-one-stable-ray.md#1-storing-arbitrary-matrices-in-two).
With extra operators placed in the slots, its endomorphism ring
becomes exactly the commutant of these operators in End_A(X).
All these representations are semistable because of the identity
arrow. The original images of simple A-modules are stable, since
a subrepresentation of equal dimensions gives an invariant
subspace for all matrix units and the A-action.

For general Q follow this by the fully faithful exact functor
in [§4 of the same construction](./2026-12-20-150052-universality-on-one-stable-ray.md#4-passage-to-every-wild-quiver).
Its subobject estimate carries semistability as well as stability
for these inputs. It sends balanced vectors (m,m) to md and the
new weight and ray depend only on Q. Write L for the composite.
A total rank change o(|X|) in the slots has no effect on limiting
profiles. Before passage to Q this follows by bounding the rank
change in the intertwining equations for each fixed test, and
afterwards it follows by the left adjoint and constant scaling.

The face and quotient assertions follow from the face theorem.
So do both inclusions from left to right in the first two lines.
For the last line, a stable Y outside the finite list of images
of simples has no maps to any LX, by a composition series and
the fact that distinct stable objects of the same weight are
Hom-orthogonal. In particular the unit Y→LGY is zero, where G is
left adjoint to L. The normalized defect test for this face is
at least one there. No escaping net of stable modules approaches
the face.

## 2. Making a brick

Take X with e=dim End_A(X) small compared with |X|². By (1) of
the face note there are vector spaces U⊂X and K⊂X with
dim U+codim K≤2⌈√e⌉ such that an endomorphism killing U with
image in K is zero. Choose a vector-space decomposition X=V⊕W
with U⊂V, W⊂K, dim V≤dim U+codim K. To do this, extend the
image of U to a basis modulo K and add lifts of the extra basis
elements to U. Then take a complement in K of the intersection
with V.

In the slots put the projection to V and two operators on V
generating its full matrix algebra, extended by zero on W.
For example use a single upper Jordan block and the bottom left
matrix unit. An endomorphism preserving all three operators is
block diagonal and scalar on V. After subtracting that scalar it
kills U and has image in K, so is zero. The resulting module is
a brick. The total rank cost is at most 6⌈√e⌉. When e/|X|²→0
the sizes go to infinity and this cost is negligible. This proves
the reverse inclusion in the second line.

## 3. Making an indecomposable

Here End_A(X) may be large. We will only exclude nontrivial
idempotents. Call a finite list of pairwise nonisomorphic
indecomposables X_j suitable for the following construction if
each X_j contains a vector v_j outside

    Σ_i Σ_{f ∈ rad(X_i,X_j)} im f.                                 (1)

The radical between indecomposables consists of nonisomorphisms.
Every singleton is suitable by nilpotence of the endomorphism
radical.

Among arbitrarily many pairwise nonisomorphic indecomposables
of bounded dimension one can find arbitrarily large suitable lists.
Here is the short Harada–Sai argument. For indecomposables of
dimension at most b, any composition of 2^s−1 nonisomorphisms
has rank at most b−s for 0≤s≤b. In the inductive step split off
the middle arrow. If the full rank were the preceding bound p>0,
both halves would have rank p and the middle arrow followed by
the second half would identify the image of the first half
isomorphically with the image of the second. The first image
would be a nonzero summand of the source of the middle arrow
and its image under that arrow a summand of the target. By
indecomposability the middle arrow would be invertible.

From a finite collection remove in one round all objects on which
(1), formed using the current collection, is proper. After s
rounds each remaining object is spanned by images of composites
of s radical maps in the original collection, by substitution.
Thus at most 2^b rounds suffice. Each removed group is suitable,
and so is each of its sublists. This proves the assertion.

Now take X to be a direct sum grouped into g suitable lists.
Isoclasses may repeat across lists. For each list take the
vector with components v_j there and zero elsewhere. Let V be
the span of these g vectors. Use the same three slots as in §2
for V and any complement, at total rank cost at most 3g.

An idempotent in the new endomorphism ring acts on V by zero or
one. Replacing it by its complement if necessary, write it as
an idempotent p killing V. For any entry p_{ij} between isomorphic
summands, use the vector for the list containing j. Its i-th
output component is zero. If p_{ij} were an isomorphism, applying
its inverse would express v_j as a sum of images of nonisomorphisms
from the other members of that list, contrary to (1). Thus every
entry of p is radical. These matrices form the radical of End_A(X)
by Krull–Schmidt, so p=0. This proves indecomposability.

## 4. Arranging the lists

It remains to realize every point of B(A) with g/|X|→0. Work in
any convex basic neighborhood and first approximate by a finite
convex combination of points of ∂(A). Give each point a smaller
basic neighborhood so that sufficiently close proportions of
these approximations remain in the original neighborhood.

Fix an arbitrarily large integer b. In each smaller neighborhood,
either there is an indecomposable of dimension at least b or
there are infinitely many distinct indecomposables of one common
dimension below b. This uses escape of the corresponding boundary
point. In the first case use a singleton. In the second take a
suitable list of total dimension at least b, possible by §3.
The direct sum in each list still approximates the point by
convexity. Repeat the lists with multiplicities giving the desired
dimension proportions to arbitrary precision, making |X| as large
as desired. Then g/|X|≤1/b. Apply §3 and let b grow while shrinking
neighborhoods. This proves the remaining inclusion, including the
case of limits carried by bounded-dimensional families.

For example a local representation-infinite A has nonempty B(A)
and Z(A)=∅. Its unique simple is a quotient and a submodule with
multiplicities at least |X|/dim A over our field, by the projective
cover and injective envelope. Maps from the top to the socle give
a uniform positive lower bound for e_A. One can take the local
radical-square-zero algebra on two loops, with the two maps from
top to socle (1,λ) yielding infinitely many indecomposables.
In contrast a two-arrow Kronecker input has its unique boundary
point in Z(A) by the growing preprojectives. Thus already the
same ambient ray has faces which prohibit brick limits and faces
which allow brick limits while prohibiting stable limits.
