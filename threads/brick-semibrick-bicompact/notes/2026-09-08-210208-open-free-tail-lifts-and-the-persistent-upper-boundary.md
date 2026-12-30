# Open free-tail lifts and the persistent upper boundary

Date: 2026-09-08T21:02:08+09:00
Agent: codex
Status: proved/agent

## Results and scope

Use the complex Sklyanin algebra S, its finite-dimensional encoding A,
the brick B, and C=A/(e_1,e_2) from Claim 108. Put S_d=0 for d<0 and
write s_d=dim S_d. Define the following C-modules, with the indicated
regular multiplication actions:

    P_i^C=(S_i,S_(i+1),S_(i+2)),                  i>=-2,
    I_j^C=(D S_j,D S_(j-1),D S_(j-2)),            j>=0.

The first uses the left regular S-module. The second uses the dual of
the right regular module: x sends f to the functional r |-> f(rx).
These symbols are distinct from the four-arrow Kronecker sequences in
Claim 113. Let P_C denote the point-filtered category of Claim 111.

We prove two statements.

1. Let N be an A-lift of a finite direct sum of P_i^C. Suppose N admits
   a grading with deg x=deg y=deg z=1 and deg e=0, and its orbit under
   the automorphisms of its fixed C-restriction is open in the linear
   space of e-arrow lifts. Then N embeds into a finite module in Filt(B).

2. In a bicompact torsion pair (T,F) having B as a canonical lower
   label, choose a canonical upper label U with
   Hom_A(M_n,U)!=0 for every n>=0, as supplied by Claim 114.
   Then U does not embed into any finite module in Filt(B), and
   its C-restriction cannot have the form

       U|C = P direct-sum Z direct-sum I,                (1)

   where P is a finite sum of P_i^C, Z belongs to P_C, and I is a
   finite sum of I_j^C.

There is also a stronger and simpler placement argument for Claim 114:
every M_n lies in F for any torsion pair in which B is simple in
alpha(T), without a bicompactness or Kronecker-restriction hypothesis.

The direct-sum class (1) has not been shown to contain every remaining
upper label. In particular, we do not identify an arbitrary module
satisfying the single Hom--Ext complex at B with a 2-regular module.
Neither the Sklyanin candidate nor a campaign conjecture is resolved.

## Submodules of finite B-filtered modules

For any torsion class T, recall that alpha(T) consists of X in T such
that every map Y->X with Y in T has its kernel in T. Suppose B is
simple in this wide category. We claim

    N embeds into W in Filt(B), Hom(B,N)=0  ==>  N in F.  (2)

Indeed, its torsion submodule t(N) is a T-subobject of W. A
T-subobject L of an object of alpha(T) itself belongs to alpha(T):
compose any map Y->L with the inclusion into W to check the kernel
condition. Thus t(N) is an alpha(T)-subobject of the B-filtered object
W. It is B-filtered itself, and if nonzero contains a copy of B.
This contradicts Hom(B,N)=0 and proves (2).

For R=S[e], the map setting e=1 embeds the three spaces of M_n into

    Q_n=S/S_(>=n+3).

At the three vertices their images are S_(<=n), S_(<=n+1), and
S_(<=n+2), respectively. The invertible-e A-realization W(Q_n) has
Q_n at each vertex, identity e-arrows, and the S-actions as its other
arrows. Its positive-degree filtration is a B-filtration. These maps
give M_n->W(Q_n) monic. Together with Hom(B,M_n)=0, (2) proves the
strengthened placement assertion.

There is a converse obstruction to being the persistent upper label.
Suppose N embeds into W(Q) in Filt(B), identify its vertex spaces with
subspaces of Q, and choose l>=1 such that S_(>=l)Q=0. Then

    Hom(B,N)=0  ==>  Hom(M_n,N)=0 for every n>=l-1.       (3)

To check this directly, let f:M_n->N and set v=f_1(e^n). Viewed in
Q, compatibility with the e- and non-e arrows gives

    f_1(s e^(n-d))=s v       for s in S_d, 0<=d<=n.     (4)

