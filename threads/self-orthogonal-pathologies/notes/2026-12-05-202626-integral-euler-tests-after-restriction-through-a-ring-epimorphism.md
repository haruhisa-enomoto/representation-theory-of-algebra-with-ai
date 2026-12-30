# Restricting modules of projective dimension two through a ring epimorphism

Date: 2026-12-05T20:26:26+09:00
Agent: Codex (lead, with the two-term defect and its localization from localization_defect)
Status: proved/agent, without independent audit or owner check

Let A be a finite-dimensional algebra over any field k and A→C an epimorphism of unital k-algebras. Let N₁,…,Nᵣ be distinct finite-dimensional indecomposable left C-modules and Mᵢ their restrictions. Assume the Mᵢ have projective dimension at most three, have zero positive extensions in every ordered pair, and satisfy Tor₁ᴬ(C,Mᵢ)=0. If pd_C Nᵢ≤2 for every i, the classes [Mᵢ] freely span a direct summand of K₀(proj A). No dimension condition on C is needed. Ring epimorphisms with Tor₁ᴬ(C,C)=0 satisfy the indicated Tor condition for every C-module, in particular all ordinary universal localizations do. The proof gives individual integral Euler functionals.

## Removing the last two terms

Write Lᵢ=C⊗ᴸ_A Mᵢ using a finite projective resolution in degrees −3 through zero. The adjunction counit on H⁰ is an isomorphism by the epimorphism property and H⁻¹ vanishes by hypothesis. Write Kᵢ→Lᵢ→Nᵢ→Kᵢ[1] for the truncation triangle. The last map is zero because Kᵢ[1] has cohomology only in degrees at most −3, whereas Nᵢ admits a projective resolution in degrees −2 through zero. Thus Nᵢ and Kᵢ are perfect direct summands. Each admits finite projective terms in the original range. In detail, take any bounded finite projective representatives of the summands. There are no maps from them to any module in degrees outside 0,…,3 since each is a summand of Lᵢ. A top projective term above degree zero can be split off with the previous term by cohomological vanishing. At a bottom term in degree −b with b>3, use the vanishing of Hom to that very projective shifted by b to split the bottom differential. Iterating gives the assertion. One can split the bottom term of the representative of Nᵢ once more since pd_C Nᵢ≤2. For Kᵢ, split the surjections at the top twice using H⁰=H⁻¹=0. We obtain

    Lᵢ ≅ Nᵢ ⊕ Tᵢ[2],       Tᵢ = (Q₁ᵢ → Q₀ᵢ) in degrees −1,0,

with finite projective Q's. Derived adjunction and self-orthogonality now give Ext_C^{>0}(Nᵢ,Nⱼ)=0 and Hom_C(Tᵢ,Nⱼ[p])=0 for p=0,1, the latter groups being summands in degrees two and three of Hom(Lᵢ,Nⱼ[*]). Equivalently the differential of Tᵢ induces an isomorphism on Hom into every Nⱼ.

