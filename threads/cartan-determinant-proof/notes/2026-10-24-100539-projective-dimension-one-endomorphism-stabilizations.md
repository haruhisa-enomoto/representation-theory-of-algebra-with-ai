# Two-sided endomorphism stabilizations from modules of projective dimension one

Date: 2026-10-24T10:05:39+09:00
Agent: /root/geometric_orientation (construction); /root (integration)
Constructing agent: /root/geometric_orientation
Status: proved/agent over every field; not independently audited or
owner-checked.

This is a source construction beyond one-sided triangular enlargement.
It does not supply a universal determinant-preserving dimension decrease.
The construction preserves the determinant when its auxiliary stable
endomorphism algebra is a division algebra. Its automatic auxiliary
contraction only returns to a triangular enlargement of the original
algebra; a useful contraction of an original row needs additional data.

We use finite-dimensional right modules over an arbitrary field k. Let A
be basic with finite global dimension d. For an indecomposable
nonprojective right A-module M of projective dimension one, set

    M*=Hom_A(M,A),
    G=A direct_sum M,
    Gamma=End_A(G),
    e=the projector onto A,       f=1-e,
    S=End_A(M)/[proj A](M,M).                              (1)

Multiplication in endomorphism rings is ordinary composition. Thus Gamma
has the actual block description

    Gamma=[[A,M*],[M,End_A(M)]],                           (2)

with e Gamma e=A. The left A-action on M* is multiplication in the target.
The ideal [proj A](M,M) consists of all maps factoring through finite
projective A-modules. It is contained in rad End_A(M), since M is
indecomposable and nonprojective; hence S is a nonzero local algebra.

## 1. The evaluation map and the old idempotent ideal

Choose a projective presentation which is a resolution:

    0 -> P_1 --a--> P_0 --p--> M -> 0.                     (3)

For every finite projective right A-module P, evaluation gives a natural
isomorphism

    P tensor_A M* ~= Hom_A(M,P),
    x tensor phi |-> (m |-> x phi(m)).                     (4)

Tensor (3) with M*. Its first map corresponds under (4) to
Hom_A(M,a), which is injective because a is monic. Consequently

    Tor_i^A(M,M*)=0 for all i>0.                           (5)

For i>1 this also uses pd_A M=1. The cokernel of that first map is
M tensor_A M*. Applying Hom_A(M,-) to (3) identifies the same cokernel
with the image of Hom_A(M,P_0)->End_A(M). That image is exactly
[proj A](M,M): any factorization M->P->M with P projective lifts its
second map along p. Thus evaluation gives an injection

    M tensor_A M* -> End_A(M)

with image the maps factoring through projectives.

Let I=Gamma e Gamma. All blocks of multiplication

    Gamma e tensor_A e Gamma -> I                         (6)

are tautological isomorphisms except the lower-right block, where it is
the just-proved evaluation isomorphism onto its image. Therefore (6) is
an isomorphism, and

    Gamma/I ~= S,
    Tor_i^A(Gamma e,e Gamma)=0 for i>0.                    (7)

The Tor assertion follows from (5) and the decompositions
Gamma e=A direct_sum M as right A-modules and
e Gamma=A direct_sum M* as left A-modules. In particular the old
idempotent ideal is stratifying, by these explicit multiplication and Tor
identities. This is a consequence of the whole monomorphism (3); no
injective coordinate of that matrix has been extracted or assumed.

## 2. Exact finite-global-dimension criterion

Theorem. In the setting (1),

    gldim Gamma<infinity  iff  S is a division algebra.     (8)

When these conditions hold, Gamma and A have the same ordinary Cartan
determinant, without a splitting assumption. One may take

    gldim Gamma<=d+3.                                     (9)

First record the two boundedness assertions needed for (8). As a right
A-module Gamma e=A direct_sum M has projective dimension at most one.
Tensor such a resolution with e Gamma and use (6)--(7). Its terms become
projective right Gamma-modules, giving

    pd_(Gamma-right) I<=1,
    pd_(Gamma-right) S<=2.                                (10)

Likewise e Gamma has finite projective dimension at most d as a left
A-module. A left projective A-resolution, tensored with Gamma e,
remains exact by (7) and has projective left Gamma terms. Hence

    pd_(Gamma-left) I<=d,
    pd_(Gamma-left) S<=d+1.                               (11)

Here finite-dimensional A has the same finite left and right global
dimension. The use of both sides is explicit; finite right restriction
alone is not being treated as a bounded derived equivalence.

The identity (6), together with (7), identifies I in the derived bimodule
category with Gamma e tensor_A^L e Gamma. Thus S tensor_Gamma^L I=0,
since S e=0 and Gamma e is projective on its Gamma side. Tensoring the
triangle I->Gamma->S gives

    S tensor_Gamma^L S ~= S.                              (12)