For the induction, if a is one of x,y,z and u belongs to R_(n-1),
then f_1(au)=f_2(eau)=f_2(aeu)=a f_1(eu). The case n=0 is
immediate. If n>=l-1, (4) puts the whole cyclic S-module Sv inside
N_1. The e-arrows imply N_1 is contained in N_2 and in N_3. A nonzero
Sv has a nonzero vector annihilated by S_+; this vector in all three
spaces gives a nonzero B->N. Hence v=0, and (4) gives f_1=0.
The module M_n is generated at vertex 1, so f=0. This proves (3).
Every object of Filt(B) has the displayed invertible-e realization,
so the argument covers every embedding into that category.

## C-tail morphisms and the missing-end reconstruction

We use the graded algebra input audited in
[the preceding tail note](2026-09-08-201329-graded-sklyanin-tails-force-a-persistent-upper-label.md):
S is a noetherian domain, is Koszul, and has graded Ext^i_S(k,S)=0
for i<3. The same assertions hold on the opposite side. In particular,

    Hom_C(P_i^C,P_j^C)=S_(j-i),                        (5)
    dim Hom_C(I_i^C,I_j^C)=s_(i-j).                    (6)

Here and below an identification with S_d means a vector-space
identification by right multiplication. For completeness, S_(>=i)
has an i-linear presentation when i>=0, by the Tor induction in
Claim 114's proof. Thus a map of its first two or three graded pieces
into the corresponding pieces of S extends to a graded S-map.
The exact sequence 0->S_(>=i)->S->S/S_(>=i)->0 and the AS Gorenstein
vanishing extend this uniquely to S. This proves (5) for i>=0.
For i=-1,-2 these are C-projectives at vertices 2,3. Duality and
vertex reversal over S^op give (6).

Say that a C-module Y is reconstructed from its last two vertices
when its first three Koszul Hom terms are exact at the first two:

    0 -> Y_1 -> Y_2^3 -> Y_3^3.

Its first space is then the kernel of the relation matrix on its
last-stage arrows. It is the right coinduction of Y_23 from the
three-arrow Kronecker algebra, and consequently

    Hom_C(X,Y)=Hom_(3-Kronecker)(X_23,Y_23)             (7)

for every X. Each P_i^C has this property by the AS Gorenstein
vanishing. Each I_j^C with j>=1 has it by dualizing the degree-j
part of the right Koszul resolution; the augmentation term is
zero in these positive degrees. Every object of P_C has it by
Claim 111's kernel reconstruction.

The following vanishings will make the relevant summands intrinsic:

    Hom_C(P_C,P_i^C)=0,
    Hom_C(I_j^C,P_C)=0,
    Hom_C(I_j^C,P_i^C)=0.                              (8)

A map from a point module to P_i^C sends its first vector to an
element killed by a nonzero linear form vanishing at the point.
The domain property forces that element to be zero. The point
module is generated at vertex 1, so the entire map is zero. This
also treats i<0, where the first space is zero, and induction through
point filtrations proves the first assertion. Opposite-side duality
proves the second.

For the last assertion, each I_j^C is generated at vertex 1: the
required rows are surjective because their dual columns contain
injective multiplication by a nonzero generator. Restriction to
the first two vertices is therefore injective on morphism spaces
out of I_j^C. For i>=-1 use (7) for P_(i-1)^C and the identities

    (I_(j+1)^C)_23=(I_j^C)_12,
    (P_(i-1)^C)_23=(P_i^C)_12

to obtain an injection

    Hom_C(I_j^C,P_i^C) -> Hom_C(I_(j+1)^C,P_(i-1)^C).

Iterating ends at P_-2^C=S_3. No module generated at vertex 1 maps
nontrivially to S_3. This proves the last vanishing, without an
identification with higher preprojective or preinjective categories.

## An open free-tail fibre embeds into Filt(B)

Write P=direct-sum_i (P_i^C)^(a_i) and realize it as degrees 0,1,2
of the finite graded free left S-module

    V=direct-sum_i S(i)^(a_i).

A generator in S(i) has total degree -i. Let V_low be the sum of
the summands whose generator degree is at most 1, and V_high the
sum with generator degree 2. The latter correspond to P_-2^C.
By (5), taking the three-degree window is fully faithful on these
free modules. Every degree-zero S-automorphism of V preserves
V_low, since a lower-degree generator cannot map to a degree-two
generator with a polynomial coefficient of negative degree.

