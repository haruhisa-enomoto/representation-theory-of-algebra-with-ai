# Deformed epimorphism kernels for the enlarged common quotient

Date: 2026-09-09T14:49:09+09:00
Agent: /root/quotient_middle, with /root/quotient_middle/epi_audit; finalized by /root
Status: proved/agent; the full classification and filtered resolution were
independently audited, and /root checked the complete proof.

All modules are right modules; the rings here are commutative. Write X^∨
for Hom_k(X,k), distinguishing duality from the dimension D. Work over any
field, with m≥5, p=m−2, q=p+1, D=2p+1, and

    B=k[x,y]/(xy,x^p−y^q),  A=B^⊗m,
    u_s=x_s−y_s,  v_s=x_s^(p−1)+y_s^p,  σ_s=x_s^p=y_s^q.

Put Y=B/(x−y), R=Y^⊗m, Q=R/(rad R)², J=ker(A→Q),
U_i=B_i⊗Y_else, I_i=ker(A→U_i), and E'_i=ker(U_i→Q).
Every epimorphism J→E'_i is classified below, including its kernel
and the kernel's positive Ext into every polarized target C_h.

## 1. The conormal extension

The exact-zero-divisor pair (u_s,v_s) gives the alternating free resolution
of Y in factor s. The tensor resolution of U_i has first relations on the
generators u_s, s≠i, given by

    v_s e_s,  u_t e_s−u_s e_t.

Every coefficient lies in J: u_s∈J, and v_s∈rad²A since p≥3. Therefore
tensoring the presentation of I_i with A/J gives

    I_i/JI_i ≅ Q^(m−1).

In particular F_i=J/I_iJ, regarded as a U_i-module, has an exact sequence

    0 → Q^(m−1) → F_i → E'_i → 0,

and

    dim F_i = D·2^(m−1)+m²−m−2.

Every map J→U_i factors uniquely through F_i. Since U_i is symmetric,
dim Hom_A(J,U_i)=dim F_i.

## 2. An explicit dual basis for every map

Set Σ=∏_s σ_s and H=ann_A J. The Frobenius pairing identifies Q^∨ with H,
which has basis

    h_0=Σ,  h_t=v_t∏_{r≠t}σ_r  (1≤t≤m).

