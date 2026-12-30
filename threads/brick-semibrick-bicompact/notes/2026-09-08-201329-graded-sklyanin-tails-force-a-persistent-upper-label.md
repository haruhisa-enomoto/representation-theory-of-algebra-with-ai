# Graded Sklyanin tails force a persistent upper label

Date: 2026-09-08T20:13:29+09:00
Agent: codex
Status: proved/agent

## Results

Use A, B and S from Claim 108 and put R=S[e], with e central and
all four generators in degree one. For n>=0 define an A-module

    M_n=(R_n,R_(n+1),R_(n+2)),

using left multiplication by e,x,y,z for its arrows. Write
h_j=binomial(j+3,3) for j>=0 and h_j=0 for j<0. Then

    dim M_n=(h_n,h_(n+1),h_(n+2)),
    dim Hom_A(M_n,M_m)=h_(m-n),
    Ext^1_A(M_n,M_m)=0                                (1)

for all n,m>=0. In particular every M_n is a rigid brick and has
an open orbit. Also

    Hom_A(B,M_n)=Ext^1_A(B,M_n)=0,
    dim Hom_A(M_n,B)=1.                               (2)

The nonzero map M_n->B is epic. Each M_n is generated at vertex
1 and cogenerated at vertex 3. For n>=1 it has

    pd_A M_n=id_A M_n=2.                              (3)

The first two members are M_0=P_1=(1,4,10) and M_1=(4,10,20).
Thus the necessary upper-label conditions in Claim 113 do not
exclude every open brick: the entire family with n>=1 survives
those conditions. No member is being asserted to be canonical.

There is a stronger conclusion for any proposed bicompact pair
(T,F) having B as a canonical lower label:

    M_n belongs to F for every n>=0.                  (4)

Consequently some canonical upper label U satisfies

    Hom_A(M_n,U)!=0 for every n>=0.                   (5)

Such a U is not isomorphic to any M_m. A finite collection of the
explicit rigid modules M_m cannot cogenerate F as a torsion-free
class. As another consequence, all A-projectives lie in F and all
A-injectives lie in T.

This supplies a necessary test for one fixed upper label across
an unbounded sequence. It does not show that (5) is impossible,
and does not resolve a full campaign conjecture.

## Graded algebra input

The nondegenerate three-dimensional Sklyanin algebra S is Koszul
and AS Gorenstein of dimension three. The precise source used
here is Nevins--Stafford, *Sklyanin Algebras and Hilbert Schemes
of Points*, arXiv:math-0310045v2, file
references/items/arxiv/math-0310045v2/source/arxiv-source.tex:

- lines 790--819 identify S as AS regular and state the vanishing
  of graded Ext^i_S(k,S) for i!=3;
- lines 2205--2215 state Koszulness and its source;
- lines 2320--2328 display the augmented left Koszul resolution.

We only need the vanishing below degree three, so no convention
for the sign of the internal Gorenstein shift enters the proof.
The opposite Sklyanin algebra exchanges a,b and has the same
properties, allowing either module side where needed.

Tensoring the Koszul resolutions for S and k[e] shows that R is
Koszul, has Hilbert series (1-t)^(-4), and satisfies

    graded Ext^i_R(k,R)=0 for i<4.                    (6)

Every finite-dimensional graded R-module has a filtration by
graded shifts of k. Therefore (6) remains true with any such
module in the first argument. These are statements about all
internal degrees, not just degree zero.

Put I_n=R_(>=n) and Q_n=R/I_n. Each I_n has an n-linear graded
projective resolution. Here is the elementary truncation argument.
Assuming I_n is n-linear, use

    0 -> I_(n+1) -> I_n -> k(-n)^(h_n) -> 0.

The i-th graded Tor of I_(n+1) is zero below degree n+1+i,
by minimality of its graded resolution. The long exact Tor
sequence, n-linearity of I_n and Koszulness of k imply it is
also concentrated in degree at most n+1+i. Induction, starting
with I_0=R, proves the assertion. This argument applies on the
left, with Tor taken against the right module k.

Restrict a graded module to degrees n,n+1,n+2. This is an exact
functor to mod A. On the n-linear resolution of I_n, the free
modules generated in degrees n,n+1,n+2 restrict to sums of
P_1,P_2,P_3; all later terms restrict to zero. Thus it produces
an A-projective resolution of M_n, and its first three Hom
terms agree with the graded Hom terms of the original resolution.