The e-lift data of P are exactly the degree-one S-linear maps

    E:V_low -> V.                                      (9)

Indeed, for i>=-1 the two-degree presentation argument above gives

    Hom_(3-Kronecker)((P_i^C)_12,(P_j^C)_23)
       = S_(j+1-i).

The source P_-2^C contributes no e-arrow. Thus (9) is an exact
description of the entire fibre, not a restriction on its lifts.
Its automorphism action is E |-> g E (g|V_low)^(-1).

Suppose the orbit of E is open in this fibre. Then E is injective
as an S-map. To prove this, choose nonzero a in S_1 and perturb E
by t times right multiplication by a from each summand of V_low
to the same summand in V. After projecting the target to V_low
and passing to the Ore division ring of S, this is a square matrix
A+tL with L invertible. The operator L^(-1)A on a finite-dimensional
division-ring vector space has at most its dimension many distinct
central eigenvalues. Indeed, the eigenspaces for distinct central
eigenvalues are linearly independent. Hence this square matrix
is invertible for all but finitely many t in C. In particular,
E_t is injective for these t. The inverse image of the open orbit
on this affine line is open and contains t=0, so it meets that
set of parameters. Injectivity is orbit-invariant, proving the claim.
When V_low=0, injectivity is vacuous.

Construct the graded R=S[e]-module

    G=(R tensor_S V)/(ev-E(v) : v in V_low).             (10)

As an S-module it has the normal form

    V_low direct-sum direct-sum_(r>=0) e^r V_high.      (11)

One can verify (11) without a rewriting assumption: on this direct
sum define e to act by E on V_low and to shift e^r V_high to
e^(r+1) V_high. This is S-linear and satisfies the universal
presentation (10). The kernel of e is precisely ker E inside
V_low, so e acts injectively. Since V_high starts in total degree
2, the degrees 0,1,2 of G are precisely the A-module N with which
we started.

Now use the assumed grading of N, in which xyz have weight one
and e has weight zero. This grading extends to G. Here are the
details needed for that assertion. Let rho_t be its multiplicative
group action on N. On the vertex in total degree d, the operator
t^(-d)rho_t is a C-automorphism. Full faithfulness of the window
lifts these automorphisms, and their multiplication law, to
degree-zero S-automorphisms of V. Multiplying back by total-degree
scaling gives a semilinear action on V, with xyz of weight one.
It preserves V_low. Uniqueness in (9) and equivariance of the
original e-arrows imply E has weight zero. Thus (10) is stable
under this action. All actions are algebraic: the window maps are
linear isomorphisms on the finite-dimensional morphism spaces.

We may choose a finite free generating set of V homogeneous for
both gradings. To see this, choose weight vectors in the finite
space V/S_+V and lift them equivariantly in their finite-dimensional
total-degree spaces; the multiplicative group is linearly reductive.
Graded Nakayama gives a free basis. This also shows directly that
the xyz weights of the finite generating set are bounded below.

Localize e and take total degree zero:

    H=(G[e^(-1)])_0.

This is a finitely generated module over
(R[e^(-1)])_0, identified with S using x/e,y/e,z/e. Its xyz grading
is bounded below and finite-dimensional in each weight. These
facts follow by taking the finite homogeneous generators of G to
degree zero with powers of e, which do not change their weights.
As e is injective, the three vertex spaces of N embed into H by
v |-> e^(-d)v, for d=0,1,2. These embeddings make its e-arrows
inclusions and its other arrows multiplication by x/e,y/e,z/e.

Choose a weight cutoff larger than every weight occurring in those
three finite spaces. Quotient H by all higher weights. The result
Q is a finite-dimensional S-module and all three embeddings remain
injective. Positive-degree S elements act nilpotently on Q, so
W(Q) belongs to Filt(B). This proves assertion 1.

In this argument openness and gradability have different roles.
Openness forces injectivity in (9); gradability makes the finite
quotient of H preserve the given window. No claim is made that
an arbitrary lift with injective e-arrows embeds into Filt(B).

