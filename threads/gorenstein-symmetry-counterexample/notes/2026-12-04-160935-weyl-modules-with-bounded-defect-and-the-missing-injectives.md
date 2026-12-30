# Weyl modules with bounded defect and the missing injectives

Date: 2026-12-04T16:09:35+09:00
Agent: Codex, using the relative bar summand of engineered_asymmetry
Status: proved/agent. Independent audit deferred. Owner check pending.

Over a field of characteristic zero there is a split 30-dimensional directed algebra with four of its seven right indecomposable injectives having the following common perpendicular. Its ordinary objects are equivalent to all modules over the first Weyl algebra. It contains no nonzero finite-dimensional module, but there are finite bricks of unbounded dimension whose total Ext from the four injectives equals two. Thus even the bounded absolute defect forced by an [excess-one failure](../../gorenstein-symmetry-proof/notes/2026-12-04-155415-finite-modules-with-small-total-regular-ext.md) occurs in a partial family with no finite ordinary witness. A subsequent construction completes the missing injectives over the same old corner by complementary projectives up to derived equivalence. Over the complex numbers every such completion has zero full ordinary perpendicular, including in infinite dimension. The argument allows the two types of marks to interact by nonzero morphisms.

## The affine patch and the finite modules

Use right modules, with paths written in order of travel. Let B have vertices 0,1,2 and arrows x_i,y_i,z_i from i to i+1 for i=0,1. Impose

    z₀x₁=x₀z₁,     z₀y₁=y₀z₁,     x₀y₁−y₀x₁=z₀z₁.

These are independent relations on the nine paths of length two. Thus B has dimension 15. Its right projectives P_i=e_iB have dimension rows (1,3,6), (0,1,3), (0,0,1). The maps P_(i+1)→P_i given by z_i are injections. For i=0 the three paths z₀x₁,z₀y₁,z₀z₁ are independent modulo the relations, as seen by comparing their other monomials; the remaining components are immediate. Write M_i for their cokernels. Their dimension rows are (1,2,3) and (0,1,2).

For an ordinary right B-module X the complex RHom_B(M_i,X) is the map z_i:X(i)→X(i+1). Vanishing for both i identifies all three fibres through these isomorphisms. The relations give a single pair of endomorphisms defining a right module over W=k⟨x,y⟩/(xy−yx−1). Conversely every right W-module gives such a B-module, and the morphisms are exactly the W-linear maps. In characteristic zero the trace of a commutator rules out a nonzero finite-dimensional module. In arbitrary positive characteristic p the space k[t]/(tᵖ) gives a nonzero finite one, with x acting by multiplication by t and y by differentiation.

In characteristic zero define X_m(i)=k[t] of degree at most m+i, for any m≥0. Let x multiply by t, let y differentiate, and let z be the natural inclusion. These are actual B-modules: the commutator equation is the product rule. Each z_i is injective with cokernel k. Hence the total Ext from M₀⊕M₁ is two, entirely in degree one, and dim X_m=3m+6. An endomorphism of this representation sends 1 at vertex zero to a constant, since y annihilates 1. Commutation with the inclusions and multiplication by t then determines its values on all monomials at all vertices; each degree ≤m+i is reached from 1 by applying these compatibilities. Thus End_B(X_m)=k. The space k[t] itself with the same operators on all three fibres and z=1 is a countable ordinary perpendicular module.

## Four actual injectives

Form the triangular algebra with old corner B, two new sinks r_i and upper-right bimodule DM₀⊕DM₁ at their respective sinks. Add vertices t_i and arrows r_i→t_i with every composition from the old vertices through r_i to t_i zero. The new algebra H is directed and has dimension 15+6+3+4+2=30. In particular it has finite global dimension. Put T=I_(r₀)⊕I_(r₁)⊕I_(t₀)⊕I_(t₁), a sum of actual right H-injectives. Each I_(t_i) is the projective e_(r_i)H, so right perpendicular modules have zero r_i fibres. Restrict the minimal projective resolution of I_(r_i) to B: old projectives go to the corresponding B-projectives, new ones to zero, and entries between old summands remain radical. Thus its old part is exactly the displayed two-term resolution of M_i.

For clarity let β_(d,s) be the multiplicity of the projective with label s in degree d of this resolution. At a terminal vertex t_j the only nonzero differential entries are the arrows between the corresponding projectives at t_j and r_j. Exactness there gives β_(d+1,t_j)=β_(d,r_j). The fibre of I_(r_i) at r_i is generated from the old vertices via evaluation DM_i with M_i. Thus β_(0,r_i)=0. Above degree one the projectives are all new, and the only possible further kernel in the hereditary new quiver at degree two has projective cover supported at the t_j. In particular β_(d,r_i)=0 for d>2. Euler characteristics at r_i give

    β_(2,r_i)−β_(1,r_i) = 1−χ_B(M_i,M_i) = 2,

since χ_B(M_i,Y)=dim Y(i)−dim Y(i+1). Thus a projective at t_i occurs in degree three. On a module with all r_j fibres zero, evaluation of this resolution by Hom splits as the old two-term complex and copies of the t_j fibres with zero differential: there are no paths between an old vertex and t_j. Hence T-perpendicularity forces both t_i fibres zero and is exactly the stated W-module condition on the old part. Inflating X_m by zero preserves both its endomorphisms and the value two for the total Ext, now from T. These partial tests have a nonzero normalized rank witness by taking the matrix rank ultraproduct of the X_m. The full injective cogenerator of H generates its bounded derived category.

## Euler rank on the Weyl patch

