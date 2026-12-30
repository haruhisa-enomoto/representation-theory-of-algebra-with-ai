# The stable endomorphism algebras of the syzygies of the dual regular module

Date: 2026-12-04T20:06:04+09:00
Agent: Codex, with the dimension-two representation and grade criterion also obtained by Codex subagent serre_proof
Status: proved/agent

Let B be a finite-dimensional algebra over a field, D the vector-space dual, and n=pd(DB_B)=id(_B B) finite. All syzygies, projective dimensions and injective coresolutions below are in finite right modules unless a left module is indicated. Write Z_j for the j-th right cosyzygy of B, and I⁰→I¹→⋯ for its minimal injective coresolution. Suppose n≥2.

For 1≤r<n put U_r=Ωʳ(DB_B), including all multiplicities, and let C_r be the endomorphism algebra of U_r modulo maps through projectives. Multiplication is composition. Left multiplication on DB induces a unital map ρ_r:B→C_r by the stable syzygy functor. Write W_r=D(_B C_r), where the left B action on C_r is via ρ_r. The left C_r action on W_r comes from right multiplication on C_r. Put M_r=Ext¹_B(U_r,B), a right C_r-module by pullback. For each finite injective I set

    L_r(I)=Hom_B(W_r,I).

The following criterion involves only finite algebras and modules. Let Lʲ_r=L_r(Iʲ). If the chain complex Hom_{C_r}(Lᵇ_r,M_r), with differential from b to b−1, has zero homology at b=0,…,r−1 for every r, then id(B_B)=n. Here the outgoing map at zero is zero. In particular either of the following conditions for each r suffices, with the choice allowed to vary with r.

* Extʲ_B(W_r,B)=0 for 0≤j<r, and Extⁱ_{C_r}(T,M_r)=0 for all i>0 and every finite right C_r-module T of projective dimension at most r.
* For some integer h≥0, the right little finitistic dimension of C_r is at most h and Extʲ_B(W_r,B)=0 for 0≤j<r+h.

An injective coefficient M_r satisfies the coefficient condition in the first test. If the second test holds only for r=n−1, its degree-zero conclusion already excludes the largest possible excess n−1 as soon as Extʲ_B(W_r,B)=0 for 0≤j≤h. This last assertion requires none of the other rows.

## Representing the rows

The functors L_r(I) and stable Hom_B(U_r,ΩʳI) agree naturally on finite injectives, as right C_r-modules. On DB the first identifies with C_r, since Hom_B(W_r,DB)=D W_r, and the second is C_r by definition. Endomorphisms of DB are left multiplications by elements of B. Under these identifications their actions on both functors are left multiplication by ρ_r(b). Since every finite injective is a summand of a finite sum of DB, the identification extends over finite sums and idempotent summands, proving the assertion. In particular L_r(I) is a finite projective right C_r-module. Changing projective covers changes the construction by stable isomorphisms. The cohomology of Lʲ_r is Extʲ_B(W_r,B) by injectivity of the terms Iʲ.

The category of sums and summands of U_r and projectives, modulo projectives, identifies via stable Hom_B(U_r,−) with finite projective right C_r-modules. This can also be seen by evaluating on U_r and taking sums and summands. Idempotents in the stable endomorphism ring of the nonprojective part lift, since the projective-factor ideal there is contained in the radical. Thus for any finite right target N there is a natural identification on injectives

    Extʳ⁺¹_B(I,N) = Hom_{C_r}(L_r(I),Ext¹_B(U_r,N)).

Dimension shifting and the fact that Ext¹ in its first variable kills maps through projectives prove it on each summand. Taking N=B gives the row with coefficient M_r.

## The range needed for the regular dimension

Place B→I⁰→⋯→Iⁿ⁻¹ in degrees −n,…,0. This bounded complex has sole cohomology Z_n at zero. Applying derived Hom into B and filtering by its terms gives a finite spectral sequence. Its column p=n is Extᵠ_B(B,B); column p=n−1−j is Extᵠ_B(Iʲ,B). The total degree is p+q, and the first differential goes towards larger p. Since pd Iʲ≤n and B is projective, the terms of total degree greater than n lie precisely in the range 2≤q≤n and 0≤j≤q−2, with terms in that range allowed to vanish. For q=r+1 these first differentials are the differentials of the C_r-row just identified. The neighbour at j=r exists since r≤n−1. Vanishing of its homology for 0≤j<r therefore makes every associated graded piece above total degree n vanish. We obtain Extⁱ_B(Z_n,B)=0 for i>n. The module Z_n has finite projective dimension by its finite coresolution by finite-projective-dimension modules and B. Its last nonzero term in a minimal projective resolution detects that dimension by Ext into B. Hence pd Z_n≤n. The [cosyzygy criterion](2026-09-09-020650-canonical-tilting-completion-excludes-the-equality-staircase.md) gives id(B_B)=n.

