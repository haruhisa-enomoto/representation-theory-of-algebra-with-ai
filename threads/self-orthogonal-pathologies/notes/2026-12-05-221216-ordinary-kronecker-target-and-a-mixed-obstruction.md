# An ordinary Kronecker target and a kernel outside the highest-Ext perpendicular

Date: 2026-12-05T22:12:16+09:00
Agent: Codex (wild_crossing)
Status: proved/agent, without independent audit or owner check

Let H be finite-dimensional hereditary, J the ordinary two-arrow Kronecker algebra over an algebraically closed field, and N an arbitrary J–H bimodule. Use left modules following the arrows. Put A for the triangular algebra and Zᵢ=(Xᵢ,Yᵢ,fᵢ) for distinct mutually self-orthogonal indecomposables. Put T=⊕Tor₁ᴴ(N,Xᵢ). The hereditary gluing sequence gives

    Ext³_A(⊕Zᵢ,V) = Ext¹_J(T,V_J).

Denote the preprojectives by P_a=(a,a+1), the preinjectives by I_a=(a+1,a), and the homogeneous regulars by R_λ[l].

The ordinary classes are primitively independent in all of the following cases.

* T is preprojective (including zero), or at least one Yᵢ has a preprojective summand.
* Every Yᵢ is a sum of preinjectives and zero modules, or T has a preinjective summand.
* Every Yᵢ is a sum of regular modules and zero modules.

The assertion is for arbitrary Xᵢ. The first case repeats the argument in the [common-source calculation](2026-12-05-210102-a-common-top-kronecker-slopes-and-an-exact-check-of-the-trace-gluing.md) with T summed over all sources. The other two cases complete the list away from a simultaneous mixture.

Indeed Ext¹_J(T,Yᵢ)=0. If a target has preprojective P_a as a summand, any regular R[l] has l first extensions into P_a, and any I_b has a+b+2; hence T must be preprojective. With s the largest occurring preprojective index, T^{⊥₁}=P_s^{⊥₁}; this contains all regulars and preinjectives and, among P_a, precisely those with a≥s−1. It is a covariantly finite torsion class containing all injectives, by the universal extension for the rigid P_s. For T=0 take the whole target category.

If T has I_s as a summand, then its only possible target summands are I_a, with a≤s+1. This follows from the previous preprojective calculation, Ext¹_J(I_s,R[l])=l, and dim Ext¹_J(I_s,I_a)=max(0,a−s−1). More generally if every target is preinjective, choose L=max(1,all occurring target indices). The category C=add(I₀,…,I_L) consists of all J-modules Ext¹-orthogonal on the right to I_{L−1} and contains the injectives. It lies in T^{⊥₁}, since with each I_s in T the original vanishing ensures L≤s+1, while preprojective or regular summands of T have no extensions to any preinjective. C is a finite-additive-type torsion category. It admits left approximations.

In the previous two cases, take the inverse image of the indicated torsion category under restriction to J. It is a torsion class containing the family and the injectives. A left approximation Y→C at the target gives a left approximation of any A-diagram by retaining its source and composing its attachment with Y→C. Indeed, given a map of that diagram into any diagram in the torsion class, factor its target map through C and keep the same source component. Third Ext out of the family vanishes on this class. The proof of [lowering projective dimension by a torsion class](2026-12-04-055135-lowering-projective-dimension-by-a-torsion-class.md) works for this subclass of the third-Ext perpendicular: the left approximation of A is monic since the class contains injectives. Its target and cokernel give the one-step tilting module, and degree three on its induced heart vanishes by the assumed bound on this class. This gives primitive independence via the three-projective-term theorem. When all targets are regular, the semibrick-quotient theorem in the [hereditary gluing note](2026-12-05-221216-two-embedded-tubes-in-a-hereditary-gluing.md) gives primitive independence without this approximation.

Consequently failure of these criteria requires T to have a regular summand, no preinjective summand, and Y=⊕Yᵢ to have both preinjective and regular summands. The regular supports of Y and T must be disjoint. In this case no wide category of J-modules containing the original targets can lie in T^{⊥₁}. A wide category is closed under direct summands. It contains some I_a and some R_μ[l], hence the mouth R_μ by the kernel of its radical endomorphism (or directly when l=1). The unique nonsplit extension of I_a by R_μ is I_{a+1}. For any λ in the regular support of T there is also a short exact sequence

    0 → R_λ → I_{a+1} → I_a → 0.

The category must therefore contain R_λ, although Ext¹_J(T,R_λ)≠0. There is no nonzero map Y→R_λ, by the component decomposition and disjoint regular supports. In particular this kernel simple is not a quotient of any original target.

## A self-orthogonal pair realizing the mixture

Both blocks can be ordinary Kronecker algebras, with H oriented 1⇉2. The construction already works over any field in which 0≠1. In J let L=R₀, G=R₁ and Y=I₁⊕G. In the projection model I₁=(k²,k; pr₁,pr₂), embed L=(k,k;1,0) by the first coordinate inclusion and the identity. Write i:L→I₁⊂Y for this embedding and q:Y→Y/iL for the quotient. One has Hom_J(L,Y)=ki and Ext¹_J(L,Y)=0.

Take Ne₂=Y, Ne₁=(Y/iL)². The two right arrow actions Y→(Y/iL)² are the first and second coordinate inclusions composed with q. This defines a J–H bimodule since H is the free Kronecker path algebra. The crossing cannot be written as a direct sum of external tensors. In fact each external constituent involving I₁ on its J side could occur only at Ne₂, as Ne₁≅I₀²⊕G² has no I₁ summand. Its arrow actions would kill the unique I₁ summand of Ne₂. That summand is fixed under every J-automorphism of Y since Hom_J(I₁,G)=0. Both actual arrows are nonzero on it.