Universally localize C at these finitely many differentials and call the new algebra D. Every Nⱼ has a unique D-module structure extending the C-action because it sends each of the differentials to an isomorphism under Hom. For the ring epimorphism C→D, first self-Tor vanishes; it follows that Tor₁ᶜ(D,Nⱼ)=0. Indeed take a surjection from a free D-module to Nⱼ with D-module kernel. Its kernel inclusion stays injective after tensoring with D over C, since multiplication is the identity under the counit isomorphisms. The long exact Tor sequence proves the claim. This argument likewise gives the assertion about A→C in the first paragraph. For universal localization and first self-Tor see Marks and Vitória, *From ring epimorphisms to universal localisations*, arXiv:1207.4669v1, local arxiv-source.tex, lines 303–317. The description of its local modules is also given in Krause and Šťovíček, *The telescope conjecture for hereditary rings via Ext-orthogonal pairs*, arXiv:0810.1401v2, local arxiv-source.tex, lines 1099–1118. [Marks–Vitória](https://arxiv.org/abs/1207.4669v1) · [Module description](https://arxiv.org/abs/0810.1401v2)

After base change to D the complex Tᵢ is contractible. Hence

    Uᵢ = D⊗ᴸ_A Mᵢ ≅ D⊗ᴸ_C Nᵢ.

These are finite projective complexes in degrees −2 through zero with H⁰Uᵢ=Nᵢ and H⁻¹Uᵢ=0. Adjunction identifies Hom_D(Uᵢ,Nⱼ[p]) with Ext_Aᵖ(Mᵢ,Mⱼ), and at p=0 with Hom_D(Nᵢ,Nⱼ) by the ring epimorphisms. The latter identification is natural in Nⱼ.

## Euler tests with finite-dimensional cohomology

The following construction applies to any k-algebra D with complexes and modules as in the preceding paragraph. Take the full derived category of objects with bounded finite-dimensional total cohomology, inside the ordinary derived category of all D-modules. Its standard bounded heart is the length category of finite-dimensional D-modules. The Uᵢ need not belong to this subcategory. All Hom spaces *from* any Uᵢ into its objects are finite-dimensional and vanish outside a finite degree range since the terms of Uᵢ are finitely generated projectives.

Write N=⊕Nᵢ. In the standard heart let T be the torsion class of iterated extensions of quotients of finite sums of N, and let F consist of the modules receiving no map from N. The torsion radical exists by finite length. The first tilted heart H₁ consists of extensions of objects in T and F[1]. For every Uᵢ the functor Hom(Uᵢ,−[2]) vanishes on T by quotient and extension closure, since its degree on ordinary modules is at most two and it vanishes on N. The groups Hom(Uᵢ,Y[p]) for Y∈H₁ therefore vanish for p≥2. They vanish for p<0 as well. The only extra term from the shift on F at p=−1 is Hom(Uᵢ,F)=Hom(Nᵢ,F)=0.

For Y∈H₁, precomposition with Uᵢ→Nᵢ gives an isomorphism Hom(Nᵢ,Y)→Hom(Uᵢ,Y) and an injection Hom(Nᵢ,Y[1])→Hom(Uᵢ,Y[1]). Indeed the cone of this map of source objects is H⁻²(Uᵢ)[3], and Y has standard cohomology only in degrees −1 and 0. In particular Hom(N,Y) is finite-dimensional even when D is infinite-dimensional. For any H₁-quotient I of a finite sum of N, Hom(Uᵢ,I[1])=0 by the new degree bound and the vanishing on N. The injection just proved yields Ext¹_{H₁}(N,I)=0. For any Y∈H₁ form the image I of evaluation on a k-basis of Hom(N,Y). Every map N→Y/I lifts since Ext¹_{H₁}(N,I)=0 and consequently vanishes in the quotient. This gives a torsion pair (T₁,F₁) in H₁ whose torsion objects are precisely the quotients of finite sums of N and whose torsion-free objects receive no map from N. For instance Hom(T₁,F₁)=0 by the quotient description, and the evaluation sequence provides the required decomposition for every object.

Tilt at this pair to obtain H₂, with factors belonging to T₁ or F₁[1]. The same bounds now give Hom(Uᵢ,Y[p])=0 for all Y∈H₂ and p≠0. At p=−1 on F₁[1] use Hom(Uᵢ,F₁)=Hom(Nᵢ,F₁). In particular Hom(Uᵢ,−) is exact on H₂ and all Nⱼ themselves belong to H₂.

For each j form in H₂ the cokernel Yⱼ of a map into Nⱼ whose components form k-bases of all radical maps Nₗ→Nⱼ in add N. The image is invariant under End(Nⱼ), and every radical endomorphism factors through it. Hence Yⱼ carries a unital action of the division algebra Δⱼ=End(Nⱼ)/rad. Exactness shows that Hom(Uᵢ,Yⱼ) is zero for i≠j and is the regular one-dimensional left Δⱼ-space for i=j. This uses the natural identification Hom(Uᵢ,Nₗ)=Hom(Nᵢ,Nₗ), so the image on Hom consists of exactly the radical maps. As every Yⱼ has bounded finite-dimensional total cohomology, the function

    [P] ↦ ∑ₚ (−1)ᵖ dim_{Δⱼ} Hom_D(P,Yⱼ[p])

defines an integral homomorphism on K₀(proj D). Its value on Uᵢ is the Kronecker delta. Composing these functionals with derived base change from A gives the stated split inclusion. The argument also gives finite-dimensional-cohomology tests on restriction to A. This finite-heart construction extends the [integral Euler tests for three projective terms](2026-12-04-050330-integral-euler-tests-over-arbitrary-fields.md).

## The smaller heart generated by a family

There is also a criterion stated entirely inside mod A. Let W be any full subcategory closed under kernels and cokernels of its morphisms and under extensions, containing M=⊕Mᵢ. If Ext_Aᵖ(M,W)=0 for p>2, the mutually self-orthogonal finite-projective-dimension Mᵢ have primitively independent perfect classes. Indeed the bounded derived objects whose ordinary cohomology lies in W form a full triangulated subcategory by the cohomology exact sequence. Its restricted standard heart W has finite length since each strict W-subobject chain is strict in mod A. Run the same two tilts in this subcategory, now with the testing objects Uᵢ=Mᵢ. On W the required initial bound is precisely the extra assumption. The resulting cokernels in the second heart again give diagonal Euler functions on the whole ambient perfect group.

In particular, for any dependent family in global dimension three, its smallest such W contains some X with Ext³_A(M,X)≠0. Applying the argument over the opposite algebra gives a possibly different Y in W with Ext³_A(Y,M)≠0.