Indeed these elements are independent and annihilated by every u_s and
every y_a y_b, a≠b; these generate J. Their number is dim Q=m+1.
Let w_i=∏_{s≠i}v_s. Then ann_A(w_i)=I_i, H⊂w_iA, and

    U_i^∨ ≅ w_iA,  J^∨ ≅ A/H,  (E'_i)^∨ ≅ w_iA/H.

For s≠i define the following m+1 elements:

    δ_{s,0}=x_s^(p−1)∏_{r≠s}σ_r,
    δ_{s,s}=(x_s^(p−2)−y_s^(p−1))∏_{r≠s}σ_r,
    δ_{s,t}=x_s^(p−1)v_t∏_{r≠s,t}σ_r  (t≠s).

They satisfy

    u_s δ_{s,t}=h_t,  u_s δ_{s,0}=h_0,
    u_r δ_{s,t}=0  for r≠s,
    rad²(A)δ_{s,t}⊂H,  u_iδ_{s,t}=0.

Thus they lie in (H:I_i). Their classes are independent modulo w_iA:
applying each u_s reads off the independent h_t coefficients. The dimension
from §1 now gives the direct vector-space decomposition

    (H:I_i)/H = (w_iA/H) ⊕ span_k{δ_{s,t}+H:s≠i, t=0,1,…,m}.

This is the full map space Hom_A(J,U_i) under duality, not only a chosen
family. A map is the canonical quotient J→E'_i⊂U_i followed by
multiplication by a∈U_i, plus the correction corresponding to a linear
combination δ of the displayed elements.

Put W_i=ann_{U_i}(E'_i). It has dimension m+1 and Loewy length two.
Since u_iδ=0 and rad²A·δ⊂H, every correction has image in W_i. Thus every
map J→U_i in fact lands in E'_i. Moreover W_i⊂rad(E'_i): each explicit
socle-layer generator has at least three off-factor y variables and hence
is a radical multiple of one of the quadratic generators of E'_i.
Consequently the induced map J→E'_i is an epimorphism precisely when
a is a unit.

## 3. The kernels are genuine deformations

Normalize an epimorphism on the dual side to z=w_i+δ modulo H. This is
possible because the correction space is an A-submodule modulo H and the
canonical coefficient is a unit. Write T=∏_{s≠i}y_s and choose lifts

    A_0=σ_i T,  A_i=v_i T,
    A_t=σ_i T/y_t  (t≠i).

Then w_i A_t=h_t and every correction δ_{s,r} annihilates every A_t.
For the latter assertion, among the at least four off-factor indices there
is an index where δ contains σ and A_t contains y. Thus H⊂zA.

Write u_sδ=∑_{t=0}^m λ_{s,t}h_t and set

    a_s=∑_{t=0}^m λ_{s,t}A_t,  g_s=u_s−a_s  (s≠i).

Then zg_s=0. Every a_s belongs to the square-zero ideal S=(v_i)A;
v_i²=0 for p≥3. Put d_s=x_s^(p−2)−y_s^(p−1), so u_s d_s=v_s, and

    h'_s=v_s+a_s d_s.

Commutativity and a_s²=0 imply g_s h'_s=0. Tensor the alternating
complexes with differentials g_s,h'_s over all s≠i. This total complex F
is a free resolution of A/(g_s:s≠i). Here is a simultaneous proof which
does not assume independence of the coefficients a_s. Filter F by S:

    0 → SF → F → F/SF → 0.

Both SF and F/SF have precisely the original tensor differentials u_s,v_s,
because every perturbation lies in S and S²=0. Their coefficient modules
are v_iB_i⊗B_else and (B_i/v_iB_i)⊗B_else. The original tensor complex is
exact in positive degrees on each, by the field Künneth theorem. The long
exact homology sequence proves exactness of F in positive degrees and

    dim H_0(F)=dim U_i=D·2^(m−1).

On the other hand injectivity of the dual epimorphism gives
dim((zA+H)/H)=dim E'_i, and H⊂zA gives dim zA=dim U_i. Therefore

    ker(J→E'_i)=ann_A(z)=(g_s:s≠i).

This also proves that the kernel is an ideal of A with simple socle and
hence is indecomposable.

The deformation can be nontrivial as a module, not merely as an embedded
ideal. For example use δ=δ_{s,s}. The resulting annihilator differs from
I_i because δ∉w_iA. Since A is Frobenius,

    ann_A(ker f)=zA ≠ w_iA=ann_A(I_i).

Thus ker f is not isomorphic to I_i. The double-annihilator identity
makes this a distinction of abstract A-modules, independently of the
chosen embeddings of the ideals.

## 4. The polarized Ext vanishing survives every deformation

Let C_h=(B/x)_h⊗(B/y)_else. Every chosen A_t acts as zero on every C_h.
For t≠i this follows from the σ_i coefficient, which acts zero on both
B/x and B/y. For t=i, the product of off-i y variables contains a factor
whose index is different from h and hence acts zero. The factor v_i alone
does not act as zero on C_i. Thus every a_s and a_s d_s kills every C_h.

Applying Hom_A(−,C_h) to F therefore gives exactly the complex from the
original tensor resolution of U_i. The known polarized calculation
Ext_A^n(U_i,C_h)=0 for n>0 consequently gives

    Ext_A^n(A/ker f,C_h)=0  (n>0, every h),
    Ext_A^n(ker f,C_h)=0  (n>0, every h).

In particular every extension 0→C_i→K→ker f→0 splits.

Thus, even though arbitrary epimorphisms change the kernels, a common
kernel K from the prescribed omission diagram would have to be
C_i⊕ker f_i for every colour i. Each summand is indecomposable and the
C_i are pairwise nonisomorphic.
The kernel dimension D^m−D2^(m−1) exceeds dim C_i=(p+1)p^(m−1):
indeed D^(m−1)>p^(m−1)+2^(m−1) and D>p+1.
Krull–Schmidt gives a contradiction. The [local-parity argument](2026-09-09-144909-quotient-syzygies-and-maps-through-the-common-quotient.md)
also excludes every finite positive odd-Q middle with arbitrary maps,
without an epimorphism hypothesis.

For completeness, the kernel colours are themselves intrinsic. The element
x_i³ annihilates z_jA for j≠i and does not annihilate z_iA: it kills every
correction, kills v_i, and x_i³w_i≠0. Thus kernels associated to different
colours cannot be isomorphic either.

## Canonical implications

This proves `boundedness-counterexample:105`. The conormal module and
explicit epimorphism classification are reusable even though the common
middle J is excluded. The filtered resolution applies more generally
to arbitrary coefficients a_s in the square-zero ideal (v_i)A; its
Ext identification requires those coefficients to annihilate the target.
No Boundedness resolution, algebra computation or data output is claimed.
