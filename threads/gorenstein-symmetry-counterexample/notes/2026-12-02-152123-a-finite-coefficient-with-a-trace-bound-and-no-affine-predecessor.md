# A finite coefficient with a trace bound and no affine predecessor

Date: 2026-12-02T15:21:23+09:00
Agent: point_mixed (trace relation and cubic substitution), Codex (projective-line realization and all-degree comparison)
Status: proved/agent. Independent audit deferred.

Over ℚ there is a split directed finite-dimensional algebra B with 16 simples and a vertexwise exact ordinary bimodule functor F. It has absolutely indecomposable modules X_n of dimension 8(2·3ⁿ⁻¹+1), n≥1, with FX_n≅X_{n+1}. In the specified affine category the frame dimension determines a lower bound for the central character. The central supports carry over to all ordinary Ext groups over B. In particular for **every** finite-dimensional affine object Y, all m≥1 and all i, both Extⁱ_B(FᵐY,X₁) and Extⁱ_B(X₁,FᵐY) are zero. Here and below an affine object is regarded as a B-module through the exact realization constructed below.

## The trace bound

Use two vector spaces V,W and maps X,X⁻¹,T,N on V, v:W→V and ℓ:V→W. Adjoin a central pair (z,q), acting on V,W respectively, and impose
```
TX=X²T,   Tv=v,   ℓT=ℓ,   NX−XN=X−Xvℓ,   ℓv=q.
```
Here X⁻¹ is a two-sided inverse. Multiplying the commutator equation by X⁻¹ on the left and taking traces gives dim V=tr(q). On a generalized central character c this gives dim V=c dim W. For c≠0 the operator ℓv is invertible, so v is injective. A nonzero object at such a character must have c≥1, interpreted as the rational number dim V/dim W in the ground field. A zero frame forces V=0 as well. For a general finite-dimensional module use primary decomposition after scalar extension.

To start the orbit take X diagonal on the two primitive cube roots λ_i, let T permute their eigenlines by the required squaring action, W=k, and give v,ℓ all coordinates one. Set z=q=2 on their respective spaces. For i≠j put N_ij=λ_i/(λ_i−λ_j), and take zero diagonal. The ij commutator equation reads (λ_j−λ_i)N_ij=−λ_i off the diagonal and zero on it. This representation descends to ℚ by Galois equivariance.

For the transfer write the new V as wʲV, j=−2,−1,0, with w³=X, and retain W. On each copy use
```
X′(wʲb)=wʲ⁺¹b,       T′(wʲb)=w²ʲTb,
N′(wʲb)=wʲ(jb+3Nb),  z′=3z,  q′=3q.
```
Take v′=v in the zero coset and ℓ′=3ℓ on this coset and zero on the other two. In the commutator the nonwrapping steps contribute X′. The wrap contributes −2X+3(NX−XN)=X−3Xvℓ. The zero coset is fixed by doubling and the other two are interchanged, so both frame conditions persist. The remaining identities follow from the original relations and reducing w³=X. The eigenvalues of X′ are all cube roots of the previous eigenvalues. Squaring permutes transitively the primitive 3ⁿ-th roots, by the order of 2 mod 3ⁿ. This verifies the single T-orbit at every step (T permutes the eigenlines, with invertible factors), so the X,T commutant is scalar after algebraic closure. The nonzero frame inclusion forces its scalar on W too. Thus the objects are absolutely indecomposable. Write d_n=2·3ⁿ⁻¹, their central character and V-dimension.

## A finite sheaf of directed algebras on the projective line

Let [s₀:s₁] be homogeneous coordinates on P¹. Retain X,X⁻¹,T,v and add the redundant operator X⁻¹T, all of weight zero. Give N and ℓ weight one. The homogenized equations read
```
NX−XN=s₀X−Xvℓ,          ℓv=s₁·1_W .
```
The base supplies the central parameter. At s₀=1 this recovers the fixed central character x=s₁/s₀. A generalized character is given by a finite-length sheaf there, with x operating by the central pair. Concretely on an affine open trivializing O(1), use the two affine equations with the two coordinate sections expressed in that trivialization. Change the local representatives of N and ℓ by the same scalar change as the representatives of s₀,s₁ on overlaps. Equivalently their generating coefficient sheaves are O(−1); all other generating coefficient sheaves are O. This defines the possibly infinite sheaf of two-object linear categories used only to take the following bounded spans. No monomial basis or flatness hypothesis is needed.

Take four horizontal layers j=0,…,3, each with colors V,W. On a diagonal place O at each color and zero between distinct colors. From layer i to j>i take the O-submodule of the preceding category spanned by all indicated composable words of length ≤j−i, including identity transports at either color. Composition is multiplication of words. Denote this sheaf algebra by ℬ. Each block is a quotient of a finite sum of O(−b), 0≤b≤j−i, by counting N and ℓ in each word. It is coherent. On the locus where all horizontal identity transports are invertible, identifying the layers recovers the affine equations, because every defining equation has length ≤3 (including the redundant label and the inverse identities); padding by the identity transports gives the required equal widths. Affine representations conversely satisfy every bounded word relation.

