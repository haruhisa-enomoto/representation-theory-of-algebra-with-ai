# Removing an auxiliary block and a rational ARC algebra of dimension 816

Date: 2026-12-05T13:21:22+09:00
Agents: asymmetry sprint agent (removal of the auxiliary block, tilting object, singularity functors and finite verifier), Codex lead (quotient of the relative coefficient and its evaluated class).
Status: proved/agent. Independent audit and owner check are outstanding.

There is an 816-dimensional split basic algebra Γ over ℚ with eleven simples and a finite nonprojective left module N with Extⁿ_Γ(N,N⊕Γ)=0 for every n>0. We construct Γ as a corner of an endomorphism algebra of explicit two-term complexes. We use left modules. The bimodule products have the conventions of the [seven-dimensional seed and four-block construction](2026-12-05-125843-a-seven-dimensional-extension-and-a-1128-dimensional-arc-algebra.md).

## Restricting the right action of the connecting bimodule

Use A of dimension seven, B=A⊗A, the source simple S at p=pp, and E=B⊗D, where D=ℚ[z]/z². Set q=1−p and T=B/Bp. The multiplication map identifies the ideal Bp with the projective bimodule Bp⊗pB because pB=ℚp. The quotient T identifies with Bq as a left B-module and with qBq as an algebra. It is projective on the left and has right projective dimension at most one. For every B-bimodule L the tensor L⊗_B T identifies on the left with Lq. Its right action is the action of the quotient B/Bp.

Let 0→T→J₀→G₀→0 denote the earlier extension, with dim G₀=112 and G₀ projective on each side. Tensor it on the right by T. Left projectivity of T and T⊗_B T=T give the new exact sequence

    0 → T → J → G → 0,        G=G₀⊗_B T,       J=J₀⊗_B T.

The original endpoint computation gives pG₀=0 and dim G₀p=40, so pG=0 and dim G=72. The summand G₀q is projective on the left. As a right B-module G is a summand of a finite sum of copies of T and has projective dimension at most one. The extension gives the same side bounds for J.

In the four-block construction keep R₁=E, use R₂=G⊗_B E and use the new extension J→G on the arrow 24. The marked E-module remains X=S⊗D/(z). We give the change to the all-degree calculation. In Dᵇ(B) the cone of S→T⊗ᴸ_B S is the shifted projective Bp[1]. Tensoring this map by G₀ preserves the property of having perfect cone since G₀ is projective on each side. Tensoring by T gives an isomorphism because T⊗ᴸ_B T=T. Naturality of the original extension boundary now identifies the new evaluated map G⊗ᴸ_B S→(T⊗ᴸ_B S)[1], in the singularity category, with the original nonzero degree-three map out of G₀⊗_B S. In particular the comparison group is still Hom_Dsg(B)(S,S[3+n]) and the scalar branches have the same nonzero value. Their agreement in the bounded derived category supplies the diagonal lift as before.

All the bimodules remain perfect on each incident side. In either triangular patch the usual resolution by induction from the first block and inclusion from the second shows that the interpatch coefficient F is perfect separately on the two patch sides: all its diagonal components have finite projective dimension, and each patch coefficient is separately perfect. In this application the source components occurring in an induced term have finite projective resolutions, so the derived tensor with the patch coefficient on those terms is perfect on the target. In the test of the inflated marks against their regular patches, the only new source tested over B is G⊗ᴸ_B S. Its regular-target Hom is bounded above by the triangle from G₀⊗S and G₀p, a B-projective. For the other sources the original bounds apply. The outer cone therefore has bounded regular-target Hom, as in the earlier proof. The unchanged twist calculation gives a bounded complex Z, nonzero in Dsg(Λ), with Hom_Dsg(Λ)(Z,Z[n])=0 for all n>0. Its first-patch component is (X,0), so e₂Z=0.

Here eᵢ denotes a whole diagonal block. We use Hom(Λeᵢ,Λeⱼ)=eᵢΛeⱼ.

## The two-term summands

