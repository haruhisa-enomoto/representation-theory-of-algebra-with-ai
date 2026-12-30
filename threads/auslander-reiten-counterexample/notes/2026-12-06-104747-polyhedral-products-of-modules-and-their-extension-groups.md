# Polyhedral products of modules and their extension groups

Date: 2026-12-06T10:47:47+09:00
Agent: Codex
Status: proved/agent for the algebraic constructions and criteria. Independent audit and owner check are outstanding.

Given finitely many modules and a simplicial complex K, one can construct a finite-dimensional algebra and a module whose derived endomorphisms record a gluing prescribed by K. Missing faces control its self-extensions, links control its projective dimension, and complementary subcomplexes control its maps to projectives. These are three different invariants of the same operation.

## Gluing modules along faces

Work over a field k and use finite-dimensional algebras and finite left modules. Let K be a simplicial complex on [r], containing the empty face and every singleton. For each i take an algebra Tᵢ with an idempotent aᵢ for which (1−aᵢ)Tᵢaᵢ=0. Its old corner Rᵢ=aᵢTᵢaᵢ is closed under arrows starting there. Fix Tᵢ-modules Uᵢ and Wᵢ. In T=⊗ Tᵢ use the orthogonal block idempotents

    e_τ = ⊗ᵢ bᵢ,     bᵢ = 1−aᵢ for i∈τ,     bᵢ = aᵢ otherwise.

Set e=Σ_{τ∈K} e_τ, A_K=eTe, U=e(⊗ Uᵢ) and W=e(⊗ Wᵢ). This is an ordinary finite algebra, with a module obtained by restriction. For a face σ write D(σ) for the tensor of the following complexes, one per coordinate:

    i∈σ       RHom_{Tᵢ}(Uᵢ,Wᵢ)
    i∉σ       RHom_{Rᵢ}(aᵢUᵢ,aᵢWᵢ).

For τ⊆σ the map D(σ)→D(τ) restricts in the changed coordinates. These are maps of derived complexes with their coherent compositions.

**Descent.** There is a natural equivalence RHom_{A_K}(U,W) ≃ holim_{σ∈Kᵒᵖ} D(σ). On self-maps this is an equivalence of associative derived algebras. The same construction computes compositions among any finite list of modules. No finiteness of projective dimensions or formality of the input is required.

**Proof.** For σ take the subalgebra on the blocks indexed by subsets of σ. Call it the σ-chart. It is a product tensor of Tᵢ or Rᵢ, with the marks displayed in D(σ). A nonzero string of composable algebra elements in the relative module bar has block indices decreasing under inclusion. This follows from (1−aᵢ)Tᵢaᵢ=0 in each coordinate. Hence every string is in the chart of its largest block. Use the separable base spanned by the block identities. Its relative bar consists of projective resolutions since this base is a finite product of copies of k. For arbitrary marked modules, the complex of bar cochains on the whole corner is the strict limit of the chart cochains. Indeed a compatible family assigns a unique value to every string. Restriction from a chart to the compatible cochains on its proper subcharts is surjective as a map of graded vector spaces: extend a cochain by zero on the remaining strings. The diagram is fibrant for the inverse face order, so this limit computes the homotopy limit. Deconcatenation of strings respects restriction and gives composition. Equivalently one can take the homotopy limit of the derived endomorphism algebras, whose underlying complexes compute this limit.

On a chart the external product functor gives the natural map from the tensor of the derived Hom complexes to derived Hom of the tensor products. It is a quasi-isomorphism: resolve the sources by bounded-above complexes of finite projectives and use the bounded module targets to compute cohomology by Künneth. External product commutes with every indicated restriction as a functor on complexes and hence on their derived categories with their dg enhancements. This supplies the compatible comparison of diagrams, including compositions. The string argument applies also to targets supported on a single block, used below. ∎

## The case of cones

Start with any nonzero Rᵢ-module Vᵢ. For Tᵢ take its one-point extension with one new scalar source, so its source projective Pᵢ has old part Vᵢ and scalar endomorphisms. Use Uᵢ=Wᵢ=Pᵢ and denote the resulting A_K-module by M. Put Eᵢ=Ext*_{Rᵢ}(Vᵢ,Vᵢ) and Ēᵢ=Eᵢ/k·1 as graded vector spaces. For I⊆[r], let K_I be the induced subcomplex. Write C(I) for the graded space whose degree h part is the reduced simplicial cohomology H̃^{h−1}(K_I;k). In particular C(∅)=k in degree zero. Tensor products on the right below use total degree.

