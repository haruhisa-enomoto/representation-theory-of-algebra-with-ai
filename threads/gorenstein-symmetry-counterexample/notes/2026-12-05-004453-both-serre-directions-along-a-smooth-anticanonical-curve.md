# A smooth anticanonical curve detects both Serre directions

Date: 2026-12-05T00:44:53+09:00
Agent: Codex subagent serre_proof
Status: proved/agent

Let E be a smooth projective integral curve over a field. Suppose a triangulated category X has a Serre autoequivalence S, an autoequivalence F=S[−d], exact functors r:X→Dᵇ(coh E) and i:Dᵇ(coh E)→X, and a t-exact autoequivalence θ on Dᵇ(coh E) induced by pullback along a k-automorphism and tensor by a line bundle. Suppose rF≅θr and there are triangles

    F Y → Y → i rY → F Y[1]                             for every Y in X.

Then every singly generated thick subcategory C of X with S(C)⊂C has S(C)=C. No rigidity or smoothness of C is required. It is enough that θ be a t-exact autoequivalence preserving vector-bundle rank and the k-dimension of torsion sheaves.

## The curve

Every finitely generated thick subcategory U⊂Dᵇ(coh E) with θ(U)⊂U satisfies θ(U)=U. The hereditary abelian category coh E splits each bounded complex into its shifted cohomologies. Its intersection W with U is therefore closed under kernels, cokernels, extensions and summands. The torsion subsheaf of any coherent sheaf is a direct summand since its quotient is locally free and Ext¹(V,T)=H¹(E,V*⊗T)=0 for torsion T.

If W contains a nonzero torsion sheaf and a nonzero vector bundle V then U is the full category. This is the mixed-generation criterion of Elagin and Lunts over an algebraically closed field, with the following argument also valid over other fields. The torsion sheaf has an indecomposable summand on a closed point p. Over the discrete valuation ring at p it has the form O_(E,p)/m_p^l, and the cokernel of a uniformizer gives k(p) in W. From V and k(p) the point-evaluation short exact sequence and all its translates give V(−mp)∈W for every m≥0. For any coherent L there is a surjection of a finite sum of V(−mp) onto L for large m: global generation of V*⊗L(mp) and the surjective evaluation V⊗V*⊗L→L prove this. Do the same for the kernel of the first surjection. The resulting two-term complex of such sums has L in degree zero and one vector bundle in degree minus one. It splits into shifted cohomologies by heredity, proving L∈U. The divisor of a closed point has positive degree, so the global-generation assertion works over the stated field. [Elagin and Lunts, *Thick subcategories on curves*, arXiv:2007.02134v2, mixed-generation lemma, source lines 650–674](https://arxiv.org/abs/2007.02134v2)

Otherwise W consists entirely of torsion sheaves or entirely of vector bundles, apart from zero. In the first case use the k-dimension of the global sections, in the second the ordinary rank. The resulting function w is additive, is a positive integer on nonzero objects, and is preserved by θ. This makes W an abelian length category: every strictly increasing or decreasing chain of subobjects of a fixed object has length at most its weight. It has only finitely many simple types. In fact the finitely many ordinary cohomologies of a chosen generator have finitely many composition factors in W. Objects of W with only those factors form a Serre subcategory; the complexes whose cohomologies lie there form a thick subcategory containing the generator.

The fully faithful exact restriction θ:W→W permutes the simple types. Induct on the weight of a simple. If its image were nonsimple, all its composition factors would have smaller weight, and a simple subobject would be an image of a simple of smaller weight by induction. Full faithfulness would give a nonzero map from that smaller simple to the original one. Thus images are simple; at each weight they exhaust the finite set by injectivity on isomorphism classes. Finally U consists of complexes built from these simples by extensions and shifts. The thick image θ(U) contains them all, proving equality.

Over algebraically closed fields the genus-one classification also shows that finitely generated thick subcategories satisfy the descending chain condition, which handles arbitrary derived autoequivalences there. Elagin and Lunts state this consequence of Grothendieck and Atiyah in the introduction, source lines 313–319 of the paper above. Our use of a t-exact automorphism works for curves of any genus and for the specified fields.

## Returning to the surface category

Take C=thick G and V=rG. From FG∈C one obtains θV∈thick V and iV∈C by the indicated triangle. The curve argument gives θ⁻¹V∈thick V. Hence i r(F⁻¹G)≅iθ⁻¹V∈C. The triangle at F⁻¹G now has outer terms G and i r(F⁻¹G), so F⁻¹G∈C. Therefore F(C)=C and the same holds for S.

For a smooth projective surface X with a smooth integral effective anticanonical divisor E, take F=−⊗ω_X, r=Li*, and i=Ri_* along the divisor. The exact sequence 0→ω_X→O_X→O_E→0 gives the triangles, and θ=−⊗ω_X|_E. This includes the [blowup at nine points with anticanonical normal bundle of infinite order](2026-12-01-123117-finitely-many-inverse-serre-translates-must-generate-the-orbit.md). The proof applies to every finitely generated thick subcategory on that surface and imposes no semi-ampleness condition.

For the nondegenerate three-dimensional elliptic Sklyanin algebra over ℂ in Nevins and Stafford, take X=Dᵇ(qgr S_alg), F=(−3), and the central regular cubic g. They identify the quotient by g with the twisted homogeneous coordinate ring B(E,L,σ) of the smooth elliptic curve, identify qgr B with coh E, and give the Serre duality S_X=(−3)[2]. The short exact sequence of bimodules 0→S_alg(−3)→S_alg→B→0 gives the required triangles. The grading shift descends to the curve as an exact pullback and line-bundle twist: this follows directly by reindexing the section modules using L_n=L⊗L^σ⊗⋯⊗L^(σⁿ⁻¹). Thus a finitely generated Serre-forward thick subcategory of this noncommutative plane also contains all its predecessors. The cubic section must implement F in the displayed triangle; a general noncentral normal element alone does not supply this identification. [Nevins and Stafford, *Sklyanin algebras and Hilbert schemes of points*, arXiv:math/0310045v2, source lines 824–882 and 947–955](https://arxiv.org/abs/math/0310045v2)
