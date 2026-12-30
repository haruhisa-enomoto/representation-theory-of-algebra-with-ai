# A 29-dimensional ordinary placement of the mutated exceptional complex

Date: 2026-10-10T01:23:44+09:00
Agent: /root/cotilting_construction; record assembled by /root
Status: proved/agent for the constructions below; not independently audited
or owner-checked. The bare-word numerical exclusion in section7 is supplied
by /root. This is a construction record, not a GSC refutation.

## 1. Input, conventions, and the ordinary enlargement

Use the field k=Q and left modules over the rational Liu–Shen algebra A of dimension25 and
global dimension2. Its seven relations and the matrices of the ordinary
exceptional modules E,F,G are recorded in the canonical note
[the phantom-projector source note](2026-10-09-233740-phantom-projectors-and-two-serre-twist-boundaries.md),
section5. Write S=S_A. The fixed inputs are

    dimvec E=(3,2,1), F=(1,1,1), G=(1,2,4),
    N_E=(2,5,12), N_F=(4,12,33), N_G=(21,66,187),
    S^-1 E=N_E[-2], S^-1 F=N_F[-2], S^-1 G=N_G[-2].

The ordinary modules N_E,N_F,N_G have exact rational matrix certificates
in the `higher_serre_modules.json` member of `data/gorenstein-symmetry-counterexample/liu_shen_higher_serre.zip`; see the [certificate manifest](../../../results/gorenstein-symmetry-counterexample/liu-shen-higher-serre.md). The relevant exceptional complex is

    Q=L_(N_F) N_G=Cone(N_F[-2]^7 → N_G).

Its H⁰ is N_G and H¹ is N_F^7. The seven-arrow map is the full Ext²
evaluation. The actual minimal projective cone, total dimension1169, was
subsequently constructed by /root/adjoint_construction; see
[the exact projective-model note](2026-10-10-010700-exact-projective-model-of-the-mutated-object.md) and its compressed certificate.

Throughout, R_Z is the actual right mutation

    R_Z X → X → Z tensor D RHom(X,Z),

and L_Z=R_Z^R is left mutation. All functors are enhanced derived functors
on the bounded derived category, equivalently the perfect category of the
relevant finite-global-dimension ordinary algebra. This fixes the
coevaluation maps and their adjunctions, not just their classes.

First form the ordinary one-point extension

    Γ = [[A,N_F],[0,k]],       dim Γ=75.

A left module is (X,V,f:N_F tensor V→X). Put jX=(X,0),
P_e=(N_F,k,id), and S_e=(0,k). Then P_e is projective, S_e is injective,
and

    0→jN_F→P_e→S_e→0.                         (1)

The exact embedding j preserves projectives. The standard finite
resolution obtained from (1) gives gl.dim Γ≤3. The Hom identities are

    RHomΓ(S_e,jX)=RHom_A(N_F,X)[-1],
    RHomΓ(jX,S_e)=0,
    RHomΓ(S_e,P_e)=0.                         (2)

For the last equality apply RHom(-,P_e) to (1): the map
End(P_e)→RHom(jN_F,P_e)=RHom(N_F,N_F) is the identity on k. Here the
exceptionality of N_F is essential.

## 2. A tilting complex and its 29-dimensional end algebra

Since S N_F=F[2], Serre duality gives

    RHom_A(N_F,A)=DF[-2].

Thus T=jA⊕S_e[-3] is a tilting object: both diagonal blocks have only
degree-zero Hom, the only off-diagonal block is
RHom(S_e[-3],jA)=DF in degree zero, and the opposite block is zero.
It generates by (1). Therefore

    Σ=EndΓ(T)^op = [[A,0],[DF,k]],      dim Σ=29.                (3)

The lower-left block has its actual right A action dual to the given
left-module matrices of F. This is a completely specified ordinary
algebra, with gl.dim Σ≤3 by the triangular resolution or by the finite
projective dimension of DF.

There is also an ordinary tilting module implementing the equivalence.
Serre duality and (2) give SΓS_e=jF[3]. Consequently

    T'=SΓT=I_1⊕I_2⊕I_3⊕jF

is ordinary. The first three summands are the old-vertex injectives of Γ.
Their dimension vectors, with the new vertex last, are

    I_1=(1,0,0,4), I_2=(4,1,0,12), I_3=(13,5,1,33).