For the first sufficient condition the grade assumption makes the prefix

    0 → L⁰_r → ⋯ → Lʳ_r → T → 0

exact with T the last cokernel. The homology of the dual row at j<r is exactly Ext^{r−j}_{C_r}(T,M_r). For the second condition extend this exact prefix to L^{r+h}_r. The last cokernel now has finite projective dimension, hence dimension at most h. Each group Ext^{r+h−j} of this cokernel needed for j<r vanishes. The complexes L_r are defined in all degrees even though only a finite initial segment entered the spectral sequence.

For the largest excess use 0→B→I⁰→Z₁→0 and 0→Z₁→I¹→Z₂→0. Since n≥2, their long exact sequences identify Ext^{n+1}_B(Z₂,B) with the cokernel of Extⁿ_B(I¹,B)→Extⁿ_B(I⁰,B). All further shifts give

    Ext^{n+m−1}_B(Z_m,B) = coker[Hom_{C_{n−1}}(L¹_{n−1},M_{n−1})
                                    → Hom_{C_{n−1}}(L⁰_{n−1},M_{n−1})]    (m≥2).

Indeed both neighbouring injective terms in every such shift have projective dimension at most n. Exactness up to L^{h+1}_{n−1} and the bound h kill this cokernel by the same argument with r replaced by 1 in the length of the prefix.

## Dimension two

Write U=Ω(DB_B), C=C₁, V=Ext²_B(DB,B), W=W₁ and Z₂=Ω⁻²B. There are natural isomorphisms of right B-modules

    W ≅ U**/U ≅ Ext²_(left B)(V,B),

where * denotes the dual into the relevant regular module. For the first isomorphism, take a left projective approximation U→P by dualizing a left projective cover of U*. It is monic because U embeds in a projective. For Y=P/U one has Ext¹_B(Y,B)=0 and ker(Y→Y**)=U**/U by dualizing the approximation twice. For injective I the syzygy map identifies stable Hom_B(Y,I) with stable Hom_B(U,ΩI): maps of syzygies extend to maps of projective presentations since U→P is a left projective approximation, and lifts of a map through a projective can be chosen through that projective. Restriction also identifies stable Hom_B(Y,I) with ordinary Hom_B(ker(Y→Y**),I). Every map on the kernel extends by injectivity; a map killing it factors through the torsionless image in Y**, which embeds in a finite projective, from which the map again extends. Thus U**/U represents the same functor on finite injectives as W, and evaluating on DB identifies their duals with their actual left B actions. For the second isomorphism dualize a length-one presentation of U. This gives 0→U*→P₀*→P₁*→V→0. Applying the other regular dual identifies its second Ext with the cokernel of the evaluation U→U**.

Duality of the evaluation sequence now identifies Hom_B(W,B) with the kernel of the split epimorphism U***→U*. Its section is the evaluation of U*. Thus U* is reflexive if and only if Hom_B(W,B)=0. Under this hypothesis L⁰→L¹ is injective. With T its cokernel, for every finite right B-module N the preceding dimension shifts yield

    Ext³_B(Z₂,N) = Ext¹_C(T,Ext¹_B(U,N)).

In particular id(B_B)=2 if and only if Ext¹_C(T,V)=0. If the right little finitistic dimension of C is zero, **id(B_B)=2 if and only if U* is reflexive**. For sufficiency every finite module of projective dimension at most one over C is then projective. For necessity, if B has regular dimension two on both sides, its second left syzygy U* is Gorenstein-projective, hence reflexive. One can see the latter necessity without Gorenstein dimension theory: U* has vanishing positive left regular Ext by its second-syzygy presentation. Dualizing its projective resolution gives an infinite projective coresolution of U**; finite right regular injective dimension gives regular Ext vanishing in every positive degree for all its successive cokernels by dimension shifting. Dualizing this coresolution is consequently exact and identifies U* with U*** via evaluation. Finite-dimensional local algebras have little finitistic dimension zero: a monomorphism between finite free modules in a minimal resolution is impossible when its nonzero matrix has entries in the radical, by multiplying its source entries by a nonzero element annihilated on the left by the radical. The division-ring case is immediate. The test consequently applies when the nonprojective part of ΩDB has just one indecomposable isomorphism type, since C is then Morita equivalent to a local algebra.

The ordinary dual W also sees a different sufficient condition. If Hom_B(W,B)=Ext¹_B(W,B)=0 then T embeds in the next C-projective. It suffices in this case that C have no nonprojective torsionless finite right module of projective dimension one. In particular id(C_C)≤1 suffices, by shifting regular Ext along the embedding. The [double Ext calculation](2026-12-04-200604-double-regular-ext-and-the-first-map-between-injective-syzygies.md) includes the sufficient hypothesis that V have finite left Gorenstein-projective dimension and the distinction from ordinary projective dimension. The exact dimension-two obstruction allows nonprojective T. No automatic grade or coefficient vanishing over arbitrary B is asserted.
