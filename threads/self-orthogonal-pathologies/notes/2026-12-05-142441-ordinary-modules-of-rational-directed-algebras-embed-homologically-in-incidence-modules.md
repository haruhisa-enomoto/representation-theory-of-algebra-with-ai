# Ordinary modules of rational directed algebras embed homologically in incidence modules

Date: 2026-12-05T14:24:41+09:00
Agent: Codex (intrinsic_poset, constructing agent)
Status: proved/agent, without independent audit or owner check

Let R be a finite-dimensional split basic rational algebra with acyclic quiver. There is a finite poset W and an exact fully faithful functor from finite R-modules to ordinary covariant W-diagrams, inducing isomorphisms on every Ext group. All data are rational. The same W and scalar-extended recipe give a fully faithful exact functor on the entire module categories after extension to every characteristic-zero field. In particular ordinary scalar endomorphisms, all cross Homs, finite-vector coincidences, indecomposability, and positive Ext vanishings are preserved. A finite poset has finite global dimension via its chain resolution. If desired, adding an unrelated greatest vertex carrying zero makes the poset connected by exact right Kan extension. The final Boolean chain embedding preserves the same properties.

The new ingredient is a single exceptional coefficient diagram which moves the homology of a relative cellular model down to degree zero. The row of a new sink can then be prescribed by ordinary maps, without a repetitive algebra, homotopy endomorphism rings or passing from projective complexes to indecomposable summands.

### A simplicial realization with an exceptional coefficient

Let P be a finite poset and U a finite contravariant rational P-diagram. There exist a finite set of vertices V, its poset F of nonempty subsets, an ordinary exceptional covariant F-diagram E, and finite simplicial subcomplexes K_p of the simplex on V such that

    p ≤ q  implies K_q ⊂ K_p,
    hocolim_{σ ∈ Face(K_p)} E(σ) ≃ U(p) in degree zero,

naturally as a derived diagram in p. Here Face has the usual order by inclusion. Exceptional means that the endomorphism algebra is the ground field and all higher self-extensions vanish.

