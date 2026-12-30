# Commutative-corner sum models and anchor cones

Date: 2026-10-17T12:43:42+09:00
Agent: OpenAI coding assistant
Status: proved/agent; not independently audited or owner-checked

Let k be algebraically closed of arbitrary characteristic. Consider

    Lambda=[[B,0],[M,R]],

where B,R are finite-dimensional commutative local k-algebras and M!=0 is
a finite R-B bimodule. Assume E-finiteness; U implies this hypothesis by
the recorded stable-family equivalence. The zero-input case is already
brick-finite and is omitted.

## 1. Central reduction to a cyclic sum model

Quotienting the corner radicals gives an algebra with two simple vertices
and arrow space M/(rad R M+M rad B). If this space had dimension at least
two, the quotient would have an infinite stable Kronecker family. Its
dimension is therefore one. Nakayama's lemma over the commutative local
algebra R tensor_k B shows that M is cyclic as a bimodule. Hence

    M=C=(R tensor_k B)/I

as a bimodule, for an ideal I. In particular C is a commutative local
algebra, with a distinguished bimodule generator 1.

Successively quotient central nilpotent elements until the centre is k.
The centre is local: a central idempotent must be constant on both local
corners, and the nonzero input forces those constants to agree. Thus a
centre larger than k has a nonzero radical. The process terminates by
dimension decrease. It preserves all bricks,
ordinary Hom spaces, their submodules and stability: a central nilpotent
acts as zero on a brick. Thus it preserves brick-finiteness, U and
E-finiteness. These are the central-radical reductions of Claim 7, with
the stability consequence stated explicitly.

The quotients remain triangular with commutative local corners and a
nonzero cyclic input; radical elements cannot kill its one-dimensional
bimodule top. At the endpoint the two corner actions are faithful. Indeed
a nonzero corner annihilator would give a central nilpotent supported at
that corner. We henceforth rename the endpoint B,R,C. They embed as
unital subalgebras B,R subset C. Central diagonal pairs identify exactly
with their intersection, so

    B intersection R=k.

Write b=dim B, r=dim R, h=dim C. Then h>=b+r-1. For the single-copy
projective presentation Q -> P, where P is the source projective and Q
the old projective, Claim 35 gives

    dim End(P)+dim End(Q)-dim Hom(Q,P)=b+r-h>=1.

Consequently

    h=b+r-1,       C=R+B as a vector space.                 (1)

No representation-finiteness or Frobenius condition on the corners was
used. Nor does (1) make the input projective on either side.

## 2. An actual presilting ray

Take d:Q -> P with entry 1 in C. It is monic on the old part because
R embeds in C. A chain endomorphism is a pair b_0 in B, r_0 in R satisfying
b_0=r_0 inside C. Its endomorphism algebra is therefore k. There are no
homotopies, since Hom(P,Q)=0. The group-minus-space dimension is one by
(1), so the linear endomorphism equation has full rank and

    Hom_K(d,d[1])=0.

Thus L=(Q -> P) is an actual indecomposable two-term presilting object
with g-vector (1,-1), not a numerical ray introduced by subdivision.

Its cokernel X has source B and old part C/R, hence dimension (b,b-1).
It is a brick: endomorphisms lift uniquely to its projective presentation,
as Hom(P,Q)=0. It is stable for (b-1,-b). For a proper nonzero source
ideal J subset B, its image in C/R is injective because J intersection R=0,
so a submodule with source J has old dimension at least dim J and weight
at most -dim J. Old-only submodules have negative weight, and the full
source generates the full module. If b=1 this is the ordinary source
simple, with the same assertion interpreted accordingly.

Ordinary duality applied to the opposite construction gives a brick of
dimension (r-1,r), stable for (r,-(r-1)).

## 3. Two explicit cones adjacent to the central ray

One has

    dim Hom_K(P,L)=b,       dim Hom_K(L,Q[1])=r.

Choose bases containing the identity component. The left add(L)-
approximation P -> L^b is obtained from the first Hom basis. Its cone
cancels a projective identity and is two-term with terms Q^b -> P^(b-1).
Call it L_-. The right approximation L^r -> Q[1] similarly gives, after
shifting its cone and cancelling an identity, a two-term object L_+ with
terms Q^(r-1) -> P^r. Their vectors are

    g(L_-)=(b-1,-b),       g(L_+)=(r,-(r-1)).                (2)

