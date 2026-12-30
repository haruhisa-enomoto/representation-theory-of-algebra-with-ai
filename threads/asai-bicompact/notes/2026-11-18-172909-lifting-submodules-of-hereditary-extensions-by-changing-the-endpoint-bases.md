# Lifting submodules of hereditary extensions by changing the endpoint bases

Date: 2026-11-18T17:29:09+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent audit and owner check are pending.

Let H be a finite acyclic quiver. For a finite list Lᵢ of geometric H-representations consider the following property. On one integral arithmetic model, after a single localization, every quiver Grassmannian of ⊕ᵢ Lᵢⁿⁱ is universally open over the base, for all multiplicities nᵢ and subdimension vectors. The [four-cut specialization theorem](2026-11-18-115549-euclidean-cuts-and-wild-regular-coefficients.md#applying-the-submodule-result-in-four-directions) proves every-field Asai when a list of coefficients on any one cut has this property. It also proves every-field Asai on the one-point extension of a hereditary algebra by any coefficient whose powers have the property, using submodules as kernels of its attachments. The hypotheses below concern the algebra over the algebraic closure of its given field.

**Theorem.** Take short exact sequences of fixed finite H-modules

    ξᵢ : 0 → Bᵢ → Lᵢ → Aᵢ → 0.

Suppose the lists (Aᵢ) and (Bᵢ) separately have the property above. It suffices that the following map be onto for every i,j:

    Hom_H(Bᵢ,Bⱼ) ⊕ Hom_H(Aᵢ,Aⱼ) → Ext¹_H(Aᵢ,Bⱼ),
                          (f,g) ↦ f_*ξᵢ − g*ξⱼ.                         (1)

Here f_* is pushout and g* is pullback. Then the entire list (Lᵢ) has the property. In particular it holds for the middle term of every nonsplit extension of two such coefficients with one-dimensional extension space, and for their universal extensions with arbitrary extension-space dimension. The criterion is also valid in the smaller path quiver obtained by deleting linear combinations of parallel arrows acting as zero on all Lᵢ. Their actions on submodules, quotients and the two fixed endpoints are then zero as well.

## Submodules with variable extension matrices

Spread the fixed data over a common arithmetic base, including vertex splittings of the sequences, bases for the finitely many Hom spaces and constant ranks of their differentials. Represent ξᵢ by the off-diagonal arrow matrices in the splitting Bᵢ⊕Aᵢ. All arrow matrices in these off-diagonal positions are allowed over a hereditary quiver. The arrow cokernel computes Ext¹, and (1) is expressed by multiplying the off-diagonal representatives by endpoint maps modulo vertex coboundaries. Its surjectivity spreads by finitely many minors. The separate universal openness hypotheses persist by base change. One may enlarge the domain of definition within the geometric field to spread the chosen coefficient decompositions and bases.

Fix multiplicities. Write B=⊕ Bᵢⁿⁱ, A=⊕ Aᵢⁿⁱ, and let T be the affine space of all arrow entries η from the tail spaces of A to the head spaces of B. Denote the resulting representation on B⊕A by L(η). To parametrize a submodule choose its intersection R with B and projection P in A. Choose a vertex map hᵥ:Pᵥ→Bᵥ/Rᵥ for each v. The inverse image of its graph in B⊕P has the desired intersection and projection. Invariance under an arrow a:u→v amounts to

    (B/R)_a hᵤ + πᵥ η_a|Pᵤ − hᵥ P_a = 0.                               (2)

Over the product of the two Grassmannians, the restrictions and projections of the unrestricted η_a surject onto ⊕_a Hom(Pᵤ,(B/R)ᵥ). They are maps of vector bundles, with local splittings by vertex frames. Hence the solutions (η,h) of (2) form a vector bundle over that product. These spaces are universally open over the arithmetic base and carry the represented submodule itself. Every geometric submodule of any extension is obtained in this way. For the related graph description of quiver Grassmannian strata and their affine fibres see Cerulli Irelli, Esposito, Franzen and Reineke, version 4, source CEFR.tex lines 526–560. [Cell decompositions and algebraicity of cohomology for quiver Grassmannians](https://arxiv.org/abs/1804.07736v4)

## Returning to the prescribed extension

Let η₀ be the entries of ⊕ Lᵢⁿⁱ. The group of block upper triangular vertex changes with diagonal in Aut_H(B)×Aut_H(A) and arbitrary upper blocks Homₖ(Aᵥ,Bᵥ) acts on T. The group is smooth after the localization already made. Indeed each automorphism group is the invertible open in its endomorphism vector bundle. These bundles in arbitrary multiplicities are sums of the spread fixed Hom blocks. The orbit map to T based at η₀ has differential whose off-diagonal vertex terms give all arrow coboundaries. Modulo those terms its diagonal contribution is exactly (1), separately on each ordered pair of summands and each multiplicity matrix entry. Thus the differential is onto in every geometric fibre, uniformly in the multiplicities. The orbit map is smooth near the identity section by the relative Jacobian criterion. Equivariance also gives smoothness at its translates.

Pull the solution bundle of (2) back along this smooth orbit map, using its smooth neighborhood of the identity. The pullback projects smoothly to the solution bundle, so it too is universally open over the arithmetic base. The inverse vertex change takes its submodule in L(η) to one in the fixed L(η₀). Every geometric submodule of L(η₀) occurs by using the identity change. These covering maps imply universal openness of its Grassmannians, since after any base change the image of an open is the union of the images of its open preimages in the covering families. The finitely many initial rank conditions give one base for all multiplicities.

## Universal extensions and ordered summands

For fixed lists (Aᵢ) and (Bⱼ) with the respective openness properties, write eᵢⱼ=dim Ext¹(Aᵢ,Bⱼ). For each i take the extension of Aᵢ by ⊕ⱼ Bⱼᵉⁱʲ whose entries are chosen bases of these Ext¹ spaces. In (1), maps from the repeated Bⱼ summands to those in any target kernel using arbitrary scalar matrices on each j already span the full target. This proves the joint result for all the resulting middle terms and all mixed powers. The dual assertion uses universal coextensions. The separate lifting properties can themselves be established by earlier applications of the theorem.

For a split decomposition into ordered groups, it is enough that the mixed powers of each group have the property and that Ext¹_H(F,G)=0 whenever F is in an earlier group and G in a later one. At each step use the earlier summands for the projection and later ones for the intersection, with zero extension class. In particular form the directed graph of the geometric indecomposable summands with an edge i→j for Ext¹_H(Lᵢ,Lⱼ)≠0. It suffices to establish uniform openness separately on each strongly connected component. Order the components in reverse topological order and apply the split assertion. An acyclic graph of rigid summands always suffices. Rigidity of the individual modules gives the singleton openness by the hereditary arrow differential. The [removal of preprojectives and preinjectives](2026-11-18-115549-euclidean-cuts-and-wild-regular-coefficients.md#submodule-varieties-of-fixed-hereditary-representations) allows this test on just the wild regular part of each of the four cuts.

There is a further split version for a recursive partition into two groups. At a given split, compute the directional Ext vanishing for the two whole groups after deleting their common zero linear combinations of arrows. Quiver Grassmannians and graph maps between a submodule of the projected group and a quotient of the intersected group use precisely the surviving arrow equations. The split proof therefore works at each such partition. Groups with disjoint vertex support satisfy this test automatically, since after deletion there is no surviving arrow from the support of one to the support of the other.

## Canonical implications

On all four hereditary cuts, one-way extensions among regular summands are allowed. For each cut of a failure at least one wild component must retain a regular group with a directed extension cycle whose mixed powers resist lifting. The open-orbit condition (1) also permits nonsplit constructions with large extension spaces. Establishing such a filtration for the general regular coefficient remains open.