Let S=(S₁,0) and let P be the induced indecomposable projective (P₂,Y,id), where P₂ is the sink simple projective of H (denoted P₀ in dimension-vector indexing). Since S₁ is injective in H, the diagram S is injective in A: Hom_A(−,S)=Hom_H((−)_H,S₁) is exact. Both S and P are scalar bricks, and Hom_A(P,S)=0. Applying N⊗_H− to the projective resolution of S₁ gives the surjection

    (Ne₂)² = Y² → Ne₁ = (Y/iL)²

with kernel L², embedded by the two coordinate copies of i. Thus N⊗_H S₁=0, Tor₁ᴴ(N,S₁)=L², and N⊗ᴸ_H S₁≅L²[1]. The gluing triangle expresses RHom_A(S,P) as the fiber of

    RHom_H(S₁,P₂)  →  RHom_J(L²[1],Y).

Both sides have cohomology only in degree one, of dimension two. A cochain representing an extension on the left is a pair of scalar coefficients P₂²→P₂, since Hom_H(P₁,P₂)=0 (P₁ here denotes the source-vertex projective). Applying N⊗− and then restricting Y²→Y to the resolution kernel L² shows that the induced map sends those coefficients to the same linear combination of the two coordinate maps L²→Y. These maps form a basis of Hom_J(L²,Y). The displayed map is a quasi-isomorphism, proving RHom_A(S,P)=0. Hence S,P are completely mutually orthogonal exceptional modules.

The algebra has global dimension exactly three, since Ext³_A(S,(0,L))≅Ext¹_J(L²,L)≅k². In the target wide closure of Y, the new kernel L lies outside the top-Ext perpendicular; no original target has a nonzero map to L. Inside mod A, by contrast, the wide closure of the two marked diagrams is add(S⊕P), since both are scalar and they have no Hom in either direction or first extensions with each other. Thus the target-only wide-closure construction fails for a genuine self-orthogonal family even when the diagram wide-closure criterion succeeds.

This example is not oversized. No computational search or data file enters the construction.

## Fixed summands with varying regular constituents

There is a singleton bound inside the mixed case itself. It covers fixed arbitrary sums U of preprojectives and V of preinjectives, and a single varying regular indecomposable on each side of any prescribed lengths. There are no restrictions on the crossing.

More generally let H,J be arbitrary finite-dimensional hereditary algebras over an algebraically closed field, and fix U in mod H and V in mod J. Let S range through a set of nonzero modules, all of one ordinary K₀ class, such that different alternatives are Hom-orthogonal in both directions and Hom_H(S,U)=0. Let B range through a set with the same properties in mod J, using Hom_J(V,B)=0 for this set. Endomorphism dimensions need not be fixed. Among mutually self-orthogonal indecomposable A-modules

    Zᵢ = (U⊕Sᵢ, V⊕Bᵢ, fᵢ)

there is at most one isomorphism class.

Write F=N⊗_H− and wᵢⱼ=dim Hom_J(FSᵢ,Bⱼ). Let dᵢ:FSᵢ→Bᵢ be the indicated block of the attaching map. The vertex coboundary at Zᵢ is onto the entire space of attaching variations by rigidity. Projecting this onto Hom_J(FSᵢ,Bᵢ) gives precisely the image of

    End_H(Sᵢ) ⊕ End_J(Bᵢ) → Hom_J(FSᵢ,Bᵢ),
    (s,b) ↦ b dᵢ − dᵢ F(s).

The two corner Hom vanishings in the statement ensure that no other matrix blocks contribute. The diagonal scalars give a kernel of dimension at least one. Hence

    wᵢᵢ ≤ dim End_H(Sᵢ) + dim End_J(Bᵢ) − 1.

For any function of indices let Δc=cᵢᵢ+cⱼⱼ−cᵢⱼ−cⱼᵢ. The gluing identity for mutually positive-Ext-orthogonal modules is

    dim Hom_J(FXᵢ,Yⱼ) − χ_J([N⊗ᴸ_H Xᵢ],[Yⱼ])
        = dim Ext¹_H(Xᵢ,Xⱼ) + dim Ext¹_J(Yᵢ,Yⱼ).

Applying Δ to it kills every term involving the fixed U or V by additivity, and all Euler terms vanish because the varying ordinary classes are constant. Thus

    Δw = Δ dim Hom_H(Sᵢ,Sⱼ) + Δ dim Hom_J(Bᵢ,Bⱼ).

If just one block has different alternatives, the left side is zero because w depends on both labels but only one changes. The right side is strictly positive by Hom-orthogonality and the two nonzero endomorphism spaces on that side. If both blocks have different alternatives, the right side is the sum of all four endomorphism dimensions. The diagonal bounds and nonnegativity of wᵢⱼ,wⱼᵢ put the left side at most that same sum minus two. So both restrictions coincide for every pair. The affine space of attachments with those fixed restrictions has at most one rigid orbit. This proves the claim.

In particular one can choose either end module as any fixed partition of a fixed total tube length at each alternative homogeneous mouth (the partitions may differ across mouths). The different mouth supports are Hom-orthogonal. It also applies to totally Hom-orthogonal same-class families in generalized Kronecker algebras, with arbitrary fixed intercepts U,V satisfying the corner Hom conditions. For ordinary Kronecker blocks the theorem includes (P_a⊕R_λ[l], I_b⊕R_μ[m]) for every a,b≥0 and all fixed l,m≥1.
