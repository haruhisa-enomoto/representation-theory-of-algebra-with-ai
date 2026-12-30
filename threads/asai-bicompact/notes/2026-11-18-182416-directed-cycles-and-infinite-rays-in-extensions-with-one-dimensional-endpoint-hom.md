# Directed cycles and infinite rays in extensions with one-dimensional endpoint Hom

Date: 2026-11-18T18:24:16+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent audit and owner check are pending.

Fix finite modules M,N over a finite-dimensional algebra A over any field k. Let 𝒯 and ℱ be sets of isomorphism types of finite nonzero endpoint modules satisfying

    Hom(M,F)=Hom(T,N)=0,       dimₖ Hom(M,T)=dimₖ Hom(F,N)=1

for all T∈𝒯, F∈ℱ. The sets may be infinite. At each vertex choose a nonzero map m_T:M→T or n_F:F→N. Define a bipartite directed graph by the two rules

    T → F   if pullback along m_T is nonzero on Ext¹_A(T,F),
    F → T   if pushout along n_F is nonzero on Ext¹_A(T,F).

The choices of generators do not affect the graph. A witness is a nonzero module with both Hom vanishings against M,N.

**Theorem.** A finite witness which is an extension of a sum of upper types T by a sum of lower types F exists exactly when the graph has a directed cycle. One copy of each vertex on a shortest cycle suffices. A witness given by an extension of arbitrary direct sums of the same endpoint types exists exactly when the graph has a directed cycle or a one-way infinite directed path with distinct vertices. The latter gives an explicit countable witness in an acyclic graph. These statements hold over the starting field.

## The finite and infinite connecting maps

Take a sequence 0→⊕ Fⱼ→W→⊕ Tᵢ→0, indexing copies individually. Its extension entries eⱼᵢ give pullbacks along the chosen m and pushouts along the chosen n. For fixed upper copy i there are only finitely many nonzero classes eⱼᵢ, since each Tᵢ has a resolution by finitely generated projectives. Conversely every such column-finite array yields an ordinary extension, for example by taking vector-space splittings and finitely many nonzero cocycle blocks per column. Its two Hom tests are injectivity of the connecting maps

    ⊕ᵢ Hom(M,Tᵢ) → ⊕ⱼ Ext¹(M,Fⱼ),
    ∏ⱼ Hom(Fⱼ,N) → ∏ᵢ Ext¹(Tᵢ,N).

The finite-domain direct-sum formula follows from a finitely generated projective resolution of M. The product formula in the first argument of Ext follows by taking the direct sum of projective resolutions and exactness of vector-space products. The second operator is well defined on the full product because its outputs involve finitely many entries. In particular injectivity on each single input coordinate forces every endpoint type in the witness to have an outgoing directed edge to another type occurring there. Following edges in a finite set gives a directed cycle. In an infinite set the same procedure either repeats a vertex or produces a ray.

For a two-cycle choose an extension class outside the kernels of both maps defining its two edges. Two proper linear subspaces cannot cover a vector space over any field. Both connecting maps are then injective on their one-dimensional domains. If a shortest cycle has length greater than two, there is no two-cycle anywhere. On each chosen pair one of the two maps on Ext is identically zero. For each edge choose a class on which its designated map is nonzero, use it between the indicated single copies, and set all other entries equal to zero. Every upper copy now maps nontrivially to its own distinct lower target in the first connecting map, and every lower copy to its own distinct upper target in the second. Both maps are injective.

In an acyclic graph apply the same construction along a ray. Each column uses at most two classes. Its nonzero incoming-test contributions have distinct target coordinates, and so do the nonzero outgoing-test contributions. The latter separate arbitrary elements of the product, including those with infinite support. Thus the countable extension is a witness. This proves the graph characterization without amplifying the multiplicities or enlarging the field. For larger Hom dimensions the [subspace inequalities](2026-11-18-182300-extension-class-inequalities-and-large-summands-in-the-radical-and-socle-quotient.md) give the finite amplified criterion.

If M,N generate a bicompact pair, any ray of this kind proves failure of functorial finiteness by the [arbitrary-module test](../CLAIMS.md#27-a-torsion-pair-is-functorially-finite-iff-no-module-of-any-dimension-is-orthogonal-to-both-classes). The hypothesis on the whole finite module category is needed here. Acyclicity of the displayed graph checks just extensions of the specified endpoints.

## A restriction at the one-simple two-layer cutoff

Suppose there is no finite witness in a geometric one-simple scalar test with J²E=0 and both layers of length at least three. At the outgoing cutoff d=b−1, where b=dim JE, assume the simultaneous contraction bounds of [Claim 64](../CLAIMS.md#64-coefficient-dimension-four-gives-finite-detection-over-every-field) hold. Write A_U for a source-generated configuration with one source dimension and kernel U. The [common extension half](2026-11-18-181922-propagating-extension-orientations-between-different-cutoff-flags.md#all-extremal-extensions-at-the-two-radical-layer-cutoffs) puts every nonsplit extension of A_U by A_W in torsion-free for length U=d+1 and length W=d. In particular it has a nonzero map to the outgoing generator N. The old cogenerator, if adjoined, receives no maps from these source-generated modules. As Hom(A_U,N)=0, the map is nonzero on A_W. If Hom(A_W,N) has dimension one, its generator consequently kills every such extension class by pushout.

Thus an arbitrary two-step witness on direct sums of these extrema can use only lower types A_W with dim Hom(A_W,N)≥2. Indeed a functional supported on a single lower copy of Hom dimension one has zero connecting image at every upper copy, by the pushout calculation. At the dual cutoff d=b a witness can use only upper types A_U with dim Hom(M,A_U)≥2. These exclusions require a one-dimensional Hom only at the copy being ruled out. They apply even if all the Hom spaces at the opposite endpoints have higher dimensions.

## Canonical implications

Directed cycles characterize finite witnesses within the specified extension families, and infinite directed paths characterize the remaining arbitrary-dimensional witnesses there. At a central two-layer cutoff one-dimensional maps at the prescribed side exclude even arbitrary sums of the extremal extension types using that endpoint.