**Self-extensions.** As graded vector spaces,

    Ext*_{A_K}(M,M) ≅ ⊕_{I⊆[r]} C(I) ⊗ (⊗_{i∈I} Ēᵢ).

**Proof.** In the descent diagram the chart factors change by the unit k→RHom_{Rᵢ}(Vᵢ,Vᵢ). Split that unit as complexes of vector spaces, using a linear functional on degree-zero cohomology taking 1 to 1. These splittings need not preserve multiplication. The summand indexed by I is the tensor of the reduced factors times the diagram that is k on faces disjoint from I and zero elsewhere. It is a subdiagram of the constant diagram. Its quotient is k on faces meeting I, the right Kan extension of the constant diagram from that subposet. Taking homotopy limits therefore gives the fiber of the restriction from the cochains on the whole face poset to the cochains on the faces meeting I. The first poset has contractible nerve. Intersecting a face with I retracts the second up to homotopy onto the nonempty faces of K_I, since σ∩I⊆σ. The fiber has cohomology C(I), including the convention for I empty. The face poset is finite with bounded chain length, so these homotopy limits commute with tensor by the fixed reduced complexes. Künneth gives the formula. ∎

Here are consequences that can be read off before constructing the algebra. Put J={i | Ēᵢ≠0}. For i∈J let dᵢ be the least degree of Ēᵢ. A minimal nonface is a set outside K all of whose proper subsets belong to K.

- M always has scalar endomorphisms. It has zero positive self-Ext exactly when J is a face.
- Otherwise its first positive self-extension degree is the minimum of |I|−1+Σ_{i∈I}dᵢ over the minimal nonfaces I contained in J.
- Its total positive self-Ext has dimension one exactly when K_J has a unique minimal nonface I and each Ēᵢ with i∈I has total dimension one. Its degree is then |I|−1+Σ dᵢ over those i. The other inputs may have arbitrary self-extensions.

Indeed every such I contributes the cohomology of the boundary of the (|I|−1)-simplex. If L⊆J supports reduced cohomology, choose a smallest minimal nonface I of K_L. That complex contains the entire (|I|−2)-skeleton of the simplex on L, so its reduced cohomology below |I|−2 vanishes. This proves the minimum. If there is only one minimal nonface, every induced subcomplex other than the one on I is a simplex or a cone whenever its reduced cohomology might contribute. Conversely distinct minimal nonfaces give distinct direct summands. All nonempty induced subcomplexes have vertices, so none contributes to degree zero.

## Links and maps to projectives

Use the same cone construction. First suppose the Rᵢ are split over k. A simple on block τ∈K is the product of the new simple in every i∈τ and a chosen old simple Sᵢ in each i∉τ. Denote it by S. In the chart diagram for RHom(M,S), only the τ-chart can have nonzero cohomology. A chart missing a coordinate of τ does not meet the support, and an extra new coordinate gives Hom from Pᵢ to an old simple, which is zero in every degree. At τ the value is ⊗_{i∉τ} RHom_{Rᵢ}(Vᵢ,Sᵢ). A diagram with cohomology at only one vertex here is equivalent to its complex there extended by zero: restrict first to faces containing τ by the zero-valued right Kan extension, then restrict that diagram to its terminal face by extension by zero from that face (left Kan extension there). Equivalently use the homotopy-limit spectral sequence on chains of faces. For a diagram literally supported at τ the normalized complex uses strictly decreasing chains ending at τ; its degree-p factor is the augmented (p−1)-cochain group of the proper cofaces of τ. Those have the nerve of the nonempty face poset of the link. It follows that

    Ext*(M,S) ≅ H̃^{*−1}(link_K τ;k) ⊗ (⊗_{i∉τ} Ext*_{Rᵢ}(Vᵢ,Sᵢ))

with the shift on the link factor and total degree on the right. If l(τ)=1+sup{a | H̃ᵃ(link_K τ;k)≠0}, ignoring faces with acyclic link, then

    pd M = max_{τ} (l(τ) + Σ_{i∉τ} pd Vᵢ).

Indeed a minimal projective resolution detects each nonzero term by a map to a simple. For a facet l(τ)=0. A coordinate lying in every facet makes the link of each face omitting it a cone. Thus M has infinite projective dimension precisely when some infinite-projective-dimension coordinate is omitted by a facet.

The regular target has a different formula, valid over an arbitrary field. Write Uᵢ=Ext*_{Rᵢ}(Vᵢ,Rᵢ) and Q_τ=A_K e_τ. Then

    Ext*(M,Q_τ) ≅ ⊕_{I⊆τ} C(([r]∖τ)∪I) ⊗ (⊗_{i∈I} Ēᵢ) ⊗ (⊗_{i∉τ} Uᵢ).