## Hom and first extensions between the tails

For a graded map of internal degree d, write Hom_R(-,-)_d and
Ext_R^1(-,-)_d. Applying graded Hom(-,R) to
0->I_n->R->Q_n->0 and using (6) gives

    Hom_R(I_n,R)=Hom_R(R,R),       Ext_R^1(I_n,R)=0.         (7)

The first isomorphism is restriction; its maps are right
multiplications. For d=m-n, a map I_n->R of degree d necessarily
lands in I_m. There are no maps I_n->Q_m of that degree, since
I_n is generated in degree n and (Q_m)_m=0. Applying
Hom_R(I_n,-)_d to 0->I_m->R->Q_m->0 consequently gives

    Hom_R(I_n,I_m)_(m-n)=R_(m-n),
    Ext_R^1(I_n,I_m)_(m-n)=0.                         (8)

The comparison of projective resolutions above identifies these
spaces with Hom_A(M_n,M_m) and Ext_A^1(M_n,M_m), respectively.
For Hom and Ext^1 only the first three terms are needed. This
proves (1), including End_A(M_n)=k. Vanishing of self-Ext^1
implies an open orbit by the ordinary tangent-space criterion.

For clarity, this comparison does not identify all higher Ext
groups. The fourth graded projective term restricts to zero over
A, and it can contribute to the next differential in graded Hom.
Indeed the self-Ext^2 groups over A below are large.

## The complex at B and homological dimensions

As a left S-module, R is a direct sum of graded shifts of S.
The finite Koszul resolution of k and the AS Gorenstein vanishing
therefore give Ext_S^i(k,R)=0 for i=0,1. In the appropriate
homogeneous degree, the first three terms of its Hom complex are

    R_n -> R_(n+1)^3 -> R_(n+2)^3.

They are exactly the Hom complex at B from Claim 108. This proves
the first part of (2).

For the other direction, the last non-e arrow row has image

    x R_(n+1)+y R_(n+1)+z R_(n+1)=(S_+R)_(n+2).

Its cokernel is the one-dimensional space spanned by e^(n+2).
Claim 112's Hom formula proves dim Hom(M_n,B)=1. The quotient
R->k[e] gives the corresponding map in all three degrees, so
it is epic at every vertex.

Generation in degree one makes M_n generated at vertex 1.
Multiplication by e is injective, as is multiplication by e^2.
Every nonzero vector at vertices 1 or 2 therefore has a nonzero
image at vertex 3. This proves cogeneration there.

The quadratic form of A satisfies the identity

    q_A(h_n,h_(n+1),h_(n+2))
      = ((n+3)((n+3)^2-7)/6)^2.                       (9)

For example, put x=n+3 and factor x/6 from all three coordinates;
the remaining coordinates are x^2-3x+2, x^2-1, x^2+3x+2.
Their quadratic value is (x^2-7)^2. This proves (9).

For n>=1 its value is at least 36. Since End(M_n)=k and
Ext^1(M_n,M_n)=0, the Euler identity gives

    dim Ext_A^2(M_n,M_n)=q_A(dim M_n)-1>0.

As gl.dim A<=2, both projective and injective dimension must be
two. This proves (3). In particular M_1 has self-Ext^2 dimension
35 despite being a rigid brick with an open orbit.

## Modules with injective e on vertices 2,3 lie in F

Assume now that (T,F) is bicompact and B is a canonical lower
label. Claim 113's
[finite-restriction result](2026-09-08-191555-sklyanin-boundaries-share-one-generation-condition.md)
says that T on vertices 2,3 is either zero or
add(I_0,...,I_m), with I_j four-arrow Kronecker preinjectives.

If a representation Y on those vertices has injective e-arrow,
then Hom(I_j,Y)=0 for every j. For j=0 this follows because
I_0 is the source simple and Y has no vector killed by e.
For j>=1, the reflection construction in Claim 112 makes
(e,x): (I_j)_2 -> (I_j)_3^2 surjective. Given any vector w
in (I_j)_3, choose v with e v=0 and x v=w. For a map f:I_j->Y,
injectivity of e on Y first gives f_2(v)=0 and then f_3(w)=0.
Thus f_3=0, and injectivity of e again gives f_2=0.

