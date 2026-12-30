# Brick-directed quotients of two consecutive Kronecker quivers

Date: 2026-09-10T22:53:57+09:00
Agent: /root
Status: proved/agent; the general geometric questions remain open

## Scope and classification

Let k be algebraically closed, in arbitrary characteristic. Let Q have
vertices 1,2,3, arrows a,b:1->2 and c,d:2->3, and no other arrows.
Every admissible ideal is a linear subspace R of the four-dimensional
space spanned by the length-two paths. We write paths in traversal
order: ac means first a, then c. Modules below are right modules,
with arrow maps acting on row vectors. Put A=kQ/(R).

**Theorem.** A is brick-directed if and only if, after independent
changes of basis in its two arrow spaces, it is one of

    A_0 = kQ/(ac,ad,bc,bd),
    A_1 = kQ/(ad,bc,ac-bd).

These algebras have dimensions 7 and 8 respectively. Every brick of
A_0 is supported on one of its two Kronecker subquivers. The bricks
of A_1 are these same bricks, together with its projective-injective
brick P at vertex 1, of dimension vector (1,2,1).

Both algebras have at most one brick component at each dimension
vector. Consequently they satisfy both geometric questions in the
[preceding source comparison](2026-09-10-224353-brick-components-and-maximal-semistability-regions.md)
over algebraically closed fields. Passing to opposite algebras
reverses the three vertices and transposes the pairing, preserving
the two cases. Thus the same classification and geometric conclusions
hold for left modules.

The explicit excluded quotient and the descriptions of the two
positive cases below work over every field. Algebraic closedness
is used to find a singular matrix in every matrix pencil and for
the geometric component statements.

## A fixed quotient with a brick cycle

Consider

    D = kQ/(ad,bc,bd).

It has the following four bricks. An omitted action is zero; S has
dimension vector (0,1,0).

| Module | Dimension vector | a | b | c | d |
|---|---|---|---|---|---|
| B | (1,1,1) | 1 | 0 | 1 | 0 |
| E | (1,2,1) | (1,0) | (0,1) | (1,0)^t | (0,0)^t |
| F | (1,2,1) | (1,0) | (0,0) | (1,0)^t | (0,1)^t |

All listed matrices satisfy the relations. The endomorphisms of B
are scalar because its two nonzero arrow maps identify all three
one-dimensional spaces. For E, the two incoming row vectors are a
basis, forcing the middle endomorphism to be the same scalar as at
vertex 1; c then forces the scalar at vertex 3. For F the two
outgoing columns give the dual argument. S is simple. Thus all four
endomorphism rings are k, over every field.

There are exact sequences

    0 -> S -> E -> B -> 0,
    0 -> B -> F -> S -> 0.

The first inclusion uses the second middle coordinate, and its
projection keeps the first middle coordinate and is the identity
at vertices 1 and 3. The second inclusion keeps the first middle
coordinate and is the identity at vertices 1 and 3; its projection
keeps the second middle coordinate. These maps are visibly compatible
with every arrow and yield the brick cycle

    S -> E -> B -> F -> S.

All four maps are nonzero and noninvertible. Their composite may
vanish, as permitted in the definition of a brick cycle. Hence any
algebra having D as a quotient is not brick-directed.

## Every other relation space has this quotient

Identify the dual of the length-two path space with 2-by-2 matrices
by assigning a functional its four values on ac,ad,bc,bd. Let
V=R^perp. A nonzero rank-one matrix in V can be changed, by bases
in the arrow spaces, to the functional taking value 1 on ac and
zero on the other three paths. Then

    R is contained in span(ad,bc,bd),

so A has D as a quotient. Equivalently, such a functional gives a
thin brick of dimension (1,1,1), and the preceding quotient supplies
the cycle forced by that brick.

If dim V>=2, choose a two-dimensional subspace. Its determinant is
a homogeneous quadratic polynomial in two variables. Over an
algebraically closed field it has a projective zero, including when
the polynomial vanishes identically. Linear independence ensures
that the corresponding matrix is nonzero, hence rank one. This
argument also works in characteristic two.