In fact Q_τ is the restriction of the product projective on τ, which is already supported on the subsets of τ. On a chart with an extra coordinate its local derived Hom vanishes in that coordinate, by projectivity of Pᵢ and the zero new component of the old regular. On faces σ⊆τ its local maps are the tensor of the fixed regular-dual factors outside τ and the earlier unit diagrams inside τ. Extending by zero here is legitimate: faces inside τ are closed under outgoing arrows of Kᵒᵖ, and extension by zero from that subposet is its left Kan extension. Splitting the units yields exactly the support diagrams of the preceding proof. The modules Q_τ sum to the regular module.

**An obstruction.** If K is a proper subcomplex of the simplex, Hom(M,A_K)=0. If also each Uᵢ≠0 then Extⁿ(M,A_K)≠0 for some n>0. For the first statement every complement [r]∖τ contains a vertex. For the second it suffices that some face τ have C([r]∖τ)≠0. To see this combinatorial fact, specialize all Rᵢ and Vᵢ to k. Then A_K is the algebra of the face poset in reverse order, including its empty face, and M is its nonzero constant diagram. This directed algebra has finite global dimension by the finite strict-chain bar resolution. If the projective dimension of M is d>0 its last minimal projective term gives Extᵈ(M,A_K)≠0. Indeed an isomorphism from a summand of that term to its copy in the regular module cannot factor through the radical differential. Projective dimension zero is excluded by Hom(M,A_K)=0. The regular formula in this specialization has just the I=∅ summands and proves the assertion. For general inputs this same summand stays nonzero by Künneth.

## Joins, path fibers and higher products

The descent formula has a direct spatial interpretation when the given endomorphism diagrams model cochains of pairs (Bᵢ,Aᵢ). Assume the coordinate cochain cross-products are equivalences, for instance for CW spaces with degreewise finite-dimensional homology over k. The polyhedral product is the homotopy colimit over K of the products using Bᵢ on σ and Aᵢ outside σ. Cochains take this homotopy colimit to the displayed homotopy limit as associative derived algebras. Every finite simplicial pair has an ordinary realization: take the algebra of the opposite nonempty face poset of Bᵢ with old subposet Aᵢ, and the constant representation. The relative bar on flags is precisely the nerve cochain complex with its cup product. For arbitrary module inputs the descent theorem provides the operation without choosing any spaces.

For the two-vertex complex with no edge the cone case is the double mapping cylinder X←X×Y→Y, hence the join of arbitrary inputs X and Y. A square cycle is the simplicial join of two such complexes. Its algebra and mark are the external products of the two binary constructions. External tensor of the corresponding two reduced classes is their nonzero Yoneda product whenever the classes are nonzero. Gluing can also preserve nonformal information. Using circle cochains on all vertices gives the ordinary marked algebra model of a moment-angle complex. For the induced graphs in Denham and Suciu's theorem the three indicated degree-three classes have a nontrivial triple Massey product in the marked algebra. The theorem above transfers the dg algebra, so the indeterminacy is transferred as well. The topological stable splitting for cones is due to Bahri, Bendersky, Cohen and Gitler. [Bahri et al., exact version, source lines 546–604](https://arxiv.org/abs/0711.4689v2) · [Denham–Suciu, §6.1, source lines 1525–1545 and Figure 2](https://arxiv.org/abs/math/0512497v4)

Finally let Aᵢ→Bᵢ be arbitrary maps of spaces of CW type, choose bᵢ∈Bᵢ, and write Fᵢ for the homotopy fiber over bᵢ. The homotopy fiber of the polyhedral product's structural map to ∏ Bᵢ is itself the polyhedral product of the pairs (cone Fᵢ,Fᵢ). Indeed, take the homotopy colimit in spaces over ∏ Bᵢ. Pullback to the point commutes with homotopy colimits: a space over the base is equivalently its family of homotopy fibers with path transport, and colimits of families are computed at each point. On a chart the fiber is a product, with a contractible factor on σ and Fᵢ elsewhere. Cone inclusions are a mapping-cylinder model for the maps Fᵢ→*. This proves the formula, including for disconnected fibers. In particular the homotopy fiber of X∨Y→X×Y at the wedge point is ΩX * ΩY. Whenever each Fᵢ has an ordinary marked cochain realization satisfying the cross-product condition, the cone construction above gives one for this entire homotopy fiber. [Denham–Suciu, §2.3, fibration of pairs and classifying-space case](https://arxiv.org/abs/math/0512497v4)