For each v∈{ee,ep,pe,pp} write Pᵢᵥ for Λeᵢᵥ. Set Pᵢ=⊕ᵥPᵢᵥ. Define

    Qᵥ = [ P₂ᵥ² → P₁ᵥ ]

in degrees −1 and 0. Its entries at the arrow 12 are 1 and z, each restricted to v. They give the counit Λe₂⊗_B e₂P₁ᵥ→P₁ᵥ. Write Q=⊕Qᵥ. The complex Qᵥ is induction from the first patch of the inflated projective Eeᵥ. Since e₂Q=0 in the derived category, applying Hom to its defining triangle gives RHom(Q,Q)=E in degree zero, with multiplication in our path convention. Its Hom to P₃ and P₄ vanishes in every degree. For the two other directions the projective source evaluates its component and gives

    RHom(P₃,Q) = E ⊕ E_σ,
    RHom(P₄,Q) = (T⊗D)[1].

The first formula follows because e₃P₂=0. For the second the two-term complex is J⊗D→G⊗D induced by h, and its only cohomology is its kernel in degree −1. These identifications respect the individual diagonal idempotents.

Let αᵥ:P₃ᵥ→Qᵥ² be the two maps into degree zero given by the two copies of the unit at v at the arrow 13. Define Cᵥ=Cone(αᵥ) and C=⊕Cᵥ. Thus Cᵥ has P₂ᵥ⁴⊕P₃ᵥ in degree −1 and P₁ᵥ² in degree zero. Precomposition with α induces an isomorphism Hom(Q²,Q)→Hom(P₃,Q), since the two branches are free rank-one copies over the first E and σ is an automorphism fixing v. The Hom triangle gives RHom(C,Q)=0. It also gives RHom(Q,C)=RHom(Q,Q²), concentrated in degree zero. Applying Hom(C,−) and then Hom(−,P₃) to the triangle gives natural identifications Hom(C,C[n])≅Hom(C,P₃[n+1])≅Hom(P₃,P₃[n]) in every degree. These preserve the diagonal algebra, since taking the connecting maps identifies composition with composition on the P₃ summands.

Finally RHom(Q,P₄)=RHom(C,P₄)=0. The triangle defining C gives a short exact sequence

    0 → (T⊗D)² → Hom(P₄[1],C) → G⊗D → 0.

It gives zero Hom from P₄[1] to any other shift of C. The same degree-zero concentration holds from P₄[1] to Q, where the Hom is T⊗D. Hence K=Q⊕C⊕P₄[1] has Hom(K,K[n])=0 for every n≠0. Define the ordinary algebra H=End_{Kᵇ(proj Λ)}(K)ᵒᵖ. Homotopy classes of the displayed explicit matrices, with the usual composition, specify its full multiplication.

## Passage to the singularity category

