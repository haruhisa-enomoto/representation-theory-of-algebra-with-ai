# A nonnilpotent ideal and all projective-bridge mirrors

Date: 2026-10-10T04:38:00+09:00
Construction proposal: /root, using I₀=Ae_UA rather than the nilpotent
quotient ideal.
Agent: /root/adjoint_construction for the return and seed calculation.
Status: proved/agent; not independently audited or owner-checked.
No QPA computation or enumeration.

## 1. The family

Use the [ordinary10 model](2026-10-10-033641-ordinary10-local40-and-mixed-degree-coefficient.md) and the [ideal-pairing formula](2026-10-10-043531-nilpotent-ideal-couplings-and-complete-mirror-symmetry.md).
Let A=A10, with traversal-order arrows a₁,a₂:U→V, b₁,b₂:V→U
and relations bⱼaᵢ=0. Put

    I₀=Ae_UA,       A/I₀=k at V.

This ideal is idempotent, not nilpotent. Its right and left module
decompositions are respectively

    (I₀)_A=P_U⊕S_U²,
    {}_A I₀=Ae_U⊕S_U².

Each generates the corresponding perfect category: the resolution
0→P_V²→P_U→S_U→0 puts P_V in their thick closures. Consequently

    Q₀=DI₀⊗_A^L−

and its right adjoint are conservative.

Choose any nonzero projective right module

    N=P_U^p⊕P_V^q,       p,q≥0,       p+q>0,

and set

    C=[[A,0],[N,k]],
    I=[[I₀,0],[NI₀,0]],
    E=C/I=[[k,0],[k^q,k]].                                     (1)

The quotient is the ordinary q-arrow Kronecker algebra (k×k when q=0).
It has finite global dimension. The algebra C has finite global
dimension too. The ordinary quotient-injective mirror

    R=End_(T(C))(T(C)⊕DE)

has dimension

    2(11+7p+3q)+3(2+q)=28+14p+9q.                              (2)

The proposed N=P_V case has dimension37; N=A=P_U⊕P_V has dimension51.
This note treats the whole family, rather than enumerating instances.

The ideal I is not a left generator in this family. Indeed, because
N is projective and L=NI₀,

    {}_C I=Ca⊗_A I₀,

where a selects A. Its thick closure is the proper induced copy
Ca⊗_A^L Perf(A). The right module I also has zero f component.
Thus this changes the earlier directional-generator construction;
the tensor return Q below is not assumed conservative.

## 2. The exact return through the projective evaluation cone

Let J:Perf(A)→Perf(C) be top inflation and a its left adjoint.
The return of the ordinary mirror is Q=DI⊗_C^L−. Its image lies in
J Perf(A). Put H=aQ, so Q=JH. The right ideal I has underlying
A-module I₀⊕NI₀, which contains the right generator I₀. Hence
DI generates J Perf(A), and Hʳ is conservative: the image of H on
the old C projectives already contains a generator DI₀ of Perf(A).

Write P=Hom_(A^op)(N,A), the corresponding left projective module.
Projectivity of N gives

    D(NI₀)=DI₀⊗_A P.

The actual multiplication pairing therefore identifies the return on
the A block as

    QJ=JK,
    K=Q₀ T_P,
    T_P(X)=cone(P⊗_k RHom_A(P,X) → X).                         (3)

The map is ordinary evaluation. It has not been replaced by a split
sum, and it can be nonzero even when the induced ideal has no new
annihilator column.

The integer

    d=dim_k End_A(P)=5p²+4pq+q²                              (4)

is at least1. If d>1, both T_P and its right adjoint are conservative.
If T_P(X)=0, put V=RHom(P,X). Evaluation gives X=P⊗V and then
V=RHom(P,P)⊗V; total cohomology dimensions force V=0 because d>1.
The right adjoint is

    T_Pʳ(X)=cone(X→ν_A P⊗RHom(P,X))[−1],

and the same argument uses RHom(P,ν_A P)=D End(P), also of total
dimension d. Since Q₀ and Q₀ʳ are conservative, K and Kʳ are
conservative in this case.

The only d=1 case is p=0,q=1. Then P=Ae_V is exceptional, and
T_P=L_P is left mutation. Its image is thick(S_U), an exceptional
one-object category. More precisely

    L_P(X)=S_U⊗RHom_A(ν_A⁻¹S_U,X),
    K(X)=Q₀(S_U)⊗RHom_A(ν_A⁻¹S_U,X).                           (5)

This rank-one functor is nonnilpotent. Apply Q₀ to the displayed
S_U resolution. The map S_U⁴→D P_U has rank1 with image its simple
socle. Splitting the three unused source copies gives

    Q₀(S_U)≅(D P_V)²⊕S_U³[1].                               (6)