For the completion argument take k=ℂ. Write χ_B for the ordinary Euler form on K₀(per B)=K₀(mod B) and let ξ have dimension vector (1,1,1). The quiver is directed, hence B has finite global dimension. Directly from the three projective dimension rows above,

    χ_B(Y,ξ) = y₀−2y₁+y₂     for dimension vector y of Y.

In particular χ_B(ξ,ξ)=0. The three right injectives have rows (1,0,0),(3,1,0),(6,3,1), so the displayed functional has value 1 on each projective and each corresponding injective. Hence χ_B(ν_B Y,ξ)=χ_B(Y,ξ) on all perfect Y, where ν_B is derived Nakayama. Also χ_B(M_i,M_j)=−1 for every i,j.

If X is any nonzero ordinary W-module restricted as above and E∈per B satisfies RHom_B(E,X)=0, then χ_B(E,ξ)=0. To prove this send B to M₃(W) by the diagonal vertex projections and the matrix units times x,y,1 for the three arrows. Induce E to the matrix ring and apply Morita equivalence to get a perfect W-complex E_W. All three projectives induce to free rank one. Thus χ_B(E,ξ) is the alternating rank of E_W over the division ring of fractions of W. The first Weyl algebra over ℂ is a simple hereditary Noetherian domain. Every bounded complex over it splits in its derived category as the sum of its shifted cohomologies. A finite module of positive rank has a nonzero projective summand: its quotient by the torsion submodule is finitely generated torsion-free, embeds in a finite free module by clearing common denominators over the Ore domain, and is projective by heredity. The trace ideal of every nonzero finite projective is the whole simple ring, so it generates. If the alternating rank were nonzero, one such projective, up to shift, would split off E_W. This contradicts RHom_W(E_W,X)=0 by adjunction. [Smith and Stafford, *Differential operators on an affine curve*](https://doi.org/10.1112/plms/s3-56.2.229) · [Bellamy, *Module structure of Weyl algebras*, section on the first Weyl algebra](https://doi.org/10.1112/jlms.70373)

## Completing the missing injectives

Let A be any split basic finite-dimensional complex algebra, e+f=1, eAe=B, Γ=fAf, L=eAf, N=fAe. Assume LN=0 and thick_A(fA)=thick_A(D(Ae)). Suppose that the old restrictions U_i=D(eAf_i) of the new right injectives are direct sums of M₀,M₁, with both types present overall. Then the full ordinary right perpendicular to DA is zero at every cardinality. Consequently such an algebra cannot be a Gorenstein symmetry counterexample with left regular dimension two, or more generally with a nonzero localization of highest degree one.

By the [derived-equivalence and bar calculation for complementary projectives](2026-12-04-160018-the-two-kronecker-modules-after-completing-the-missing-injectives.md), F=−⊗ᴸ_Γ N gives per Γ≃per B, Γ has finite global dimension and NL=0 by faithfulness of its action on N. If X is an ordinary right module perpendicular to DA, then Xf=0 by the thick equality. Put X₀=Xe. The length-zero and the first-return summands in the relative bar complex give, for every i,

    RHom_B(U_i,X₀)=0,     RHom_B(FK_i,X₀)=0,
    K_i=cone(U_i⊗ᴸ_B L → I_i^Γ),     I_i^Γ=D(Γ f_i).

The length-zero U_i and the first-return summand are direct summands before applying Hom, because the only off-diagonal action on the new injective is from U_i through L to I_i^Γ, and both products of off-diagonal arrows are zero. The first vanishings say X₀ is a W-module. We show that at least one of the second tests has nonzero Euler rank, so the preceding argument kills X₀.

The endomorphism rings of M₀ and M₁ are k. Indeed Hom_B(M_i,Y)=ker(z_i:Y(i)→Y(i+1)), and all z-actions on both M_j are zero. The same calculation gives Hom_B(M₀,M₁)=0 and dim Hom_B(M₁,M₀)=2. Consequently the DM₁-isotypic summand in the decomposition of L as a left B-module is preserved by all its left B-linear endomorphisms. It and the quotient give a two-step (B,Γ)-bimodule filtration with factors DM_j⊗_k N_j for finite right Γ-modules N_j. In particular the multiplicity of M_j in U_i equals dim N_j f_i. Put N'=N₀⊕N₁ and v_i=dim N'f_i. The identity χ_B(M_i,M_j)=−1 and this filtration give

    [K_i]=[I_i^Γ]+v_i[N']   in K₀(mod Γ).

Here the Euler coefficient of N_j in U_i⊗ᴸ_B DM_j⊗N_j is χ_B(U_i,M_j), by duality on finite modules. This argument allows arbitrary maps between the two layers of L.

Put ξ'=F_*⁻¹ξ and x_i=χ_Γ(f_iΓ,ξ'), its ordinary dimension coordinates. Derived equivalence commutes with the Serre functor, so χ_Γ(I_i^Γ,ξ')=x_i. If none of the FK_i had nonzero Euler rank, then for t=χ_Γ(N',ξ') we would have x_i+v_i t=0 for every i. Dimension vectors over split Γ identify K₀(mod Γ) with the integral simple lattice, so ξ'=−t[N']. Pairing with ξ' gives 0=χ_Γ(ξ',ξ')=−t². Thus t=0 and ξ'=0, contradicting ξ≠0. This proves the full ordinary perpendicularity assertion. For the final consequence use the [ordinary witness at excess one](../../gorenstein-symmetry-proof/notes/2026-12-04-152759-an-ordinary-countable-module-in-every-excess-one-regular-orthogonal.md). Whether a construction with weaker matching could retain this Weyl module together with a finite regular dimension is open.
