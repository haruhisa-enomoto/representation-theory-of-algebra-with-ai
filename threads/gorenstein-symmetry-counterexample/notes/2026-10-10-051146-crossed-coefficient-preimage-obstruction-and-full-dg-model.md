# The crossed coefficient: conservative action, no zero-class preimage, and a full finite replacement

Date: 2026-10-10T05:11:46+09:00
Agent: /root; constructing proof by /root/regular_ext_construction
Constructing agent: /root/regular_ext_construction.
Status: proved/agent; not independently audited or owner-checked.
No computations, expanded endomorphism allocation, or data files.

The inputs are the exact ordinary A10 model and the
[crossed coefficient](2026-10-10-044700-betti-image-obstruction-and-crossed-ten-dimensional-coefficient.md).
This is new construction development, not an independent audit of those inputs.

## 1. Exact data and conventions

Write C=Perf(A10). Its ordinary projectives U,V have

    a1,a2:U→V,  b1,b2:V→U,  ai bj=0,  xji=bj ai.

Products are functional composition. The generator G is U⊕V in degrees
-1,0 with differential

    f=[[x22,b1],[a1,0]].

The four-cell object Z has the fixed minimal ordinary model

    Z^-2=V,  Z^-1=U⊕V,  Z^0=U,
    d^-2=(b2,0)^t,  d^-1=(x21,b1).

Its class is zero, whereas its vertex Betti polynomials are

    β_U(Z)=t^-1+1,  β_V(Z)=t^-2+t^-1.                    (1.1)

The formal graded algebra K has vertices g,z and generators

    c:g→g, u:g→z                      of degree0,
    η:g→g, v:z→g                      of degree1,

with relations

    c²=η²=cη=0, vu=cv=ηv=0, uηc=0.

Its basis is

    e_g,e_z,c,u,uc;  η,ηc,uη,v,uv,

and its radical J has J³=0. Its action on G⊕Z is the exact one from
the input note: c is b1 on the source of G and zero on its target;
η is the identity from source to target; u has the identity on U in
degree-1 and (0,b2) in degree0; v has its only component the identity
from the V summand of Z^-1 to the V summand of G^0. In particular,
the strict nonzero map ηc is retained even though its image has an
ambient boundary homotopy. Let

    b_K:Perf(K)→C

be tensor with this actual bimodule, so b_K(P_g)=G and b_K(P_z)=Z.

## 2. The action is conservative

Use right perfect K-modules. Let S_g,S_z be the LEFT vertex simples,
and let E_g be the left K-module supported at g with basis 1,η in
degrees0,1, η acting by 1↦η. All other radical generators act by zero.
Reduce the actual ordinary complex G⊕Z modulo rad(A10), retaining the
two vertex labels. Write S_U,S_V for its left K modules at U,V.

At U, S_U has two g cells in degrees-1,0, with η the identity between
them, and two z cells in degrees-1,0. The only additional nonzero
radical action is u:g^-1→z^-1. Thus the z cell in degree0 splits off,
and the remaining module M_U sits in the exact sequence

    S_U=S_z⊕M_U,
    0→S_z[1]→M_U→E_g[1]→0.                              (2.1)

If a perfect P has P⊗^L_K S_U=0, then (2.1) gives

    P⊗^L_K S_z=0,  P⊗^L_K E_g=0.                       (2.2)

Consider the exact sequence and its connecting map

    0→S_g[-1]→E_g→S_g→0,
    θ:S_g→S_g.                                          (2.3)

After tensor with P_g or P_z, θ is zero: at g the sequence is split
as a sequence of graded vector spaces with zero differentials, and
at z all terms vanish. Consequently θ_P on P⊗^L_K S_g is nilpotent
for EVERY perfect P. Here is the required finite-cone argument. The
class of objects on which a power of a natural endomorphism vanishes
is closed under shifts, finite sums and retracts. If A→B→D is a
triangle, θ_A^r=0 and θ_D^s=0, then θ_B^s factors through A by
exactness of Hom(B,-); multiplication by θ_B^r and naturality make
θ_B^(r+s)=0. The representables therefore generate this class.

By (2.2), θ_P is also invertible. Hence P⊗^L_K S_g=0. Finally the
left regular K-module belongs to thick(S_g,S_z): its finite radical
filtration has graded semisimple quotients. Tensoring that filtration
shows P=P⊗^L_K K=0. This proves that reduction at U alone, and hence
b_K, is conservative on perfect inputs.

For completeness, V alone gives the same conclusion. The z cell in
degree-2 splits off; the remaining M_V contains E_g[1], with quotient
S_z[1]. The nonzero additional map is v:z^-1→g^0. Thus

    S_V=S_z[2]⊕M_V,
    0→E_g[1]→M_V→S_z[1]→0,

and the identical argument applies. No perfectness of the left
simples or of E_g is needed; derived tensor with a perfect right
input is used throughout.

## 3. Finite minimal models for perfect K-inputs

Every perfect right K-object admits a K-projective model with a
finite underlying graded direct sum of shifts of P_g,P_z, and with
all differential entries in J.

First, a finite semifree model can be minimized by canceling scalar
unit differential entries between matching vertex projectives. This
leaves a finite K-projective model with differential in J. A general
perfect object is a homotopy retract of such a model. On a minimal
model, every degree-zero null-homotopic endomorphism has entries in J,
because it is dh+hd and d has entries in J. The ideal of these maps
in the ring of closed degree-zero endomorphisms is therefore nilpotent
(its cube is zero). Idempotents lift through nilpotent ideals. Lift
the homotopy idempotent and split it as a strict dg idempotent.