For completeness, the approximation triangles prove the needed vanishings.
In P -> L^b -> L_- -> P[1], the approximation gives
Hom(L_-,L[1])=0. Presilting of L and degree bounds give
Hom(L,L_-[1])=0 and then Hom(L_-,L_-[1])=0. The relevant end terms
Hom(L,P[2]) and Hom(L_-,P[2]) vanish by their two-term degrees.
For L_+ -> L^r -> Q[1] -> L_+[1], the right approximation gives
Hom(L,L_+[1])=0; the other two vanishings follow using
Hom(Q,L[1])=Hom(Q,L_+[1])=0.

Hence L direct-sum L_- and L direct-sum L_+ are presilting. Each pair has
two independent g-vectors, with determinant of absolute value one, so its
basic support is two-term silting. The cones generated by these pairs are
contained in actual silting cones and their union contains a neighborhood
of every nonzero point of the ray (1,-1).

In particular, under U, no other mixed-brick stable ray can lie in the
interiors of these two cones, by Claim 65 and the fan intersection property.
For r,b>1 this excludes old/source dimension slopes in

    ((b-1)/b,1) union (1,r/(r-1)).                          (3)

The endpoint cases r=1 or b=1 have the evident coordinate-ray
interpretation. This is an actual cone exclusion, not an inference from
the positivity of a numerical quadratic form.

## 4. Truncated-polynomial corners give a layer tree

Now suppose B=k[y]/(y^b) and R=k[t]/(t^r). Central quotients preserve this
form of the corners. For 1<=i<=b and 1<=j<=r put

    F_ij=dim C/(y^i C+t^j C),       F_0j=F_i0=0,
    D_ij=F_ij-F_(i-1,j)-F_(i,j-1)+F_(i-1,j-1).

Two filtrations on a vector space admit a simultaneous adapted basis.
Applying this to the powers of y and t proves D_ij>=0. Moreover every
partial row sum is nonincreasing with the row index, and every partial
column sum is nonincreasing with the column index: these sums are the
successive Jordan-layer dimensions in C/t^j C and C/y^i C, respectively.
All full row and column sums are positive by faithfulness. Finally (1)
gives

    sum D_ij=r+b-1,       F_ij<=i+j-1.                     (4)

The latter bound follows by projecting the vector-space sum R+B onto the
rectangle quotient.

View D as the incidence multiplicities of a bipartite multigraph, with b
source-layer vertices and r old-layer vertices. It is a connected tree.
Here is the combinatorial consequence of the preceding module facts.

For any component let i,j be its least row and column indices. Its least
row must meet its least column: otherwise the partial column sums through
row i would have a zero at j followed by a positive entry. The zero at
column j in the first i-1 rows forces all their entries in columns >=j to
vanish; dually the first j-1 columns have no entries in rows >=i. Thus the
components occur as consecutive diagonal blocks. The first complete block
has at most its number of vertices minus one edges by (4), and is connected,
so is a tree. It has a leaf on at least one side. Since full degrees on
that side are nonincreasing in their index, every later vertex on that
side has degree at most one. All later components would therefore also be
trees. More than one component would give fewer than r+b-1 total edges,
contrary to (4). This proves connectedness and the tree assertion; in
particular every nonzero D_ij equals one.

For corner multiplicities alpha,beta, set cumulative coordinates

    x_i=sum_(a>=i) alpha_a,       z_j=sum_(c>=j) beta_c.

The cross Hom dimension for the length-i source and length-j old module
is F_ij, by the cyclic-module Hom calculation used in Claim 142. Summing
these dimensions in cumulative coordinates gives exactly

    Q=sum_i x_i^2+sum_j z_j^2-sum_(i,j) D_ij x_i z_j.        (5)

The variables x,z must be nonincreasing and nonnegative when they come
from modules. Equation (5) does not identify module categories or their
automorphism groups with representations of the tree.

If this tree is Dynkin, its form is positive definite and Claim 142 proves
brick-finiteness. If it is affine, its form is positive semidefinite of
corank one, and the rational-null-direction part of Claim 142 proves the
finite-size implication under U. Brick-finiteness then returns to the
original algebra through the central reductions. Consequently an unresolved
U-counterexample in this triangular truncated-corner class must reduce to
a wild layer tree. This does not assert that a wild tree forces brick-infinitude: its
nonpositive strata may consist entirely of nonbricks.

## Canonical implications

Record the cyclic sum normalization and actual anchor cones as a reusable
structural reduction. For truncated-polynomial corners, the layer graph is
a tree, and Dynkin/affine cases satisfy the finite-size implication. The
remaining tasks concern wild layer trees and the relation of their null
directions to actual cones or critical quotients. General noncommutative
corners and nontriangular algebras are not reduced by this argument.
No computation or data output is involved. The full goal remains open.