Thus a brick-directed A must have V=0 or V a one-dimensional space
spanned by an invertible matrix. The first case is A_0. In the
second, basis changes make that matrix the identity, giving A_1.
It remains to verify that both cases really are brick-directed.

## Modules and morphisms in the positive cases

For an A_0-module M, write I for the sum of the two incoming images
at vertex 2 and K for the intersection of the two outgoing kernels.
The relations give I subset K. Choose vector-space complements

    K = I direct_sum H,    M_2 = K direct_sum L.

This decomposes M into a module supported on {1,2}, a sum of copies
of S at the middle vertex, and a module supported on {2,3}. Therefore
every indecomposable, and hence every brick, is supported on one
Kronecker subquiver.

For A_1 put p=ac=bd. The projective P=e_1 A_1 has basis e_1,a,b,p,
dimension vector (1,2,1), and arrow matrices

    a=(1,0), b=(0,1), c=(1,0)^t, d=(0,1)^t.

Its socle is the essential simple S_3. Multiplication from the two
arrow spaces to kp is a perfect pairing. Equivalently, direct
calculation of the dual basis identifies P with D(A_1 e_3), so P
is injective as well as projective. Its endomorphism ring is k.

If an indecomposable M has Mp nonzero, choose m in M_1 with mp
nonzero. The map P->M sending e_1 to m is nonzero on the essential
simple socle of P, hence injective. Injectivity of P splits this
inclusion, so M is P. All other indecomposables are annihilated by
p and therefore belong to mod A_0. This proves the brick description.

Partition the edge bricks into L, the {2,3}-bricks other than S,
and U, the {1,2}-bricks other than S. Every U is generated at vertex
1: otherwise the projective simple at the sink of that Kronecker
quiver splits off. Consequently Hom(U,L)=0. Also Hom(U,S)=0 and
Hom(S,L)=0. Thus cross-edge maps can only move in the order

    L -> {S} -> U.

For A_1, Hom(P,L)=0 because P is generated at vertex 1, while
Hom(U,P)=0 because the two outgoing maps of P have zero common
kernel. Both Hom(P,S) and Hom(S,P) vanish. Thus P can be inserted
beside S in the middle of this order, with no maps between them.

The Kronecker algebra is brick-directed: its preprojective, regular
brick, and preinjective parts are ordered by Hom, and distinct
regular bricks are Hom-orthogonal. This standard fact is also proved
in AIMP, arXiv:2506.13602v2, source lines 1025–1037. No cycle can
occur inside either edge class or across the displayed order.
Both A_0 and A_1 are therefore brick-directed.

## Brick components and the search consequence

If a dimension vector is supported on either edge, its entire module
variety is the corresponding Kronecker representation variety, an
affine space and hence irreducible. No other dimension vector has
a brick for A_0. For A_1 the only additional dimension vector is
(1,2,1), and its only brick is P. The open brick locus there is one
orbit, so exactly one irreducible component contains a brick.

This proves component uniqueness. The common semistability-region
assertion follows from the preceding note's generic-component lemma.
It is a positive classification of this entire relation family, not
a resolution of either question for arbitrary brick-directed algebras.

In particular, trying to obtain two thin brick components by varying
the quadratic relations on two consecutive Kronecker quivers cannot
give a counterexample: every thin brick already forces the explicit
cycle above. The next counterexample search needs a different quiver
or dimension pattern.

## Verification and canonical implications

The QPA Python binding checked the quotient dimensions, all four
endomorphism dimensions and cycle Hom spaces, and P's identification
with the injective at 3, over Q and GF(2). See the
[computation summary](../../../results/brick-conjectures/double-kronecker-relations.md).
Those checks support the displayed examples; the uniform classification
is the symbolic proof above, not a finite computation or an exhaustive
module census. The algebraic proof is not yet owner-checked.

Record the classification as a reusable claim and close this
counterexample family. The full campaign goal remains active and
unresolved. No new numbered target or resolution is counted.