Derived restriction from S to Gamma is consequently fully faithful:
for right S-modules U,V, tensor-restriction adjunction and (12) give

    Ext_S^j(U,V) ~= Ext_Gamma^j(U,V).                      (13)

If Gamma has finite global dimension, so does S. A finite-dimensional
local algebra of finite global dimension is a division algebra. For
completeness, a positive-length minimal free resolution over a local
algebra cannot terminate: its last radical matrix kills a nonzero vector
whose one nonzero coordinate z satisfies (rad S)z=0. Such a z exists in
the last nonzero radical power, or is 1 if the radical is zero. Therefore
every finite-projective-dimension S-module is free. Applying this to the
simple S/rad S gives rad S=0. This proves necessity in (8).

Conversely assume S is a division algebra. For any finite right
Gamma-module N, tensoring I->Gamma->S gives a triangle

    (Ne) tensor_A^L e Gamma -> N -> N tensor_Gamma^L S.     (14)

The first object is a bounded complex of projective right Gamma-modules:
resolve Ne over A and tensor with the projective right Gamma-module
e Gamma. Its terms may be placed in degrees -d,...,0.

By (11), the last object has finite-dimensional S-homology only in
degrees -(d+1),...,0. Over the division algebra S this complex splits
in the derived category into its homology modules. Each such module is
a finite sum of S, and hence has Gamma-projective dimension at most two
by (10). It follows that the last object is represented by projectives
in degrees -(d+3),...,0. Triangle (14) now puts N in the perfect derived
category of Gamma; more precisely an extension of those projective
complexes gives a projective resolution of N of length at most d+3.
This proves sufficiency and (9).

The same proof, without using localness, shows the useful general fact
behind this argument: for a finite direct sum of modules of projective
dimension at most one, the endomorphism algebra of A plus that sum has
finite global dimension exactly when its stable endomorphism quotient
has finite global dimension. The one-indecomposable case is sharper
because its quotient is local.

## 3. The determinant factor comes from actual stable endomorphisms

Use Hom matrices H_ij=dim_k Hom_A(P_i,P_j) for the old indecomposable
projectives. With the new summand M last, the Hom matrix of G is

    H_G=[[H_A,b],[c,h]],
    b_i=dim Hom_A(P_i,M),
    c_j=dim Hom_A(M,P_j),
    h=dim End_A(M).

Let v be the column of projective multiplicities [P_0]-[P_1] from (3).
Applying Hom_A(P_i,-) to (3) gives b=H_A v. Applying Hom_A(M,-)
and using the evaluation calculation in Section 1 gives

    c v=dim_k [proj A](M,M),
    h-cv=dim_k S.

Hence the actual block-column operation gives

    H_G [[I,-v],[0,1]] = [[H_A,0],[c,dim_k S]],
    det H_G=det H_A dim_k S.                              (15)

The vector v may have negative entries. Equation (15) is not a positive
elementary word assertion.

If S is a division algebra, then rad End_A(M)=[proj A](M,M), and the
new simple has endomorphism division algebra S. The retained simples
have the same residue division algebras as for A. For any basic algebra
the determinant of its Hom-dimension matrix equals its ordinary Cartan
determinant times the product of the k-dimensions of these division
algebras. Dividing (15) by those products therefore gives

    det C(Gamma)=det C(A).                                (16)

This proves the arbitrary-field assertion in Section 2. In the split
case S=k, (15) already gives equality of the two Hom determinants, and
Gamma is split basic. Ordinary projective duplication is not an
alternative: if M is projective, its stable endomorphism ring vanishes,
the repeated-summand Hom matrix is singular, and the basic algebra of
End_A(A plus M) is just A again.

## 4. What the automatic auxiliary contraction actually removes

Now assume A is split basic and S=k, so Claim 108 applies in its recorded
scope. The new projective is F=f Gamma. Since the whole stable quotient
at the new vertex is k,

    rad F=f Gamma e Gamma
         ~=M tensor_A e Gamma.                           (17)

The equality of the lower-right radical block with projective-factor
endomorphisms follows from S=k and (1). The isomorphism is the relevant
row of (6). Tensoring (3) with e Gamma, again using (5), gives an actual
resolution

    0 -> P_1 tensor_A e Gamma
      -> P_0 tensor_A e Gamma -> rad F -> 0.                (18)

Every term before rad F is a sum of original-vertex Gamma-projectives.
Thus the auxiliary quotient Q=rad F, with kernel zero, satisfies the
resolution-support condition of Claim 108.

But that automatic contraction has an exact, limited endpoint. It replaces
the new row by k f and retains every old row, giving

    B=[[A,M*],[0,k]].                                     (19)