Its underlying graded image is a finite graded projective K-module;
since K/J=k² in degree0, it is a finite direct sum of shifts of the
two indecomposable graded projectives. Its differential remains in J,
and the strict retract is K-projective. This proves the assertion.
We do NOT claim that an arbitrary finite graded-free differential
module is perfect: the argument starts with a perfect object and
preserves K-projectivity.

## 4. No intrinsic-zero-class perfect input maps to a shift of Z

Let P be perfect with [P]=0 in K0(Perf K). Choose the minimal model
from section3 and let n_g,n_z be its numbers of g,z cells, forgetting
their shifts. After applying b_K and reducing at the ordinary U
vertex, every g or z cell contributes exactly two vector-space cells.
The only nonzero reductions of radical K maps at U are

    η: lower g cell→upper g cell,
    u: lower g cell→lower z cell.                         (4.1)

Internal differentials of G,Z reduce to zero. The induced total
differential therefore starts only at the n_g lower g cells; its
rank is at most n_g. The total U Betti dimension satisfies

    dim H*(b_K(P)⊗^L_A R_U) ≥ 2(n_g+n_z)-2n_g = 2n_z.     (4.2)

If b_K(P)≅Z[t], (1.1) forces n_z≤1. But the exact functor
P↦P⊗^L_K S_z has zero differential on this minimal model and one
shifted scalar per z cell. Its Euler characteristic is zero because
[P]=0. The case n_z=1 would give ±1, so n_z=0.

Put L=e_gKe_g=k⟨c,η⟩/(c²,η²,cη). There is a quotient map K→L
killing z and all cross arrows. With no z cells in the minimal model,
N=P⊗^L_K L is perfect over L and its differential has exactly the
same g-corner matrices. Consequently

    P≅N⊗^L_L P_g,
    b_K(P)≅N⊗^L_L G.                                    (4.3)

The last functor has identical graded U and V Betti polynomials: the
two vertex reductions of G are both L/(c,ηc)[1]. Equation(1.1)
contradicts (4.3), also after any common shift.

Thus NO perfect intrinsic-zero-class K-object maps to Z[t]. Notice
the distinction between intrinsic [P_z] and the zero ambient class
[b_K(P_z)]=[Z]. The former cannot be zero by this theorem.

## 5. All-period consequence, with arbitrary input coefficients

Let a:C→Perf K be ANY enhanced exact functor with perfect outputs,
and put A=b_K a. For every p≥1,

    A^p Z=b_K(a(A^(p-1)Z)).

The parenthesized perfect K-input has intrinsic class zero because
[Z]=0 and exact functors induce homomorphisms on K0. Section4 gives

    A^p Z is never isomorphic to Z[t] for any p≥1 or integer t.

This includes independent shifts, arbitrary finite coefficient
complexes, and arbitrary compatible arrow maps. Its all-period scope
comes from the minimal-model proof, not iteration of the earlier
two-cone one-step calculation. It excludes the designated Z witness
under this fixed K action, not all possible periodic objects for all
K-factorizations.

## 6. A positive full finite replacement

Let W=G⊕Z with the exact ordinary projective models above. Its terms are

    W^-2=V,
    W^-1=U²⊕V²,
    W^0=U²⊕V.

Keep the ENTIRE dg algebra

    D=End_dg(W),  d(φ)=d_W φ-(-1)^|φ| φ d_W.              (6.1)

This is an explicit finite matrix presentation: entries are the
ordinary paths of A10, multiplication is matrix path composition,
and the differential is given by the displayed fixed matrices.
The cochain dimensions are

    degree       -2   -1    0    1    2
    dimension     5   40   70   40    5,

so D has total dimension160. These numbers follow directly from
dim Hom(U,U)=5, Hom(U,V)=Hom(V,U)=2 and Hom(V,V)=1. For example the
degree-zero sum is 1+40+29=70. No expanded allocation is required.

Since G already classically generates C, the tautological functor

    b_D:Perf D→C,  P↦P⊗^L_D W

is a derived Morita equivalence. In particular the representable
e_zD maps to Z and DOES have intrinsic class zero, by the induced
K0 isomorphism. One can also see this from the exact cone expression
Z=Cone(Y1→Y2), where [Y1]=[Y2], after applying RHom(W,-).
This is a concrete positive replacement removing section4's
preimage obstruction. The negative chain degrees, nonclosed maps
and actual differential in (6.1) are retained. Neither formality
nor nonformality is asserted.

It does not supply a periodic return by itself: choosing the inverse
Morita functor gives the identity on C, whose K0 action is not zero.
The remaining finite problem is a perfect C-C kernel Kappa with

    Kappa_*=0,  Z⊗^L_C Kappa≅Z[t].                       (6.2)

In the free mixed-Kronecker presentation of C, (6.2) amounts to two
perfect image complexes X,Y of zero class and four actual closed
maps A1,A2:X→Y of degree0 and B1,B2:X→Y of degree1, satisfying

    Cone(A1:Tw(X⊕Y,B1)→Tw(X⊕Y,B2))≅Z[t].                 (6.3)

No solution is claimed. This is a periodic ingredient question;
the established symmetry theorem for intrinsic adjunction tests on
C remains in force.

## Provenance and scope

The root requested whole-functor tests after the bounded two-cone
calculation, and subsequently requested a finite replacement if the
intrinsic preimage obstruction closed K10. Sections2--6 are the
constructing agent's new proofs. The inputs G,Z,K and the old L
vertex detector are preserved from the cited constructing notes.
No canonical files were edited and no independent audit was made.

## Canonical implications

The fixed K10 action excludes every shifted period of Z for arbitrary perfect input coefficients and all positive periods. The full160-dimensional dg end algebra removes that preimage obstruction; an actual zero-K0 return fixing Z remains open.
