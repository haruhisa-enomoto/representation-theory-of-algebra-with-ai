# A nonnilpotent linear form excludes bicompact augmentation labels

Date: 2026-09-08T21:48:59+09:00
Agent: codex
Status: proved/agent

## Theorem and campaign consequence

Let k be algebraically closed and let

    S=T_k(V)/(L),       L subset V tensor V,

be a connected quadratic algebra, with 1<=d=dim V<infinity.
Suppose S has an element a in S_1 that is not nilpotent. Let
R=S[e], with e central and all generators in degree one. Define
A by the quiver 1->2->3 with arrows e,x_1,...,x_d at both
stages, and relations

    e_2 x_(i,1)=x_(i,2) e_1,
    the quadratic relations L on the x-arrows.

Equivalently A is the three-degree Beilinson truncation of R.
Let B have k at each vertex, identity e-arrows, and zero x-arrows.
Then B is neither a canonical lower nor a canonical upper label
of any bicompact torsion class in mod A.

In particular this applies to the 21-dimensional Sklyanin encoding
of Claim 108. Its one-simple open wide category still fails both
approximation properties, but its unique brick cannot occur on
either canonical boundary of a bicompact pair. Every completion
retaining that brick is excluded, including sincere additional
labels of arbitrary dimensions and arbitrary C-restrictions.

This closes the proposed Sklyanin construction for an Asai
counterexample. It does not prove Asai's conjecture for every
bicompact class of this A, or resolve any of the four full
campaign conjectures. No noetherian, domain, AS regular, or
characteristic-zero hypothesis is required for the theorem.

## The small module giving the contradiction

Define K, of dimension vector (0,d,1), by

    e_2=0,          x_(i,2):k^d->k the i-th coordinate,

and zero first-stage spaces and maps. All relations hold since
its first space is zero. We prove the two assertions needed below:

1. If U has an open A-orbit and
   Hom(B,U)=Ext^1(B,U)=0, then Hom(K,U)=0.
2. If D is an open A-module with Hom(D,B)=0, then Hom(D,K)=0.
   Also Hom(B,K)=0.

For a bicompact pair (Tors,F) with B a canonical lower label,
every upper label satisfies the hypotheses of assertion 1.
Every other lower label satisfies assertion 2, since the lower
labels form a semibrick. All these labels have open orbits by
Claim 100. Canonical generation and cogeneration, Claim 4, then
put K simultaneously in Tors and F, a contradiction.

The rest of the note proves the two assertions in the stated
general quadratic setting.

## The projective resolution at B

Write r=dim L and P_i=A epsilon_i. There is an exact resolution

    0 -> P_3^r -> P_2^d -> P_1 -> B -> 0.              (1)

The map P_2^d->P_1 sends its generators to x_1,...,x_d.
At vertex 3 its image is S_2 direct-sum eS_1 in R_2.
Its kernel therefore has dimension d^2-dim S_2=r and is exactly
the space of S-relations, supported at vertex 3. This proves (1)
without a Koszul or higher-syzygy assumption on S.

Consequently Hom(B,U)=Ext^1(B,U)=0 means that the first two
places of the following complex are exact:

    U_1 -> U_2^d -> U_3^r.                             (2)

The first arrow is the combined x-column, and the second is
the relation matrix evaluated on the last x-arrows.

## Prolongation and nilpotence for open U

Put H=S^op, and let N be the dual and vertex reversal of U.
Write N_0=D U_3, N_1=D U_2, N_2=D U_1, now indexed by
total degree, with first x-arrows X_i:N_0->N_1. Dualizing (2)
gives the right-exact sequence

    N_0^r -> N_1^d -> N_2 -> 0.                        (3)

Define the nonnegatively graded left H-module

    Q=(H tensor N_0 direct-sum H(-1) tensor N_1)
       /(x_i tensor v - 1 tensor X_i(v)).             (4)

