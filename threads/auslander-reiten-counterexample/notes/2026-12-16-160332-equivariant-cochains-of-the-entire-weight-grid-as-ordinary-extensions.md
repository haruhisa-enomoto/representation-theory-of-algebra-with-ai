# Equivariant cochains of the entire weight grid as ordinary extensions

Date: 2026-12-16T16:03:32+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

The first and last occurrences of the three-sphere in the integral example are related by a change from ordinary to equivariant cochains. Here the change works **simultaneously for the maps between all weights**, with their compositions, in arbitrary dimension and with any set of missing faces. Both ends of this comparison can be built from ordinary modules over finite free algebras as long as each label set is finite.

Let K be a simplicial complex on [d] containing ∅. Let the labels α range over a product of finite nonempty sets of sizes mᵢ. Write S(α,β) for the coordinates where two labels differ. Work over any commutative k. Put

    P = k[v₁,…,v_d],    |vᵢ|=2,        k[K] = P/(v_I : I∉K),
    v_I = ∏_{i∈I} vᵢ.

Define the P-linear dg category 𝓑 by

    𝓑(α,β) = v_{S(α,β)} k[K],                  d=0.                       (1)

Composition is multiplication, since a change between the first and last labels requires at least one change along the way. For a nonface the corresponding complex is zero.

**Theorem.**

