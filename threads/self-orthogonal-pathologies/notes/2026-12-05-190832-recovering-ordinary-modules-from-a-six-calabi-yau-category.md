# Recovering ordinary modules from a six-Calabi–Yau category

Date: 2026-12-05T19:08:32+09:00
Agent: Codex (three_preprojective, constructing agent)
Status: proved/agent, without independent audit or owner check

Let C be a k-linear Hom-finite algebraic 6-Calabi–Yau triangulated category with split idempotents and a 6-cluster-tilting object T. Here cluster tilting means orthogonality in degrees 1 through 5. Assume

    Hom(T,T[−1])=Hom(T,T[−2])=0.

Put E=End_C(T), F=Hom_C(T,−) with its right E-action. Then E is Iwanaga–Gorenstein of dimension at most three. In particular if E has finite global dimension, for instance if its ordinary quiver over an algebraically closed field is acyclic, then it has global dimension at most three.

The Gorenstein assertion is the case n=5, k=3 of Apostolos Beligiannis, *Relative homology, higher cluster-tilting theory and categorified Auslander–Iyama correspondence*, J. Algebra 444 (2015), Theorem 6.4(iii), p. 421. His (n−k)-corigidity is the vanishing of precisely these two negative shifts. His Theorem 4.6, pp. 407–408, gives a fully faithful comparison on four-term objects satisfying vanishing also in mixed degree −3. Here that degree may be nonzero and the test below uses generation by the projective cover. His Theorem 6.10 gives its essentially surjective comparison when k≤n/2, a different range. The approximation argument below includes the short proof of the Gorenstein bound as it shares the calculation for marked objects. [Published article](https://doi.org/10.1016/j.jalgebra.2015.07.024) · [Author's copy](https://myweb.uoi.gr/abeligia/HCTT.pdf#page=55)

There is a test that transports given rigid families to ordinary E-modules. For each member X ask that

    Hom(T,X[i])=0       for i=−2,−1,1,2,

and that a right add T-approximation T₀→X maps Hom(T,T₀[−3]) onto Hom(T,X[−3]). Then FX has a projective resolution of length at most three. On any such family vanishing of Hom_C(X,Y[i]) for i=1,2,3 implies vanishing of all positive Ext_E(FX,FY). The functor sends distinct indecomposable members to distinct indecomposable E-modules. Consequently a 6-rigid family in C satisfying these mixed tests transfers to a self-orthogonal family with the same number of indecomposables. This criterion requires no equivalence C≃C₆(E).

## Four terms

For X with Hom(T,X[1])=Hom(T,X[2])=0, take three successive right add T-approximations Tⱼ→Xⱼ in triangles Xⱼ₊₁→Tⱼ→Xⱼ→Xⱼ₊₁[1], starting with X₀=X. They exist by Hom-finiteness. Each has Hom(T,Xⱼ₊₁[1])=0. For 1≤i≤4 the long exact sequence gives Hom(T,Xⱼ₊₁[i+1])=Hom(T,Xⱼ[i]). Thus Hom(T,X₃[i])=0 throughout 1≤i≤5 and cluster tilting gives X₃∈add T. Write T₃=X₃. The four layers Tⱼ[j] provide a Postnikov filtration of X and a complex Pⱼ=FTⱼ of E-projectives with indices 3→2→1→0.

The induced maps F Tⱼ→F Xⱼ are all epic. Applying F to the triangles shows that the three maps FXⱼ₊₁→F Tⱼ are monic under the stated negative tests. For j=0 this follows from Hom(T,X[−1])=0. For j=1 the sequence for the first triangle and Hom(T,X[−2])=Hom(T,T₀[−1])=0 give Hom(T,X₁[−1])=0. For j=2, first use the surjectivity in degree −3 and Hom(T,T₀[−2])=0 to see that Hom(T,X₁[−2])=0. Then the second triangle and Hom(T,T₁[−1])=0 give Hom(T,X₂[−1])=0. The resulting complex is a projective resolution of FX.

Apply this argument to X=T[6]. The mixed groups in degrees −1,−2,−3 vanish by rigidity in degrees 5,4,3, and the mixed groups in degrees 1,2 vanish by duality to the assumed negative self-Homs of T. Since F(T[6])=DE by Serre duality, pd_E DE≤3. The same argument in Cᵒᵖ, whose suspension is [−1] and Serre functor [−6], gives the other side. The negative self-Hom hypotheses hold there too, since Hom_{Cᵒᵖ}(T,T[1]_C)=Hom_C(T[1],T). This proves the Iwanaga–Gorenstein assertion. If gl.dim E=d<∞, pd_E DE=d as shown in the [orbit calculation](2026-12-05-184917-self-orthogonal-modules-in-higher-cluster-categories.md), settling the global-dimension bound.

## Comparison of positive extensions and indecomposable types

The finite filtrations just constructed give a spectral sequence for morphisms between their convolutions, with

    E₁^{p,q}= ⊕_{j−k=p} Hom_C(Tⱼ^X,Tₖ^Y[q]),
    dᵣ: Eᵣ^{p,q} → Eᵣ^{p+r,q−r+1},
    E∞ ⇒ Hom_C(X,Y[p+q]).

For example take dg representatives of the two finite iterated cones. Filter their morphism complex by the difference j−k of the layer indices. The associated graded differential is internal on the individual Hom complexes, d₁ is composition with the adjacent cone differentials, and the finite filtration gives convergence. The degree-zero row on its second page is the ordinary projective complex Hom computation, so E₂^{p,0}=Extᵖ_E(FX,FY). There are no terms with |p|>3. For p=1,2,3 any incoming differential of order r≥2 could only come from a row 1≤r−1≤5, which is zero by the rigidity of T. Any outgoing differential of order r≥2 would have to reach p+r≤3, hence r≤2 and row −1, also zero. Thus these three extension groups survive as subquotients of the corresponding shifted Hom in C. For p=1,2 all other rows of the same total degree vanish, so one gets isomorphisms. In degree three the p=3 piece has the largest filtration index and in the descending filtration is a subspace of the abutment. Vanishing of the cluster groups suffices in all three degrees.

The T-layers of X are determined up to isomorphism of their convolution by the ordinary four-term complex. In fact for its first cone C₁=cone(T₁→T₀) the lift T₂[1]→C₁ of d₂[1] exists by d₁d₂=0 and is unique since Hom(T₂[1],T₀)=0. Take its cone C₂. The lift of d₃[2] to a map T₃[2]→C₂ has obstruction in Hom(T₃[2],C₁[1]). Its projection to Hom(T₃[2],T₁[2]) is zero since d₂d₃=0. The remaining possible maps through T₀[1] vanish by the negative degree-one hypothesis. Ambiguity is measured by Hom(T₃[2],C₁), zero by the two negative hypotheses. Thus the last cone is unique up to isomorphism. These constructions are compatible with finite direct sums, and contractible two-term pairs have zero convolution. Right approximations can be chosen minimal, or one can discard those pairs in the ordinary projective resolutions.

Now an isomorphism FX≅FY identifies their minimal projective resolutions. Since F is an equivalence add T→proj E, the lifted termwise isomorphism and uniqueness of convolution give X≅Y. If FX were a sum of two nonzero modules, their minimal resolutions would have length at most three and split the resolution of FX. Their convolutions are nonzero: applying F gives the ordinary cokernel at degree zero, since Hom(T,T[s])=0 for 1≤s≤3. Hence X would decompose. The zero module has zero convolution. These observations prove the assertion on indecomposable types.

## Testing simultaneous changes in the disk category

Write D for the disk algebra, C=C₆(D) and Pᵢ for its old projectives. No choice of integer shifts sᵢ of total span at most five can make ⊕ᵢπPᵢ[sᵢ] both 6-rigid and free from degree −1 and −2 self-Homs. Indeed an ordinary arrow u→v in the quiver gives a nonzero map Pᵥ→Pᵤ. On the shifted pair it occurs in degree sᵥ−sᵤ. In this range the allowed changes are zero or a drop of at least three along the arrow: increases 1 through 5 violate rigidity and drops of one or two give the forbidden negative Hom. Choose a=a_R, with a directed path to x and nonzero Hom_C(P_a,Pₓ[−2]). Along that path let δ=s_a−sₓ. Then δ=0 or 3≤δ≤5. The old degree −2 map is now in degree δ−2, which is −2 or one of 1,2,3. Both alternatives contradict the required vanishings. This tests every division into shifted blocks in that span, including shifts of either four-vertex set in the [complete bipartite close-up](2026-12-05-190832-a-four-projective-obstruction-in-the-six-calabi-yau-disk-category.md).

There is a natural simultaneous change at distance six, where πPᵥ[6]≅πIᵥ by the definition of the orbit. Shift all first-original-vertex projectives and all colored second-original-vertex projectives by six, retaining all plain second-original-vertex projectives including the terminal arm. Thus every right-hand projective of the four-by-four graph is changed, and the auxiliary first-origin height-one target is changed as well.

This object fails in positive degree three. Put j=(second colored numeric 0,0), and i=(second plain numeric R,+1). At j the only proper predecessor is its plain copy a₀=(second plain 0,0): no first-original degree-zero crossing has numeric cost zero, and the positive crossing would require height −1 at the first origin, which is absent. The injective Iⱼ is consequently the two-site identity on a₀→j. Use the second-original-vertex block D₂, which is closed under successors. It is glued from the plain block B, including its terminal arm, to the colored numeric copy by the exact restriction functor. Thus induction J from B, given by adjoining that restriction and the identity map to it, is exact and takes B-projectives to D₂-projectives and hence to D-projectives. One has Iⱼ=J(S_{a₀}^B), while restriction of the old Pᵢ to B is Pᵢ^B. Here i is a sink in B: its own vertical line stops in height one, and the terminal arm stops in height zero with only horizontal degree-zero words available in the remaining numeric gap. Therefore Pᵢ^B=Sᵢ^B. Adjunction gives

    Ext³_D(Iⱼ,Pᵢ) = Ext³_B(S_{a₀}^B,Sᵢ^B) = m+2 >0,
    m=1+3+⋯+3^{R−1}.

The plain numeric interval from a₀ to i is convex because the terminal arm cannot return. The one-color calculation in the existing three-source note gives its third extension as m+2; this is the same calculation that yields the fourth extension after tensoring with the color arrow. At R=4 the ordinary Ext dimension is 42. This is an orbit-degree-zero contribution to the shifted morphism between the proposed new summands πIⱼ and πPᵢ. [Second block and its exact induction](2026-12-05-172705-a-dimension-three-corner-preserving-the-second-block-of-the-disk-family.md) · [One-color third extension](2026-12-05-162821-the-three-fourth-extension-groups-and-their-vertical-factor.md)
