# A realized higher flag passes the joint Euler tests

Date: 2026-10-14T20:58:56+09:00
Agent: assistant (pi)
Status: proved/agent; not independently audited or owner-checked.
Scope: an ordinary finite-dimensional candidate over F₂(q), an integer
augmentation Euler solution, equality of its regular Cartan row lattices,
and absence of an augmentation loop. No finite projective dimension or
finite regular injective dimension is established.

## 1. The actual construction

Retain the field k=F₂(q), ten-dimensional seed C, T_0=C⋉DC, and
E=T_0⊗T_0 from the
[controlled coefficient construction](2026-10-14-113757-controlled-tachikawa-coefficients-and-projective-free-bounds.md).
Write p=(f,f), order the E-vertices as 0=(e,e), 1=(e,f), 2=(f,e), p,
and put

    T=Cartan(E)=16K,
    K=[[4,2,2,1],[2,2,1,1],[2,1,2,1],[1,1,1,1]].

Fix an execution of that construction with its actual coefficient F_*,
twists q,q², branch maps, and comparison v_0:X_0→F_*X_0. Its correction
matrix is

    H_*=[[1,1,1,0],[1,0,0,2],[1,0,0,2],[0,2,2,-2]].

Adjoin the ACTUAL projective bimodule

    P_Z=⊕_(i,j) (Eε_i⊗_k ε_j E)^(Z_ij),
    Z=[[241451,301,301,0],
       [301,11,12,2],
       [301,12,12,2],
       [0,2,2,2]].                                    (1)

All multiplicities are nonnegative. Extend the two branch maps by zero
on P_Z and use (v_0,0) for the comparison. This gives F=F_*⊕P_Z and

    H=H_*+Z
     =[[241452,302,302,0],
       [302,11,12,4],
       [302,12,12,4],
       [0,4,4,0]],
    dimmat F=D_H=6T+THT.                              (2)

Rebuild, rather than retain the old source,

    Λ=[[E,0],[F,E]],       S=Λ⋉DΛ.

Use the same graph construction with this F and its retained maps to form
the left witness M*=S⊗_Λ Z_graph. Let N be the basic nonprojective part
of DM*, a RIGHT S-module, as in the inherited source. All subsequent
cosyzygies are right S-modules. Set

    n=478,       M=Ω_S^(-478)N,
    J=I_S(M),    C'=J/M,
    e=1-p_+-p_-,
    A=F(S,M,e).                                      (3)

Equivalently, use the actual monomorphism M→J to define

    A=End_(B^flat)((eS,0)⊕(J,k,i)),
    B^flat=[[S,0],[M,k]].

The new vertex is denoted f_A; k_ε is its augmentation simple. The
appearance of k in the new summand means that its endomorphisms act on M
by a scalar, not by an arbitrary endomorphism of M.

These are finitely many operations on finite-dimensional algebras and
modules. In particular

    dim E=400,
    dim F=5,023,981,920,
    dim Λ=5,023,982,720,
    dim S=10,047,965,440.                             (4)

The algebra A is finite-dimensional because it is the endomorphism algebra
of the displayed finite module. No size estimate for A is needed. This is
an ordinary algebra construction, not a dg-only object. The inherited
Tachikawa argument and its provenance are unchanged: the new projective
summands have zero extra branches and all graph and comparison maps are
retained. No homological assertion about A follows merely from that source
self-orthogonality.

## 2. Normalizing the Cartan calculation without losing its meaning

The actual source Cartan matrix is symmetric:

    B=[[2T,D_H],[D_H,2T]].

Let e also denote the six retained coordinate indices. If j is the
projective multiplicity column of J, and Ba=dimvec M, put

    c=B(j-a),       μ=Ba,
    C(j,a)=[[B_(e,e),c_e],[(Bj)_e^t,1+j^t c]].        (5)

This is the actual flag Cartan when j,a are the actual source columns.
We may calculate with convenient integer shifts of their retained
coordinates, but this needs the following argument.

**Normalization lemma.** Changing j_e by an integral column u, with a
fixed, changes (5) by the integral congruence

    C(j+u,a)=R_u C(j,a) R_u^t,
    R_u=[[I,0],[u^t,1]].

Here u is extended by zero on the omitted coordinates. This preserves
equality of the two integer Cartan row lattices. It also preserves
existence of an integer augmentation Euler row and its last coefficient:
if αC(j,a)=(0,...,0,1), the new row is αR_u^(-1).

Changing a_e by an integral column v instead gives

    C(j,a+v)=C(j,a)V_(-v),
    V_(-v)=[[I,-v],[0,1]].

The augmentation row is unchanged because its target row is fixed by
V_(-v). Once that target row belongs to L(C(j,a)), right multiplication
by V_(-v) preserves L(C(j,a)): it changes any integer row only by an
integer multiple of the last coordinate row. Moreover

    L((C(j,a)V_(-v))^t)=L(C(j,a)^t),

because the added factor on the left is unimodular. Thus equality of the
two row lattices is preserved by this second normalization as well,
provided augmentation Euler integrality has been established.

This proves the lemma in both directions. It does not identify a normalized
matrix with a new algebra's Cartan matrix; its entries may have either sign.

## 3. Two finite integer identities for the specified flag