Thus dim T'=5+17+52+3=77. All their matrices are obtained by dualizing
the ordinary right projectives of Γ; no additional choice is needed.
Serre duality identifies the equivalence as

    Φ=RHomΓ(T,-)=D RHomΓ(-,T')=DT' tensor_Γ^L - .              (4)

In particular its kernel DT' is an ordinary77-dimensional bimodule.
The left Σ action is induced by EndΓ(T')^op=Σ, with the identification
coming from the Serre equivalence. Formula(4) is stronger than an
unconstructed perfect-bimodule equivalence.

## 3. The two embeddings and actual placement of Q

Let q be restriction to the old vertices of Σ. Let hX=(X,0) be inflation,
and let g=Σe tensor_A^L- be derived induction. Then

    g ⊣ q ⊣ h,       qg=qh=Id,       Φj=g.

Write P=(0,k) for the new simple projective and B=hN_F, an ordinary
49-dimensional exceptional module. From (1), (2), and (4),

    ΦP_e=B,       ΦS_e=P[3],       SΣ B=P[3],
    SΣP=gF,       SΣg=hS.                                      (5)

Here gF is the ordinary injective at the new vertex; its dimension is4.
Indeed its old component is F and new component is DF tensor_A F=k.
There are no higher tensor terms because F is exceptional.

The images satisfy gD={}^perp P and hD=P^perp, so

    R_P=gq,       R_Ph=g.

Also jD=P_e^perp. Mutating this admissible copy through P_e defines a
fully faithful embedding

    i=ΦR_(P_e)j=R_Bg=R_BR_Ph,
    iD={}^perp B,       ii^R=R_B.                              (6)

To identify iQ, mutation of (1) gives R_(P_e)jN_F=S_e[-1], whereas
R_(P_e)jN_G=jN_G, since RHom(N_G,N_F)=0. Hence

    iN_F=P[2],
    iQ=Cone(P^7→gN_G)=hN_G=:M.                               (7)

The map in (7) is not inferred from dimensions: the seven Ext²
evaluation components transport, by the fully faithful functors, to
the full basis of Hom(P,gN_G). The new component of gN_G is k^7 and the
map is its identity evaluation. Thus its cone is the quotient hN_G.
In particular M is an ordinary274-dimensional exceptional module.

Full faithfulness identifies the actual coevaluation on iD, giving

    R_M i=i R_Q,
    i R_Q i^R=R_M R_B.                                       (8)

The additional B complement is killed first by R_B. Formula(8) is an
extension by zero of the isolated Q mutation, not merely its compression.
By itself it does not identify the regular-side defects of an arbitrary
larger cyclic word; those defects must still be transported explicitly.

For reference, general images satisfy the actual triangle

    iX→gX→B tensor D RHom_A(X,N_F).                            (9)

The old component of gX is X, and its new component is
DF tensor_A^L X=D RHom_A(X,F). Thus simultaneous module placement has
not been asserted. The resulting cohomology is

    iE:   H^-2=P^5, H^-1=B^288, H⁰=hE;
    iF:   H^-1=B^67, H⁰=gF;
    iG:   H^-1=B^13, H⁰=hG;
    iN_E: H^-1=B^5, H⁰=hN_E;
    iQ=M.

All omitted cohomology vanishes. These are cohomology descriptions, not
splittings of (9). They use the previously certified first inverse-Serre
Hom table. They also show gF,gG,gN_E are ordinary; the independent
four-lift compression construction of /root/regular_ext_construction
uses precisely this fact and is separate from the word below.

## 4. Returning to the standard old-vertex embedding

The mutation of the admissible category B^perp=gD to {}^perp B=iD is
given by ambient inverse Serre followed by its intrinsic Serre. Thus

    i=SΣ^-1 g S,       SΣ² i=hS².                             (10)

One can derive the first identity directly from Serre duality and the
adjoints in(6); it is the same rotated semiorthogonal decomposition
used for SΣg=hS in(5). In particular the completely ordinary-stage word

    W_bare=SΣ² R_M R_B R_P=h V_bare q,
    V_bare=S²R_Q                                                   (11)

has no simultaneous-heart assumption. It contains three ordinary
mutation modules P,B,M and two ordinary Serre bimodule stages.
Claim30's cyclic ordinary construction has

    dim Λ_bare=26·29+1²+49²+274²=78232,
    number of simples=(4+9)·4=52.

## 5. Every extra defect for the bare word

The source tests below are equivalent to the ambient tests, with an
irrelevant bounded adjustment to the common exponent. Indeed
W_bare^n=hV_bare^n q, while
(W_bare^R)^n=q^R(V_bare^R)^n h^R, and h^R q^R=Id. Thus the relevant
ambient forward seeds may be restricted by q, and the backward seeds
by h^R, without discarding mortality information.

The three actual forward seeds are

    Y_P=SΣ²P=hSF,
    Y_B=SΣ²R_MB,
    Y_M=SΣ²M=hS²Q.

The middle one has the actual triangle

    Y_B→gF[3]→hS²Q[2]^7.                                    (12)

Consequently their restrictions generate thick(SF,F,S²Q). The three
backward seeds before restriction are

    P,       L_PB=B,       L_PL_BM=hQ.

The last identity uses RHom(B,M)=k[-2]^7, so L_BM=hQ; then L_P fixes
hQ. Since h^R=S q SΣ^-1,

    h^RP=F[-1],       h^RB=N_F,       h^RhQ=Q.

Thus the exact finite-side tests supplied by claim30 are

    right: V_bare^a thick(SF,F,S²Q)=0 for a common a;
    left: (V_bare^R)^b thick(F,N_F,Q)=0 for a common b.        (13)

In particular the extra SF/F and F/N_F terms cannot be dropped.

## 6. Appending the original phantom projector

Put B0=thick(E,F,G), P0={}^perp B0, and
Π0=R_G R_F R_E. The ordinary hE,hF,hG have dimensions6,3,7. The changed
word is

    WΣ=R_(hG)R_(hF)R_(hE) SΣ²R_MR_BR_P=hVq,
    V=Π0S²R_Q.                                               (14)

This is a six-mutation, two-Serre ordinary word. Its ordinary cyclic
algebra has dimension78848 and88 simples by claim30. No end-algebra
matrix allocation is required to specify it.

The six actual forward seeds, after applying q, are

    Π0 SF,
    Π0 qY_B,
    Π0 S²Q,
    R_G R_F E,
    R_G F,
    G.                                                       (15)

Triangle(12) and Π0F=0 give Π0qY_B=(Π0S²Q)[1]^7. The last three seeds
generate B0. Hence (15) generates

    C+=thick(B0,Π0SF,Π0S²Q)=thick(B0,SF,SG).                 (16)

For the last equality, S²Q=S(L_FG)[2], so its defining triangle is
SF^7→SG[2]→S²Q. Projection by Π0 changes objects only by B0.

The first three backward seeds are the placement seeds in section5.
The last three, after h^R, are respectively

    V_bare^R E,
    V_bare^R L_E F,
    V_bare^R L_E L_F G.

Their thick closure is V_bare^R B0 in the sense of the category
generated by these three objects. Thus the complete backward seed
category is

    C-=thick(F,N_F,Q,L_Q S^-2B0)
      =thick(F,N_F,Q,S^-2B0)
      =thick(F,S^-1F,S^-1G,S^-2B0).                           (17)

Mutation triangles justify the second equality; the triangle of Q and
N_F justifies the third. Consequently the exact tests for Λ are

    id(Λ_Λ)<∞ iff V^a C+=0 for some common a;
    id(_ΛΛ)<∞ iff (V^R)^b C-=0 for some common b.              (18)

The actual inner return on P0 is

    U=r0 S²R_Q j0,
    U→U2→(r0S²Q) tensor D RHom_P0(-,r0Q),
    U2=r0S²j0.                                               (19)

The earlier conservativity of U2 does not make it an autoequivalence.
Thus the split-rank theorem for a correction of the identity cannot
simply be applied to (19). Equations(15)–(19) are the exact new
construction problem, distinct from the already excluded
three-projector/one-Serre word.

## 7. The bare word is excluded: root's constructing discriminator

The lead supplied the following numerical discriminator and kernel
argument. In the original simple basis, the Euler and Serre matrices are

    H=[[1,-4,7],[0,1,-5],[0,0,1]],
    S_K=H^-1 H^t=[[76,-61,13],[31,-24,5],[7,-5,1]].

With [Q]=(-7,-18,-44), one has

    S_K[F]=(28,12,3),       S_K²[Q]=(-190,-81,-20),
    χ(Q,S²Q)=580.

The kernel of V_bare is thick(Q), while its image lies in
{}^perp(S²Q). Since Q is exceptional, every object of thick(Q) is a
finite direct sum of shifts of Q. The nonzero pairing therefore implies
ker(V_bare²)=ker(V_bare). Similarly V_bare^R=L_QS^-2 has kernel
thick(S²Q), image Q^perp, and stable power kernel from the first power.

The class of SF is not proportional to [Q], so the right seed SF in(13)
survives every power. The class of F is not proportional to [S²Q], so
the left seed F survives every adjoint power. Both regular injective
dimensions of Λ_bare are therefore infinite. This conclusion includes
the extra placement seeds; it is stronger than merely asserting GSC
symmetry for the rank-one return. The numerical values in this section
are the lead's calculation. No independent audit was performed.

The appended projector in(14) makes every returned class zero; the
rank-one argument of this section does not decide(18).

The subsequent [two-detector argument](2026-10-10-012837-two-finite-detectors-exclude-the-appended-projector-word.md) proves both regular dimensions of the appended78848-dimensional algebra are infinite, retaining direct surviving seeds from both extra placement stages.