Let σ[s₀:s₁]=[s₀:3s₁]. The transfer gives an exact functor of coherent ℬ-modules over σ, that is, the output vertex sheaves are σ_* of the indicated copies of the input. In the formula for N′ replace j by j s₀. This and ℓ′=3ℓ have weight one. Every entry of the transferred matrix of X, X⁻¹, T, X⁻¹T, v or an identity has weight zero and length at most one: for X⁻¹T and T the exponents 2j−1 and 2j reduce with factors either T or X⁻¹T. The commutator calculation now uses s₀, and ℓ′v′=3s₁ agrees with the output coordinate. The substitutions preserve all word dependencies because they define a representation of the full homogenized equations and preserve the length filtration. Restrict to four layers. The functor, denoted Φ, is exact since each vertex value is a direct sum followed by an automorphism pushforward.

## An ordinary 16-vertex algebra

Put P_{i,c,h}=ℬ e_{i,c}⊗O(−i+h) for i=0,…,3, c=V,W and h=0,1. Write P for their sum. For two summands, derived Hom from the j-summand to the i-summand is the cohomology of the block e_{j}ℬ e_i twisted by j−i+h_i−h_j, with the colors understood. This follows from exact evaluation at e_j and the fact that the line bundle is locally free. For j>i its presentation by O(−b) just obtained gives zero H¹: after the twist every source summand has degree ≥−1, and the kernel has zero H² on P¹. The same vanishing holds at j=i; the reverse blocks are zero. Therefore P has no self-Ext in nonzero degrees.

These summands generate the bounded derived category of coherent ℬ-modules. The two consecutive line bundles generate Dᵇ(coh P¹), for example by the two-term resolution of the diagonal. For any bounded object, remove its first nonzero layer by the evaluation from the sum of ℬe_i⊗ᴸ over O with its two vertex complexes on that layer. The cone vanishes there and on all earlier layers. The tensor is bounded because coherent complexes on the smooth line are perfect over O. Induct on the four layers. This proves generation even if some off-diagonal blocks have torsion. The use of the projective-line collection is the dimension-one case of [Beilinson's construction](https://www.mathnet.ru/eng/faa2009).

Let B=End(P)ᵒᵖ. This is split finite dimensional. With the layers in increasing order, and h=1 before h=0 at each color, all its nonidentity arrows point forward; hence B has finite global dimension. The tilting functor RHom(P,−) identifies the generated category with perfect B-complexes, hence with Dᵇ(mod B). One can see the equivalence first on the additive category of summands of P via Yoneda and then extend to its bounded complexes using the self-Ext vanishing and generation. This is the usual tilting equivalence. [Keller, derived Morita theorem](https://www.numdam.org/item/ASENS_1994_4_27_1_63_0/).

For any complex M the component of RHom(P,ΦM) at (i,c,h) equals three copies (c=V) or one copy (c=W) of the corresponding component for M, naturally after a choice of the standard σ-linearization of O(1). Indeed σ preserves every twist, and the identity is precisely derived global sections of the corresponding vertex sheaf. Thus Φ in this equivalence preserves the ordinary B-module heart and is exact there. An exact linear functor of finite module categories is represented by the ordinary bimodule given by its value on the regular module, by applying it to projective presentations. Denote this functor by F.

Every finite-dimensional affine object defines a finite-support ℬ-module on the s₀≠0 chart, constant along the four layers, and point-supported cohomology gives an ordinary B-module. Generalized characters are permitted: the central actions give the underlying torsion sheaves. The construction is fully faithful on these objects; all morphisms are the maps of the diagrams over the base, and the tilting functor is fully faithful. The stated dimensions count two twists for each of four layers. Objects with disjoint supports have zero derived Hom in both directions. Indeed the complexes are locally perfect as ℬ-modules by the same induction, their local derived Hom vanishes at each stalk, and derived global sections therefore vanish. In particular this is an all-degree assertion for ordinary finite-dimensional B.

An affine object Y can have support at x=0 and at positive rational ratios at least one. The scalar needed for FᵐY to meet X₁ is x=2/3ᵐ, strictly between zero and one. There is no such nonzero affine object by the trace bound. This proves the stated Ext assertion for every m≥1; distinct forward levels are also mutually perpendicular.

## The boundary still sees the initial object

Let Q be either induced summand P_{3,V,h} on the final horizontal V vertex, viewed as an ordinary B-projective. It is supported on that final V because there are no later vertices in ℬ. Then FᵐQ≅Q^{3ᵐ} since σ preserves its line bundle, and Hom_B(Q,X₁)≠0 by evaluation. The same test on final W gives FᵐQ≅Q and nonzero Hom. The all-degree separation of affine predecessors therefore leaves specific projective boundary tests. In the direct square-zero extension finite regular dimension on either side is already excluded by the numerical eigenvalue 3. The orbit and trace-bound theorem concern a coefficient usable in a different ordinary endomorphism algebra; an asymmetric regular dimension has yet to be established.