Write DΛ for the unbounded derived category of all left Λ-modules and let U consist of the complexes Y with e₂Y acyclic. It is closed under cones, shifts, summands and coproducts. For a Λ-projective P define L(P)=Cone(Λe₂⊗_B e₂P→P). Each e₂P is B-projective, since e₂Λ=E⊕B is free over B. Each L(P) is therefore compact and lies in U. For all Y∈U the induced map RHom(L(P),Y)→RHom(P,Y) is an isomorphism by the induction adjunction. The L(P) consequently form compact generators for U. On the four respective blocks they give Q,0,P₃,P₄. The cones defining C show that K also compactly generates U. The dg endomorphism algebra of K has homology only in degree zero, hence is quasi-isomorphic to Hᵒᵖ by good truncation. Derived Morita theory gives an equivalence J:D(H)→U inside DΛ. This uses the compact-generator theorem for algebraic triangulated categories. [Keller, *On differential graded categories*, §3.6, Theorem 3.8](https://arxiv.org/abs/math/0601185v5). Its right adjoint on DΛ is Φ=RHom_Λ(K,−), interpreted across the dg quasi-isomorphism, and ΦJ is the identity.

Both functors preserve bounded finite-dimensional cohomology. For Φ this follows from the bounded finite-projective terms of K. For J use RHom(P,JY)=RHom(L(P),JY)=RHom_H(ΦL(P),Y) for each primitive P. Here ΦL(P) is H-perfect, so its Hom to Y has bounded finite-dimensional cohomology when Y does. The finite sum of the P detects bounded finite-dimensional cohomology over Λ. J sends perfects to perfects because JH=K is Λ-perfect.

To prove that Φ sends perfects to perfects let H₂(N)=RHom_B(e₂Λ,N), the right adjoint to e₂. The counit e₂H₂(N)→N is an isomorphism. The map P→H₂(e₂P) has a fiber P′ in U. Applying Hom(K,−) annihilates H₂(e₂P), because e₂K=0. It suffices to prove P′ is compact. The module H₂(B) has first-patch components Hom_B(E,B)≅E and B, with zero components on the second patch. The displayed isomorphism of left E-modules follows by pairing the dual numbers with the coefficient of z. Both components are projective on their individual diagonals and R₁=E is left B-projective, so the ordinary projective resolution of a module over a triangular algebra shows H₂(B) is perfect over the first patch. Inflating it to Λ still gives a perfect object. Indeed the correction in the outer inflation triangle is the tensor of the target-perfect interpatch coefficient with a perfect first-patch resolution. As e₂P is B-projective, H₂(e₂P) and hence P′ are Λ-perfect. Thus P′ is compact in U and lies in thick(K), which proves ΦP is H-perfect.

The bounded adjoint functors J and Φ now descend to functors on singularity categories, and their unit remains an isomorphism. In particular J is fully faithful on singularity categories. The original cone Z belongs to U. Its first-patch component is precisely the inflated mark (X,0), since the target-patch vector in its cone evaluates to zero on the first patch. Let Y=ΦZ, so JY=Z. The singular image of Y is nonzero, and Hom_Dsg(H)(Y,Y[n])=0 for n>0. Moreover Hom(Y,H[n])=Hom(Z,K[n]) vanishes for all sufficiently large n by perfectness of K and the regular-target bound for Z. A sufficiently high projective syzygy M of Y is a finite module with Extⁿ_H(M,H)=0 for n>0, by dimension shifting. It represents a shift of Y in Dsg(H). The stable syzygy comparison on the regular Ext-orthogonal identifies Extⁿ_H(M,M) with Hom_Dsg(H)(M,M[n]) for n>0. This yields all positive self-Ext vanishings and proves that M is nonprojective.

## Dimensions and deletion

The diagonal dimensions of H are 98,98,49. Its three off-diagonal dimensions are 196, dim(T⊗D)=80, and dim(G⊗D)+2 dim(T⊗D). For G of dimension 72 this gives dim H=825. For the original 112-dimensional G it gives 905. Since pT=pG=0 and pB=ℚp, the H-row of P₄,pp[1] is a single scalar. The corresponding left simple is injective. Every positive projective term of a minimal resolution of M avoids this vertex, because multiplicities are dimensions of Ext to its simple. Replace M by ΩM if necessary to start the entire resolution in the retained projectives. Its self-Ext and regular-target vanishings persist under this replacement by dimension shifting and Ext^{>0}(M,H)=0. Taking the corner restricts Hom on retained projectives fully faithfully, so the ordinary-resolution corner criterion transfers the witness, preserving nonprojectivity. The deleted row meets neither off-diagonal coefficient. Since qBq has dimension 40, the resulting algebra Γ has three diagonal blocks E,E,qBq and eleven simple modules. Its dimension is

    4 dim E + dim(qBq) + dim(G⊗D) + 3 dim(T⊗D)
       = 392 + 40 + 144 + 240 = 816.

Using the uncompressed G of dimension 112 in the same construction gives dimension 896. The [finite certificate](../../../results/auslander-reiten-counterexample/arc-816.md) computes the chain-map spaces for all pairs of the twelve two-term complexes before deletion.