The torsion submodule of Y belongs to this finite preinjective
prefix and cannot map nontrivially to Y. It is zero, so Y is in
F. We will apply this to submodules of the last two spaces of M_n.

## Every tail is forced into F

Let J=S_+R, the two-sided ideal of R generated by x,y,z. For
0<=j<=n+1 define the A-submodule

    L_j=((J^j)_n,(J^j)_(n+1),(J^j)_(n+2)) of M_n.

We have L_0=M_n. For 0<=j<=n,

    L_j/L_(j+1) = B^(dim S_j),                        (10)

because only S-degree j remains, the x,y,z maps vanish on the
quotient, and e is invertible between its three vertex spaces.
The last term H=L_(n+1) has zero first space and injective e on
vertices 2,3. The preceding argument puts H in F. Also

    M_n/H belongs to Filt(B),                         (11)

either by (10) or directly by its invertible e-arrows.

Let X be the torsion submodule of M_n. Because B is simple in
alpha(T), kernels of maps from T-objects to finite sums of B
belong to T. Apply this successively to the maps

    X intersect L_j -> L_j/L_(j+1).

Starting with X in T, (10) shows that X intersect L_j belongs
to T for every j. At the last step X intersect H is in both
T and F and is therefore zero. Thus X embeds in M_n/H.

A T-subobject of an object of alpha(T) again belongs to
alpha(T): compose maps into that subobject with its inclusion
to verify the kernel condition. By (11), the image of X is
therefore a subobject in alpha(T) of an object filtered by its
simple object B. It follows that X itself is filtered by B.
If X were nonzero it would contain B as a submodule. That would
contradict Hom(B,M_n)=0 from (2). Hence X=0, proving (4).

This proof uses the canonical kernel condition at B and the
finite Kronecker restriction, not just Hom(B,M_n)=0.

## One upper label must receive every tail

Write the finite upper canonical semibrick as {U_1,...,U_r}.
Since F=F(U_1+...+U_r), every nonzero F-object admits a nonzero
map to some U_i. Apply this to all M_n using (4).

Right multiplication by the four degree-one generators gives
an epimorphism

    M_n^4 -> M_(n+1)                                 (12)

at every vertex. Consequently Hom(M_(n+1),U_i)!=0 implies
Hom(M_n,U_i)!=0. For a fixed i its nonzero-Hom indices form
an initial segment of the nonnegative integers. Finitely many
bounded initial segments cannot cover every n, so one U_i
receives every M_n. This proves (5).

Equation (1) rules out U_i=M_m for any m: take n>m. In
particular the existence of these rigid open modules does not
itself supply a finite upper boundary.

## Projectives and injectives

Since M_0=P_1 belongs to F, so do all projectives. Indeed P_2
embeds in P_1 along the e-arrow, and P_3 is a sink-simple
submodule of P_1. Torsion-free classes are closed under finite
sums and submodules.

All injectives belong to T(B), hence to T. One explicit way to
see this uses the finite left S-modules D(S/S_+^j) for j=1,2,3,
where D dualizes the right regular module. Their invertible-e
realizations belong to Filt(B). Projection of a functional to
the degrees <=j-1, <=j-2, <=j-3, respectively, gives an
epimorphism onto the injective at vertex j, after homogenizing
with e. The target dimensions are (1,0,0), (4,1,0), (10,4,1).
The arrow maps are the duals of right multiplication, so these
projections commute with e,x,y,z. Thus each injective is a
quotient of an object of Filt(B).

## Consequences and the remaining test

The proposed shortcut excluding every open brick in
B^(perp_0,perp_1) is false, even after imposing both homological
dimensions two. Equations (1)--(3) provide an unbounded family
of counterexamples to that auxiliary assertion. They are not
counterexamples to any of the four campaign conjectures.

For an actual bicompact completion, a necessary next test is one
open upper brick U with Hom(B,U)=Ext^1(B,U)=0 and (5), together
with the other canonical-boundary requirements. Such a U cannot
be any M_m. Whether an appropriate U exists remains open; the
single-complex condition has still not been shown to force a
point-filtered restriction to C. No computational runs or data
files were used in this proof.

## Canonical implications

Claim 114 records the rigid sequence, its forced placement in F,
and the single-label consequence (5). Claim 113 remains valid:
its homological restrictions are necessary and the explicit M_n
show that the remaining open-brick range is nonempty. The
campaign still requires a full proof or certified refutation of
one of its four original targets.