For the actual source, the
[cosyzygy Euler identities](2026-10-14-082943-fourfold-augmentation-congruences-and-positive-coefficient-obstructions.md)
at n=3ℓ-2, ℓ=160, give the following normalized columns. Put

    r=(1,-2,-2,4)^t,       ν=r/16,
    j^0=(0,0,0,0;0,0,0,160)^t,
    a^0=(1/16,-1/8,-1/8,321/4;
         -1/16,1/8,1/8,319/4)^t.                    (6)

The actual j has the same two omitted coordinates as j^0. The actual a
has the same omitted coordinates as a^0, and their retained coordinates
differ integrally. Define the INTEGER matrix

    C^0=C(j^0,a^0),       μ^0=Ba^0

by (2), (5), and (6). The following rows give compact, directly checkable
identities over the integers:

    α=(-514560, 32357600, -31329120,
        8732200, 16948240, -50847280, 205441),

    γ=(10868534692, -683457126203, 661733574937,
       -184441501132, -357980672437, 1073996089463,
       -4339324160),

    α C^0=(0,0,0,0,0,0,1),
    γ C^0=((μ^0)_e^t,0).                             (7)

No module resolution is asserted in (7). Negative Euler coefficients are
allowed, and their integrality alone does not establish finite pd.

For each retained vertex, the difference between its injective and
projective rows in (5) is μ_i times the augmentation row. The difference
at the new vertex is -((μ^0)_e^t,0). Thus (7) puts every injective row
in the integer projective row lattice. Equal Smith factors for a matrix
and its transpose give equality of those lattices, including the singular
case, by the [Cartan-lattice lemma](2026-10-14-072344-cartan-lattices-close-the-initial-deletion-and-isolate-a-third-cosyzygy.md).
The normalization lemma transports both conclusions to the ACTUAL flag:

    k_ε has an integer projective Euler solution with χ=205441,
    L(C_A)=L(C_A^t).                                 (8)

In particular the previous regular Cartan obstruction does not exclude
this algebra. Equation (8) is not a proof of finite regular id.

One can also see the nonunit coefficient from small Schur calculations.
With G_+=D_H+2T and G_-=D_H-2T, put I={0,1,2} for their three retained
coordinates. Their I-blocks are invertible and

    (G_+)_(I,p)=(G_+)_(I,I)(-1/4,-3/2,5/2)^t,
    σ_+=32,       σ_-=16/205441.

In the n=3ℓ-2 stratum the augmentation Schur scalar is therefore

    1-ℓ(2ℓ+1)σ_-/4=1/205441.

The full identities (7), not just this final scalar, are the needed tests.

## 4. The actual augmentation ideal is idempotent

Here C'=M_(479). Its injective envelope is J_(479), whose omitted
multiplicities are zero because 479≡2 modulo3. Thus

    I_S(C')∈add(eS).                                 (9)

For any h:C'→J, injectivity of J extends h along C'→I_S(C'). The actual
scalar-zero endomorphism hπ:J→J, where π:J→C', consequently factors
through retained projectives, with the first map still annihilating M.
In the flag algebra this is a factorization through e.

All other entries of the augmentation ideal already factor through e.
Therefore

    ker ε=AeA,       (ker ε)²=ker ε,
    Ext_A^1(k_ε,k_ε)=0.                              (10)

The same argument proves (10) for any ordinary flag with
I_S(J/M)∈add(eS), regardless of self-orthogonality. It establishes the
actual product assertion, not just absence of a loop in a formal quiver.
It does not prove that AeA is stratifying or that k_ε is perfect.

## 5. What this input avoids, and what remains

The specified H is genuinely realized by (1), not an arbitrary integer
Cartan choice. It is not positive semidefinite: the principal submatrix
on 1,p has determinant -16. Its p-column (0,4,4,0)^t meets the
[modulo-eight mixed conditions](2026-10-14-114336-a-two-adic-mixed-test-closes-projective-free-flags.md),
and Z_pp=2 meets the
[forced projective-summand condition](2026-10-14-183445-projective-free-evaluation-fixes-the-distinguished-coefficient-column.md).
Its Euler coefficient satisfies

    205441≡1+4·160 (mod 16·160),

so the [Euler-coefficient residue obstruction](2026-10-14-182024-augmentation-euler-coefficients-and-regular-flag-residues.md)
is also avoided. The degree is 478≡10 modulo12, not the excluded
full-envelope stratum. Equations (8) and (10) establish the stronger
integral Cartan and actual augmentation-loop checks.

For the finite-side mechanism, set

    P=eS⊕J,       R=End_S(P),
    X=Hom_S(P,M)⊂R,       A=k·1_R+Ann_left,R(X).

The strengthened trace-pairing identification gives the same ordinary
flag without a generation hypothesis. It remains to establish

    p_0=pd((k_ε)_A)<∞,       q_0=pd(X_A)<∞,

and, for the strict-gap certificate, q_0>p_0. Then the
[unitizer theorem](2026-10-14-064004-a-finite-projective-dimension-gap-would-certify-the-unitizer.md)
would give id(_A A)≤q_0+1 and id(A_A)=∞. Neither of these finite projective
dimensions, their gap, nor a finite regular side has been proved.

## Canonical implications

There is now an ordinary realized input which passes both integral Cartan
tests, the forced-projective-summand test, and the actual no-loop test.
It is the first such specified input in this route. The earlier statement
that no added coefficient had passed the joint tests is no longer current.
The next substantive question is the actual augmentation and X resolutions,
not another augmentation-only Euler calculation.

The integer identities (7) are the finite proof certificate; no finite-field
module probe or bounded scan is used as evidence for them. The goal remains
open, and this unresolved candidate is not a GSC counterexample.