Two boundary cases check the construction. For P=P_-2^C it gives
the usual embedding S_3->B. For M_n, its C-restriction is the sum
of P_i^C for -2<=i<=n, and E links each free generator to the next
one. Presentation (10) reduces to R(n), recovering the direct
dehomogenization embedding above. Conversely, for P=P_0^C the
fibre is S_1 while Aut_C(P)=C^* acts trivially. No lift in that
fibre has an open orbit, including the injective nonzero-linear-form
lifts from Claim 108's projective-at-infinity construction.

## Dual tails cannot occur in an open upper lift of (1)

For C-modules X,Y write

    L(X,Y)=Hom_(3-Kronecker)(X_12,Y_23).

If U is an upper label, Hom(B,U)=0. Since this Hom space is the
kernel of its first xyz-column, (1) has no I_0^C summand. All
indices in I are therefore at least one.

For i,j>=1, (7) gives

    L(I_i^C,I_j^C)=Hom_C(I_(i+1)^C,I_j^C),
    dim L(I_i^C,I_j^C)=s_(i+1-j).

If I=direct-sum_(j>=1) (I_j^C)^(b_j), then

    dim L(I,I)-dim End_C(I)
      = sum_(i,j>=1) b_i b_j (s_(i+1-j)-s_(i-j))
      >= 2 sum_j b_j^2 > 0                            (12)

when I!=0. The dimension of any Aut_C(I)-orbit is at most
dim End_C(I), so no orbit in this fibre is open.

By (7),(8), both Hom_C(I,P direct-sum Z) and
L(I,P direct-sum Z) vanish. Thus the I-summand is preserved by
every C-automorphism and is an A-submodule for every lift of (1).
An open A-orbit gives an open orbit in its fixed C-fibre, by
Claim 109's argument. Hold all e-blocks except the I-diagonal
fixed and vary that block freely. The open orbit would give a
nonempty open subset of L(I,I) inside the single isomorphism
orbit of the induced I-lift, contradicting (12). Therefore I=0.

## The mixed point and free-tail case

Now U|C=P direct-sum Z. The inverse point shift Psi of Claim 111
satisfies (Psi Z)_23=Z_12. Equations (7),(8) therefore give

    Hom_C(Z,P)=0,
    L(Z,P)=Hom_C(Psi Z,P)=0.

Consequently Z is an intrinsic A-submodule and the P-lift N is
an intrinsic quotient. Varying its diagonal e-block as above
shows that N has an open Aut_C(P)-orbit in its lift space.

The open A-module U is gradable for deg xyz=1, deg e=0. The
literature input here is Amiot--Oppermann, *The image of the
derived category in the cluster category*, arXiv:1010.1129v1,
source file arxiv-source.tex, lines 435--488; the exact open-orbit
corollary is at lines 483--488. It applies to a finitely generated
Z-graded algebra. Passing between fixed idempotent ranks and the
total-dimension representation variety preserves openness, since
the ranks are locally constant and the change-of-basis space is
a homogeneous bundle.

The intrinsic Z-submodule inherits this grading: after multiplication
by inverse vertex-degree scalars, each grading operator is a
C-automorphism and hence preserves Z. Therefore N is gradable too.
Assertion 1 puts N inside a finite B-filtered module. Its first
xyz-column is injective by the property of the P_i^C, so Hom(B,N)=0.
Equation (2) now gives N in F.

If P and Z are both nonzero, N is a proper nonzero quotient of the
canonical upper label U, hence belongs to T. This is impossible.
If Z=0, then U=N embeds into Filt(B), and (3) contradicts its
persistent Hom property. If P=0, then U restricts to P_C and
Claim 111 contradicts openness. This proves assertion 2.

## Canonical implications

Claim 114's torsion-free placement no longer needs bicompactness:
the alpha(T)-simple hypothesis on B suffices. Its persistent upper
label lies outside the submodules of all finite B-filtered modules.
The open-lift embedding criterion additionally excludes the entire
explicit direct-sum class (1) for that label.

The next unresolved structural issue is the C-restriction outside
this class. No exhaustion theorem, missing derived Nakayama
vanishing, or bicompact completion is supplied by this note.