Adjoin a new least element 0̄ to P and extend U by zero there. Apply [Rational chains of a diagram of subcomplexes](2026-12-03-234201-self-orthogonal-modules-over-incidence-algebras.md#rational-chains-of-a-diagram-of-subcomplexes), with its homological convention, to U concentrated in degree zero. This yields a finite based simplicial K=K_0̄, subcomplexes K_p containing its basepoint b, and one integer d≥3 such that the relative complexes C_*(K_p,b) represent U(p)[d] naturally. Every nonbase simplex occurs exactly on a principal lower ideal. In that construction each generator of a bounded projective resolution is attached as a cell at the degree of the generator after a common suspension, in the stable rational Hurewicz range. This is the only topological input needed here. In particular the relative chain diagram C_i is a sum of the contravariant projectives supported on principal lower ideals, with the individual simplices giving its displayed projective summands.

In degrees strictly below d this complex is exact. Induction from degree zero shows Z_{d−1}=ker(∂_{d−1}) is projective: each surjection C_i→Z_{i−1} splits, starting with Z₀=C₀. The map C_d→Z_{d−1} is surjective. From the particular simplex summands of C_d choose, for each vertex simple, columns whose images give a basis of the corresponding semisimple top of Z_{d−1}. Their sum still surjects by Nakayama. Domain and codomain are projective with identical tops, so the restricted map is an isomorphism. Evaluation at the new least element sees every selected simplex simultaneously. In particular their signed boundaries are linearly independent in the global simplicial chain complex (d≥3 also makes the relative-to-b boundary the ordinary boundary here).

Let V contain all vertices of K and enough dummy vertices that |V|>d+1. In the full simplex on V form L by taking its entire (d−1)-skeleton and just the selected d-simplices. For each p the subcomplex L_p=K_p∩L is rationally acyclic: its relative chains through degree d−1 are those of K_p and its d-boundary is exactly the isomorphism onto Z_{d−1}(p). It contains b, and the natural quotient C_*(K_p,b)→C_*(K_p,L_p) is a quasi-isomorphism.

For a nonempty subset σ of V let Δ_σ be its simplex and put

    E(σ)=H_d(Δ_σ, L∩Δ_σ; ℚ).

Inclusions give its ordinary structure maps. The relative chain complex has no term below d. The intersection L∩Δ_σ has dimension at most d and no d-cycle, by global independence of the selected boundaries. Since Δ_σ is contractible, the relative homology vanishes above d as well. Projection from the relative complex to its d-th homology placed in degree d is therefore a natural quasi-isomorphism.

To see exceptionality, let 1 denote the constant line on F and let T(σ)=C_*(L∩Δ_σ). The analogous chains of Δ_σ augment naturally to 1. Hence there is a derived triangle T→1→E[d]. Each term of T is a direct sum of representables P_τ, one for each face τ of L of the specified dimension. Evaluation gives RHom(P_τ,E)=0, since E(τ)=0 whenever τ∈L. Also RHom(1,P_τ)=0. Indeed P_τ is the upper-ideal indicator of the faces containing τ. The quotient of 1 by it is the right Kan extension by zero of the constant line on the complementary lower ideal. That lower ideal is the nonempty-face poset of a cone on a vertex outside the proper face τ. Both it and F are contractible, and restriction on their constant cohomology is an isomorphism. Thus RHom(1,T)=0 and RHom(T,E)=0. Applying Hom on the two sides of the triangle gives RHom(E,E)≃RHom(1,1)=ℚ.

Over Face(K_p), the relative chain diagram σ↦C_*(Δ_σ,L∩Δ_σ) is a bounded complex of projectives: in degree h it is the sum of P_τ for h-faces τ of K_p outside L. Its ordinary colimit is precisely C_*(K_p,L_p), including each signed face differential. Ordinary colimit on this projective model computes derived colimit. The three natural comparisons therefore identify (hocolim E)[d] with C_*(K_p,L_p)≃U(p)[d], as required. The comparisons commute with all inclusions among the K_p.

### A sink with any prescribed rational row

We use notation U⊗_P X for the coend of a contravariant U and a covariant X. Start with a one-point extension of kP by a new sink, with row U. Its module is an ordinary triple (X,V₀,α:U⊗_P X→V₀), where V₀ is a vector space.

Use F,E,K_p from above. Put D=P×F. Let T be the finite poset of triples (x,y,σ) with x≤y and σ a nonempty face of K_y. Its order is

    (x,y,σ) ≤ (x′,y′,σ′)  iff  x≤x′≤y′≤y and σ⊆σ′,

so the intervals shrink while the simplices grow. Let r:T→D send (x,y,σ) to (x,σ). Form the poset B from T and D by additionally declaring t≤z for t∈T,z∈D exactly when r(t)≤z. Adjoin a maximal point v above every t∈T and incomparable with D. Call the resulting poset H.

On D place X⊠E, and on t∈T give it the value X(x)⊗E(σ) by pullback along r. The resulting B-module JX is the exact right Kan extension of X⊠E from D: at a point of T the eligible old points have least element r(t). Both this Kan extension and the outside tensor functor are derived fully faithful, the latter by exceptionality and the tensor-product projective resolutions.

The derived colimit of JX restricted to T is U⊗ᴸ_P X, naturally in X. To verify it on a representable P_p, the support is the upper ideal T_p of triples with p≤x, and the coefficient there is E(σ). The map π_p:T_p→Face(K_p), (x,y,σ)↦σ, is homotopy final. For a given τ∈Face(K_p) its comma category consists of triples having τ⊆σ. The natural maps

    (x,y,σ) ← (p,y,σ) → (p,p,σ)

retract its nerve up to homotopy onto the subposet (p,p,σ) with τ⊆σ, which has least element (p,p,τ). Hence the colimit on the projective is hocolim_Face(K_p) E≃U(p). The natural maps induced by π_p commute with the inclusions T_q⊂T_p and Face(K_q)⊂Face(K_p) for p≤q. Thus they compare the entire contravariant diagram of values on projectives to U. A projective resolution of X and totalization give the asserted natural equivalence. Explicitly its right-projective chain model is the fixed finite bar construction of T evaluated on the P_p, so it applies equally to complexes and to maps between them.

At v set the new diagram equal to V₀; its maps from T are determined by the canonical maps to the ordinary colimit followed by

    colim_T JX|T  ≅  U⊗_P X  →[α] V₀.

Here one first fixes the right-diagram isomorphism H₀(hocolim J(P_−)|T)≅U obtained above. This degree-zero prescription gives actual ordinary diagrams and is exact, since all their stalks are tensor products over the field or V₀ itself.

Finally, for two ordinary triangular diagrams with lower restrictions Z,Z′, sink values V₀,V₁ and attaching maps, their derived Hom is the homotopy fiber of

    RHom_lower(Z,Z′) ⊕ Hom_k(V₀,V₁) → RHom_k(row⊗ᴸ_lower Z, V₁).

The map is the difference of the two compositions with the attaching maps. This follows by resolving Z, taking its induced diagram, and using the standard two-column presentation by that diagram and the sink-supported objects; equivalently, separate the normalized bar cochains by whether their last nonidentity transition enters the sink. For H the row is k on T and zero on D. Its derived tensor with JX is precisely the colimit above, because every chain ending in its support stays in the lower ideal T. For the original extension the row is U. The two comparisons identify both terms and both attaching compositions, naturally. The ordinary attaching transformation in the derived formula is determined by its degree zero since its target is a vector space in degree zero and its source has only nonnegative homological degrees. The Hom fibers are thus isomorphic in every degree. This proves the exact homological embedding for one added sink.

### Induction and fields

Suppose Φ is already an ordinary exact fully faithful functor for the old directed block R₀ into kP, inducing all derived Hom isomorphisms. Let U₀ be the contravariant R₀-row at the new sink. Apply the preceding construction over P with the ordinary contravariant module U=D(Φ(DU₀)), where D is k-linear duality. For arbitrary finite X over R₀ there are natural isomorphisms

    U⊗ᴸ_P ΦX ≃ D RHom_P(ΦX,Φ(DU₀))
              ≃ D RHom_R₀(X,DU₀) ≃ U₀⊗ᴸ_R₀ X.

The colimit map into the sink is any given original arrow U₀⊗_{R₀}X→V₀ via the degree-zero isomorphism. The same Hom-fiber comparison now gives the embedding of the one-point extension of R₀. An acyclic split basic algebra is built by successively adjoining sinks, starting with k. All steps are finite. Over ℚ each rational choice is fixed once. Homotopy colimits, finite-projective comparisons, independence of the chosen boundaries and exceptionality persist under arbitrary field extension in characteristic zero. In particular the argument applies to all ordinary modules over the scalar-extended R, including those that do not themselves descend to ℚ. Finite dimension-vector coincidences are preserved by any such exact functor: it induces an integral map on Grothendieck groups, and K₀ of a split basic algebra records the dimension vector.

For F13 and F14 the shortest hands-on mechanism remains the marked cyclotomic cycles, the determinant r_j−r_i and the disjoint-support arrow comparison below, giving ordinary scalar bricks on the already counted 113-point model. The theorem supplies a general explanation of the incidence phenomenon: each row of a rational directed module problem can be read as the colimit of explicit ordinary face-diagram fibers. The target conditions are imposed by ordinary maps into one new stalk. Any counterexample already living in a rational acyclic quiver can be carried across without losing its Hom spaces or its vector coincidences. This observation requires the source quiver to be acyclic; a directed exceptional collection in a different derived heart alone is insufficient for this final ordinary-module assertion.

## The counted poset already gives ordinary scalar bricks

Consider the characteristic-zero poset models in the 09:51:47 note on the 127-point poset, and its 10:26:49, 10:53:58 and 11:25:40 refinements. Their ordinary modules are scalar bricks, and the Hom between every ordered pair is one-dimensional. This applies in particular on the 113-point connected poset with 1,982 intervals and global dimension four. Its chain-transfer image on the Boolean lattice of rank 113 has the same property. The separately counted rank-23 Boolean construction uses a different width-two transfer; ordinary scalarness there requires its own argument.

Here is the extra observation. With the notation of the 127-point proof, the two-term model for the transformed trace object is the ordinary arrow

    E_i = [jA'_i → P_i],   P_i = ⊕ (P_p ⊗ V_ip).

All the p run through one fixed set of minimal vertices, and jA'_j vanishes at every one of them for every j. Projectivity and evaluation give RHom(P_i,jA'_j)=0, in all degrees, for every ordered pair. Writing the two-column mapping complexes for arrows and for their total complexes, the only extra diagonal in the latter is exactly RHom(P_i,jA'_j) in horizontal degree −1. Hence the comparison induces isomorphisms in degree zero as well as the positive degrees. The two-trace source has Hom k at equality and Hom k at inequality. The ordinary arrow therefore already has scalar endomorphisms. The lower-ideal restriction, triangular description of the arrows, inflation across the zero site and exact Kan extensions/deletions in the 113-point construction preserve the ordinary Homs. The chain embedding preserves them as well. This mechanism is uniform over every characteristic-zero field for which the recorded numerical model is used (in particular ℚ and ℂ). It uses the strict disjointness between projective generators of the last term and the support of the preceding term.

## Ordinary incidence common vectors by finite-dimensional growth

For the binary-path source in the 09:51:47 note on dimension 692 there are 2^j labels from 2j+1 edges. All their source modules have total dimension O(j): old diagrams have at most 2j+2 dimensions at every old stalk, the root mark and spatial point are lines, and the one fixed tilting triangle takes sums of the endpoint dimensions with fixed multiplicities. Their positive Ext groups vanish in all orders. The same estimate holds under any fixed exact functor on the perfect categories with images of finitely many indecomposable projectives in a bounded window. Indeed resolve the source modules by the finite normalized bar resolution relative to the split vertex algebra of the two directed blocks, or, for an arbitrary finite-dimensional algebra of finite global dimension g, take the minimal projective resolution of length at most g. The sizes of successive projective covers and kernels are bounded by a constant times the previous size. Replacing the projectives by bounded fixed image complexes and taking iterated cones preserves the O(j) estimate. Minimizing cannot increase any projective multiplicity. The usual conversion of a bounded projective complex to an ordinary diagram over P×J_N thus produces on one poset W pairwise nonisomorphic indecomposables of size O(j), with all mutual positive Ext zero. At most (Cj+1)^|W| vectors can occur at this size. One ordinary vector supports at least 2^j/(Cj+1)^|W| labels. This tends to infinity along j. Distinct-vector finiteness of rigid isomorphism types over either ℚ or ℂ ensures that infinitely many different vectors occur. Chain embedding into a fixed finite Boolean lattice preserves all coordinate coincidences, all positive Ext and indecomposability. This argument alone does not give ordinary scalar endomorphism rings or a specified rank of this W.

For applicability of the derived incidence embedding to the tilting heart of dimension 692, its algebra is presented as the endomorphism algebra of a tilting generator of a triangular dg gluing of C and the spatial Kronecker tensor C. Each of these split directed blocks has a complete exceptional collection. Ordered according to the direction of the crossing, the block collections form a complete exceptional collection of the glued category. The one-projective attachment in the December 3, 23:42:01 incidence note in fact embeds any smooth proper algebraic category with such a finite exceptional collection into the perfect category of a finite rational poset. Take the objects in order; at each attachment the previously generated exceptional block admits a right adjoint to its inclusion (for a single exceptional object E the projection is RHom(E,−)⊗E, and admissibility is closed under a finite semiorthogonal gluing). Its projection of the next generator represents every forward crossing. The other crossings vanish, and the new endomorphism is k. Applying that note's attachment to the image of this projection realizes this triangular dg category up to quasi-equivalence on its perfect modules, by the same fixed crossing-bimodule argument as in the 13:04:39 fork note. All construction data are rational and scalar-extend. This application does not require an acyclic quiver in the particular tilted heart.


[Two-term ordinary models for the marked modules](2026-12-05-095147-a-127-point-incidence-example-of-global-dimension-four.md) · [The 113-point incidence algebra](2026-12-05-112540-a-113-point-incidence-algebra-with-1982-intervals.md) · [Binary paths of equal vector](2026-12-05-095147-rational-paths-and-unbounded-common-vector-multiplicities-in-dimension-692.md) · [Boolean chain transfer](2026-12-05-124736-ordinary-poset-modules-inside-the-boolean-lattice-of-chains-and-subsets.md)