Its first two pieces are N_0,N_1. Its degree-two piece is the
cokernel of the first map in (3), hence N_2. The relations in
(4) are all in degree one. The e-arrows of N extend uniquely
to a degree-one H-linear endomorphism E of Q: the only checks
on (4) are the existing e-commutation relations in degree two.

In fact the whole space of e-lifts of the fixed x-restriction
of N is naturally

    Hom_H^gr(Q,Q(1)),                                 (5)

and its automorphism group is Aut_H^gr(Q). Maps in (5) raise
the displayed total degree by one. Both assertions follow by
testing the generators and relations in degrees zero and one
of (4), and the degree-two images of those relations for (5).

An open N is gradable with deg x_i=1 and deg e=0. The exact
literature input is Amiot--Oppermann, *The image of the derived
category in the cluster category*, arXiv:1010.1129v1, source
arxiv-source.tex: the algebraically closed convention is at
line 264, the gradability theorem at lines 445--475, and the
open-orbit corollary at lines 483--488. A fixed-dimension-vector
variety and its total-dimension counterpart differ by the
homogeneous bundle of vertex decompositions; idempotent ranks
are locally constant, so the corollary applies to this convention.

This weight grading makes (4) bigraded. Multiplication by H
preserves weight minus total degree, while E lowers that
difference by one. A homogeneous basis of N_0 and N_1 gives
at most b=dim N_0+dim N_1 possible differences for all of Q.
Therefore E^b=0.

The open A-orbit restricts to an open automorphism orbit in
the fixed linear fibre (5). The condition F^b=0 is closed in
that fibre: test it on N_0 and N_1 in the finite-dimensional
spaces Q_b and Q_(b+1). Since it contains the open orbit, it
holds on the entire irreducible vector space (5). We have proved

    F^b=0 for every F in Hom_H^gr(Q,Q(1)).              (6)

These are the presentation and nilpotence arguments behind the
earlier Sklyanin calculation, now checked for arbitrary L.

## Free summands and maps to the small module

Let W complement the image of the combined first x-row
N_0^d->N_1. No relation in (4) involves W, so Q splits as

    Q=Q_0 direct-sum H(-1) tensor W,

with Q_0 generated in degree zero. If W!=0, right multiplication
by the chosen nonnilpotent a on one free summand, extended by
zero on the others, contradicts (6). Thus W=0 and Q is generated
in degree zero, still with all relations in degree one.

There is also no nonzero graded map Q->H of degree zero. Such
a map would hit a nonzero scalar in H_0, hence be surjective.
It splits and gives a free H summand of Q. Right multiplication
by a on that summand again contradicts (6). Thus

    Hom_H^gr(Q,H)=0.                                  (7)

The dual and vertex reversal of K has first two spaces
k,k^d, x-arrows the coordinate inclusions, and third space zero.
Its first two x-spaces are exactly H_0,H_1. An A'-map from N
to this module, after forgetting e, therefore extends on those
two spaces to a graded H-map Q->H, since (4) has only linear
relations. By (7) its first two components vanish; its third
component has zero target. Duality proves Hom(K,U)=0, which
is assertion 1.

The same argument gives Hom(I_n,U)=0 for every preinjective
of the (d+1)-arrow Kronecker algebra on vertices 2,3. Dually,
the x-arrow images of its preprojective counterpart form a
direct sum. Any map into that first-stage representation then
extends to a degree-zero map Q->H^t for some t, and vanishes
by (7). The single K already suffices for the contradiction.

## Open lower modules and the Kronecker quotient

For any A-module D let G(D) be its submodule generated at vertex
1. Its quotient Z=D/G(D) is supported on vertices 2,3, where
the algebra is the (d+1)-arrow Kronecker algebra.

If D has an open A-orbit, Z has an open Kronecker orbit. To
verify this directly, split the vertex-2 and vertex-3 spaces
into G(D) and complementary spaces. Each last-stage arrow has
block form

    [ Y_G  A ]
    [  0   Y ].