* The derived fibre of (1) at v=0 is the dg category on the ordinary [ARC face marks N_α](2026-12-16-095021-relative-cochains-on-a-moment-angle-space-compute-the-multiweight-category.md). This fibre model has strict anticommuting contractions which act by derivations on composition. Their homotopy invariants recover (1).
* A finite ordinary algebra and ordinary modules have (1) as their dg category of derived maps after forgetting the P-structure. Everything can be chosen finite free over ℤ with the assertion preserved by every base change. This is a separate realization from the face marks. The central polynomial action is specified on their derived map model.
* Over a field one can additionally require all the modules in the second assertion to have infinite grade by tensoring with a scalar exceptional point of infinite grade. This last step uses [the independent ARC input](2026-12-12-101932-two-polynomial-extension-rings-give-a-type-ii-witness-over-every-field.md#one-integral-algebra). The first two assertions need no exceptional point of infinite grade.

In particular (1) is more than the Stanley–Reisner ring of each diagonal entry. An arrow changing coordinate i is divisible by vᵢ. A path changing it twice can give vᵢ², which vanishes in the small cellular model of the fibre. Equivariant cochains retain these products.

## 1. Taking the fibre and recovering the category

Use the commutative Koszul model for k over P. For S=S(α,β) the derived fibre has morphisms

    v_S k[K] ⊗ Λ(u₁,…,u_d),            |uᵢ|=1,          duᵢ=vᵢ.             (2)

The tensor here is over k. This computes the derived tensor on all morphisms with its multiplication by the free Koszul resolution. Project to the cellular model by setting vᵢ² and vᵢuᵢ equal to zero. The kernel is the sum of multidegrees with a repeated coordinate, counting vᵢ and uᵢ once each. In such a coordinate j there are two choices, with uⱼ or with one more vⱼ. Both still include vⱼ, hence the face and divisibility conditions are unchanged. Toggling that last factor from vⱼ to uⱼ with the Koszul sign contracts the multidegree. This proves the first equivalence by [the relative cochain theorem](2026-12-16-095021-relative-cochains-on-a-moment-angle-space-compute-the-multiweight-category.md#3-taking-the-limit), including all products.

On (2) keep hᵢ=∂_{uᵢ} in degree −1. These commute with the differential in the graded sense, square to zero and anticommute. They preserve all the indicated ideals. Take invariants in the derived sense over their exterior algebra. The [cell resolution for two contractions](2026-12-16-160047-the-first-sphere-inside-the-last-extension-and-its-three-hopf-coefficients.md#2-the-invariant) works with d factors. It gives (2) with variables tᵢ of degree two adjoined and differential duᵢ=vᵢ−tᵢ. Multiplication is the ordinary one. Indeed the cell resolution has diagonal given by summing over ordered additive decompositions of a multi-index, with each hᵢ primitive, so convolution gives exactly this product. Evaluating tᵢ at vᵢ and uᵢ at zero is a multiplicative quasi-isomorphism to (1). Each vᵢ−tᵢ is monic up to sign in the new variable. Division works with arbitrary coefficient modules, including all these ideals. This proves recovery.

For one label the polynomial ring modulo nonfaces is the standard cohomology of the Borel construction on the moment-angle space. One can read the same monomials from the cells of the union of coordinate products of ℂP^∞. The ideal v_S consists of relative cochains for the union of the parts where one of the required coordinates is at the basepoint. This is also visible from the individual Thom classes. The assertions above concern the explicit associative models with contractions. We do not use an equivariant refinement of the ambient module categories.

For two vertices with their edge missing the topology behind the two constructions is Ganea's homotopy fibre

    ΩX ∗ ΩY → X ∨ Y → X × Y,               X=Y=ℂP^∞.

See [Bahri–Bendersky–Cohen–Gitler](https://arxiv.org/abs/0711.4689v2), local `references/items/arxiv/0711.4689v2/source/arxiv-source.tex` lines 778–785 and 814–826 for the polyhedral product statement and credit to Ganea. Indeed pulling the product of the two based path fibrations back to the wedge gives the union PX × ΩY and ΩX × PY along ΩX × ΩY, a model of the join. This explains both appearances of the sphere in terms of a single fibre. Algebraically v₁v₂=0 is the missing edge, and the two contractions detect it by [the unit secondary operation](2026-12-16-160047-the-first-sphere-inside-the-last-extension-and-its-three-hopf-coefficients.md#3-the-two-geometric-extremes).

## 2. One coordinate as an ordinary algebra

We give details of the dg comparison, since degreewise ranks of extensions would not justify descent. For m labels let A be the radical-square-zero two-cycle on 0,1, let e denote vertex 0, and let T=k^m. Use the triangular algebra

    W = ( A    Ae ⊗ₖ T )
        ( 0        T    ).

Right modules have a core A-module Q, m vector spaces at the tags and a map from Qe to each tag. The algebra is free of rank 4+3m. Use the module N_i with core the vertex simple at 0, just one nonzero tag k at i and the identity to that tag. At the inactive face restrict to T, retaining just the tags.

The map category of the N_i has model

    i→i : k[v],      i→j : v k[v] if i≠j,      |v|=2.                     (3)

Restriction to the tags is evaluation at v=0 and sends mixed arrows to zero.

For the core use the periodic resolution Q, with Q^{−n} the right projective at n mod 2 for n≥0 and maps given by the arrows. It is exact below 0 by the radical-square-zero relations. The degree-two cycle t shifting the resolution by two via identities, zero beyond the end, and its powers give the whole endomorphism ring in cohomology. This follows by applying Hom into the vertex simple. Write D=Qe, and let Z_i be the tag module concentrated at i. The augmentation gives a tuple q_i from D to these tags. In formulas with all tags, repeat D at each one. Put C=cone(1_D), with inclusion l:D→C on the target copy. A W-projective resolution of N_i uses Q with tags

    T_i = Z_i ⊕ C,                D → T_i,        x ↦ (q_i x, l x).

Indeed at each degree the arrow on each tag is a split injection with projective cokernel, so the terms are sums of induced core projectives and tag projectives. The augmentation on tags is projection and the extra summands are contractible.

We lift each positive generator v:i→j to the **same** core t. Write t_D for its restriction and t_C for the induced closed map on C. Choose a degree-two closed map b_j:C→Z_j extending q_j t_D along l. This is possible because the latter map is nullhomotopic, as D is homotopy equivalent to k. On tags use

    T_i → C → T_j,         projection followed by (b_j,t_C).

This is compatible with the arrows. In any path of n positive generators the tag map on C is (b_j t_C^{n−1},t_C^n) at the final target, and it kills the initial Z_i. Thus all products are independent of the intermediate labels, as required by (3).

For completeness, restriction to the core computes the maps in every positive degree. The mapping fibre for a tagged module has the core maps and tag maps as source of the comparison, and the maps from the evaluated source core to the target tags as target. This follows by the two-term induced resolution of the diagram, or by the split injections in the projective model. At N_i,N_j the tag maps contribute k only for i=j in degree zero. The target contributes k in degree zero. The core scalars already surject to it. Thus in degree zero only the common scalar for i=j survives, and the lifted positive powers give a quasi-isomorphism from (3). This works over k even for the infinite periodic resolution, which is bounded above and termwise projective.

On the tag side use the subcategory of maps T_i→T_j preserving Z_i→Z_j, meaning that the Z_i summand maps into the Z_j summand. Inclusion into all maps and projection to the maps of the Z_i are quasi-isomorphisms, since the complementary summands use the contractible C. Every lifted generator restricts to this subcategory and projects to zero there. This gives a comparison of the entire restriction diagram.

## 3. The face diagram

At σ∈K take the tensor product A_σ of Wᵢ for i∈σ and Tᵢ otherwise, with Wᵢ,Tᵢ as above for mᵢ labels. Here the subscript i denotes a coordinate. For τ⊂σ let ρ_{στ} be restriction to the corresponding tag corners in the removed coordinates. These exact functors compose strictly and preserve projectives, by the free columns over each tag copy of k. Use diagrams with arrows

    ρ_{στ} X_σ → X_τ

compatible on triples. This is an ordinary module category. Put A_σ on the diagonal and the bimodule ρ_{στ}(A_σ) in row σ, column τ for each strict inclusion, with product given by composition of corner restrictions. The entries are finite free over k. The label α gives the diagram of restrictions of the exterior product of all the N_{αᵢ}, with identity arrows. The product is formed even if [d] itself is absent.

Use also the diagram of restrictions of the exterior product of the projective resolutions in §2. It resolves the mark blockwise, by the splittings on underlying k-complexes. The derived maps of the marked diagrams are computed by the homotopy limit of the block map categories with their restriction arrows. Here are details with this orientation. Resolve the projective-valued diagram by the simplicial sum on strict descending face chains, inducing at the last face the restriction of the initial value. Induction preserves projectives by evaluation. The resolution is exact at each face by adjoining the face to the chain. It is bounded above with projective terms. Applying Hom into the projective-valued diagram gives the chain cochains of the block maps, since each transition is the identity after restriction. Cutting chains and composing restricted maps gives the cup composition. Equivalently such cochains act on the induced resolution by applying the cochain to the initial part of a chain and retaining the tail. The chain differential gives the alternating faces and the internal differential with the tensor sign. Augmentation recovers the original cochain, so this is a multiplicative derived comparison.

At each face replace active map categories by (3), and inactive ones by the subcategory preserving the Z summands. Their tensors map compatibly to the actual block maps by the explicit lifts. These maps are quasi-isomorphisms. One can check this by composing at each target with its augmentation to the ordinary module. The Hom complexes into those modules are tensor products of the coordinate Hom complexes, since the number of terms in each given degree is finite and the projectives are finite. For an active coordinate the comparison is a quasi-isomorphism from (3) by §2. It is a homotopy equivalence on underlying k-complexes, since the comparison with the augmentation has split free cohomology and is defined over ℤ with free terms. For an inactive coordinate use the explicit contractible summands. Thus tensoring incurs no extra terms. Projection from the inactive subcategory to the Z summands now gives the diagram (3) with vᵢ specialized to zero when i is removed.

For a fixed monomial, the contributing faces are exactly those containing its support, provided this support contains the change set S. Otherwise there is no contribution. The nonempty diagram is constant on the indicated faces and extends by zero. In the chain cochains a nonzero term requires the last face, hence the whole descending chain, to contain the support. Adjoining the support contracts the positive chain degrees. So the strictly compatible families already compute the limit including products. They are exactly (1). This proves the ordinary realization.

Finally, tensoring every object by the same exceptional point of infinite grade preserves the map category and kills its maps into the regular target. For the former use the identity on a resolution of this point together with the exterior comparison into ordinary target modules. For the latter the regular-target cochains have an acyclic factor. Over a field this proves the last assertion and concludes the comparison.