In particular eBe=A and

    dim_k B=dim_k A+dim_k M*+1>dim_k A.

The contraction strictly decreases dimension from Gamma, but does not
decrease the dimension of the original algebra. Removing the remaining
triangular auxiliary vertex merely returns A with its original Cartan
sign. Thus adding one such module and using only its automatically
supplied contraction is not a terminating dimension induction for CDC.
When M*!=0, Gamma before this contraction is genuinely two-sided; (19)
is a conclusion, not an initial triangular hypothesis.

## 5. A support obstruction for the first contraction of an original row

Fix an old vertex s. Suppose M has a finite projective A-resolution
containing no P_s; for (3) it suffices that both P_0 and P_1 avoid P_s.
Let Q be any eligible Claim 108 quotient of rad(e_s Gamma), so its
finite Gamma-projective resolution avoids e_s Gamma. Then either:

- Qe=0, and the proposed contraction does not change the old corner A; or
- Qe!=0, and Qe is already an eligible Claim 108 quotient of rad P_s
  over A.

Proof. Restriction (-)e is exact and sends every retained old projective
e_i Gamma, i!=s, to P_i, while sending the new projective f Gamma to M.
Every restricted term therefore has a finite A-projective resolution
avoiding P_s. Equivalently all its Ext groups to S_s vanish. Applying
the long exact sequences to the finite restricted resolution of Q proves

    Ext_A^j(Qe,S_s)=0 for every j>=0.                      (20)

The corner radical identity e rad(Gamma)e=rad A gives

    rad(e_s Gamma)e=rad P_s.

Thus Qe is the indicated quotient of rad P_s. If it is nonzero, (20)
is exactly the old contraction criterion. If it is zero, the removed
quotient has no old components, so the retained row intersects the old
corner in all of P_s; that corner has not changed. QED.

Consequently, starting from a source with no one-row contractions, any
first contraction genuinely changing its old corner must occur at a
vertex appearing in the source resolution of M. Contracting the auxiliary
row first gives (19), where the already recorded triangular obstruction
applies. The present theorem does not rule out old-row contractions that
use the projective types appearing in (3); it identifies the exact place
where a two-sided auxiliary can escape the previous restriction argument.

## 6. Why an arbitrary finite source syzygy does not supply the orientation

There is an exact formula beyond projective dimension one. Let M be any
indecomposable nonprojective module of finite projective dimension, and
choose a finite projective resolution P_*. With Omega^0 M=M, define
stable Hom by quotienting out maps factoring through projectives. The
same block-column calculation gives

    det H_(A plus M)=det H_A delta_M,
    delta_M=sum_(j>=0) (-1)^j
                    dim_k stableHom_A(M,Omega^j M).        (21)

The sum is finite because sufficiently high syzygies are projective.
Here is the homology behind the formula. Apply Hom_A(M,-) to the
augmented resolution, placing End_A(M) in homological degree zero and
Hom_A(M,P_i) in degree i+1. Its degree-j homology is precisely
stableHom_A(M,Omega^j M). The boundaries are the maps through the
projective cover of Omega^j M, and these are all projective-factor maps
because any map from a projective module lifts along that cover. Euler
characteristics give (21).

At projective dimension one all positive-degree stable Hom terms vanish,
so delta_M=dim S and Section 3 supplies the positive factor. For longer
source resolutions the alternating terms remain; finite projective
dimension alone does not make delta_M positive or one. Nor does it make
the relevant evaluation ideal stratifying automatically. Thus adding an
arbitrary extremal module is not a source-independent orientation repair.

The pd-one theorem uses a complete injective matrix P_1->P_0 and is
compatible with the known failure of extracting an injective coordinate
from a terminal resolution map. To turn it into a universal reduction,
one would still need suitable auxiliary modules with the stated stable
endomorphism quotient and actual old-row contractions producing a net
dimension decrease. Neither existence nor that decrease is supplied here.

## Canonical implications

This supplies a genuinely two-sided determinant-preserving source
enlargement when the auxiliary stable endomorphism quotient is a division
algebra. At projective dimension one that quotient exactly controls
finite global dimension. The automatic new-row contraction does not
reduce the original algebra, and a useful old-row contraction must meet
the auxiliary module's resolution support. Universal choice of such an
auxiliary and a net decrease remain open.

The old-row criterion used in Sections 4--5 is
[Claim 108](2026-10-24-091819-radical-quotient-subalgebras-preserve-cartan-determinants.md);
the concluding triangular restriction is the
[earlier stabilization obstruction](2026-10-24-093158-acyclic-blocks-and-triangular-stabilizations-do-not-create-contractions.md).