Since L_P(S_U)=S_U, the recurrence coefficient in (5) contains
k³[1] as a direct summand, and is nonzero. Every nonzero rank-one
recurrence coefficient makes both the functor and its right adjoint
have kernel filtrations stabilized at1. Thus K and Kʳ have this
property also in the d=1 case.

## 3. The complete mirror has bounded mortal filtrations

From Q=JH and HJ=K, the actual iterates are

    Qⁿ=J K^(n−1)H,
    (Qʳ)ⁿ=Hʳ(Kʳ)^(n−1)Jʳ.                                  (7)

Both outside functors J and Hʳ are conservative. If d>1, (7) and
the conservativity of K,Kʳ give stabilization of both kernel
filtrations at1. If d=1, their stabilization at1 gives stabilization
of both Q and Qʳ kernel filtrations by exponent2.

Let B=[[C,0],[DE,E]] be the ordinary mirror's triangular base, and
let a_C,J_C be top restriction and inflation. Its complete tensor
functor and right adjoint are

    F=J_Ca_Cν_B,       Fʳ=ν_B⁻¹J_CJ_Cʳ.

Their iterates factor as

    Fʰ=J_C Q^(h−1)a_Cν_B,
    (Fʳ)ʰ=ν_B⁻¹J_C(Qʳ)^(h−1)J_Cʳ.

Therefore both full mirror kernel filtrations stabilize, by exponent2
when d>1 and by exponent3 in the exceptional d=1 case. Applying the
actual finite-stabilization unit/counit lemma proves equivalence of
the two complete regular tests. This passes through the whole F;
it does not assume that symmetry of the compressed K alone controls
the ordinary realization.

## 4. A surviving actual regular seed

The quotient-injective module DE contains the new simple S_f, which
is also the right C-injective D(Cf). Let its bottom mirror idempotent
be f₀. The actual evaluation used in its seed correction is an
isomorphism: DE⊗_C Cf=DE f identifies with the corresponding
D(f₀E) by the right injectivity of S_f. Thus its complete right
regular seed is exactly

    W₀=a_Cν_B²(Bf₀)=ν_C(Cf).                                  (8)

This remains true when the E vertex is not isolated. It is an
individual direct summand of the full right seed W.

For its forward orbit, let L_A=Ca⊗_A^L−. The induced-ideal identity
I=L_A(I₀), Serre duality, and the left adjoint
L_A^L=ν_A⁻¹aν_C give the actual factorization

    Q=J Q₀ν_A⁻¹aν_C.                                         (9)

Indeed D(QX)=RHom_C(X,L_A I₀), and moving across this left adjoint
gives D(Q₀ν_A⁻¹aν_C X). The right C-action on I factors through A,
which supplies J on the output.

The projective Euler matrix of A is

    H_A=[[5,2],[2,1]],

so ν_A acts identically on K0. Write w=(p,q)ᵗ. The dimension row
of N is wᵗH_A, and the C-projective Euler matrix is

    H_C=[[H_A,0],[wᵗH_A,1]].

Its Serre matrix has top-left block Id, top-right column w, and
bottom-right entry1−d. It follows that

    [aν_C²(Cf)]=(2−d)w.                                      (10)

The possible integers (4) never equal2: if p≥1 then d≥5, and if
p=0 then d=q². Furthermore

    (Q₀)_*=[[1,2],[0,−4]],                                    (11)

because Q₀(Ae_U)=D P_U and Q₀(Ae_V)=S_U². This matrix is
invertible over Q. Equations (8)–(11) give

    [aQW₀]=(2−d)(Q₀)_*w≠0.                                  (12)

If d>1, the conservative K keeps this nonzero seed nonzero through
all further powers in (7). If d=1, then w=(0,1), the class in (12)
is (2,−4), and the rank-one return has matrix

    K_*=[[-3,0],[8,0]].

Its successive values on (2,−4) are nonzero, with nonzero recurrent
eigenvalue−3. Thus the actual seed W₀ survives all Q powers in
this case as well.

## 5. Both regular sides and the corrected opposite seed

The complete ordinary criteria retain

    W=a_Cν_B²(Bf_E),
    Z=J_Cʳν_B⁻¹(Bf_E)=ν_Ca_Cν_B⁻²(Bf_E).

Finiteness on the right means some Q power kills W; finiteness on
the left means some Qʳ power kills Z. Section4 gives an actual
summand of W that survives every power, so the right regular
dimension is infinite. Section3 proves symmetry through the full
F-unit/counit and bounded mortal filtrations. Therefore no Qʳ power
kills the corrected Z either, and

    id(R_R)=id({}_R R)=∞

throughout the family (1), over every field.

This closes every projective N with L=NI₀ in this nonnilpotent
A10 construction. It does not treat nonprojective N, or a larger
submodule L strictly containing NI₀. Those changes alter the actual
evaluation cone and its regular-seed orbit; they are not instances
to which the projective factorization (3) can simply be reapplied.