Keep the first arrows, Y_G and A fixed and vary Y arbitrarily.
All relations involve the first arrows, which land in G(D),
so every variation is an A-module. Its generated submodule
stays G(D). The open orbit of D pulls back to a nonempty open
set of Y-values whose quotients are isomorphic to Z. Hence Z
has an open orbit, as asserted.

Over the Kronecker algebra an open orbit is rigid, since its
representation variety is an affine space. Each indecomposable
summand of Z is consequently a preprojective or a preinjective.
One may see the classification by reflection: for m=d+1>=2,
a rigid indecomposable of dimensions (s,t) has
s^2+t^2-mst>0. Unless it is a vertex simple, reflection at the
larger endpoint strictly decreases total dimension and preserves
rigidity and indecomposability. Iteration ends at a vertex simple.

Write a_0=0,a_1=1,a_(n+2)=m a_(n+1)-a_n. The preprojectives
have dimensions (a_n,a_(n+1)) and the preinjectives the reverse.
For all n>=0,

    a_(n+1)>d a_n.

For n>=1 the difference equals a_n-a_(n-1)>0, and n=0 is
immediate. No preprojective can therefore have its combined
d-arrow x-row surjective.

Directly from e-commutation,

    Hom_A(Z,B)=D coker [x_1,...,x_d]:Z_2^d->Z_3.       (8)

If Hom(D,B)=0, then Hom(Z,B)=0 because Z is a quotient of D.
Equation (8) excludes every preprojective summand of Z. Thus
Z is a sum of preinjectives.

Every e-arrow of a Kronecker preinjective is surjective. Starting
with I_0=(k,0), one constructs I_(n+1) from I_n by taking the
kernel of the combined m-arrow row and its coordinate projections.
Surjectivity of each projection follows by solving for one of
the other coordinates; m>=2. This proves the assertion by
induction, including the map to zero for I_0.

Now any map I_n->K has zero component at vertex 3, by compatibility
with its surjective source e-arrow and the zero e-arrow of K.
The coordinate x-arrows of K then force its vertex-2 component
to vanish too. Thus Hom(I_n,K)=0 for every n. Maps D->K factor
through Z, so Hom(D,K)=0. Finally Hom(B,K)=0 follows immediately
from the identity e-arrows of B. This proves assertion 2.

## Canonical boundaries give incompatible placements

Suppose B belongs to the lower canonical semibrick D(Tors) of
a bicompact pair. Its upper canonical semibrick U(Tors) satisfies
Hom(B,U)=Ext^1(B,U)=0 for every U in it. All canonical labels
have open orbits. Assertion 1 gives Hom(K,U(Tors))=0 and
canonical cogeneration F=F(U(Tors)) implies K in Tors.

For every lower label D other than B, the semibrick property gives
Hom(D,B)=0, so assertion 2 gives Hom(D,K)=0. It also gives the
vanishing for D=B. Since Tors=T(D(Tors)), this puts K in F.
The nonzero module K cannot belong to both halves of a torsion
pair. This proves the lower-boundary assertion.

The opposite algebra of A, after reversing the vertices, is the
same encoding for S^op, where a is still nonnilpotent. Applying
the proved assertion there and dualizing proves the upper one.

For the canonical generation input, in addition to Claim 4's
proof, the primary source checked here is Ringel, *Brick chain
filtrations*, arXiv:2411.18427v4, source bricks5.tex:
lines 295--328 give finite semibrick generation of finitely
generated torsion classes, and lines 372--418 identify its
members with lower-cover labels. Duality gives cogeneration.
Cross Hom--Ext orthogonality is checked by the nonsplit-extension
argument in Claim 4's evidence. Openness is Claim 100, whose
proof uses both canonical finite generation and the opposite
finite Hom-perpendicular description.

## Canonical implications

The Sklyanin completion route is closed. Its hypothetical
canonical-label dimension and generation restrictions are now
subsumed by nonexistence. The open-module classification,
graded-tail Hom calculations, point-filtered deformations, and
graded nilpotence criterion retain their independent statements.
The four-conjecture campaign remains active, with no target
resolved by this exclusion.
