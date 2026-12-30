# Shortening extension presentations with small Hom spaces

Date: 2026-11-18T18:32:02+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent audit and owner check are pending.

Let A be a finite-dimensional algebra over a field k and let M,N be finite modules. Write a,m,n for their respective dimensions. A witness is a nonzero finite module W with Hom(M,W)=Hom(W,N)=0. For any nonzero finite module W put

    δ(W) = dim Hom(M,W) + dim Hom(W,N).

Consider a presentation of W by a short exact sequence whose lower endpoint is ⊕ⱼ Fⱼ^{vⱼ} and whose upper endpoint is ⊕ᵢ Tᵢ^{uᵢ}. Grouping the summands into vertices is part of the presentation. At each pair j,i let Lⱼᵢ be the k-span in Ext¹(Tᵢ,Fⱼ) of the entries of the extension block. Join the two vertices if this space is nonzero.

**Theorem.** Suppose all the listed endpoint modules have dimension at most b. Suppose the vertices lie in a rooted forest of height at most h, with the two ends of each edge comparable by ancestry. There are explicit constants K and H depending only on a,m,n,b,h such that

    δ(W) < dim W / K

gives a witness over k. It uses a subset of the original endpoint modules, with new multiplicities, and only extension entries from the original spaces Lⱼᵢ. Its dimension is at most H over an infinite field. Over a finite field its dimension is at most ℓH, where one may take ℓ=1+⌈log₂(1+(m+n)H)⌉. The forest hypothesis holds whenever no simple path of extension blocks has more than h vertices, by depth-first search.

In a failing arithmetic family, fix b,h. On a dense open of geometric closed fibres, any deletion of endpoint vertices from any witness presentation which leaves only modules of dimension at most b and a forest as above costs at least

    dim W / (1 + a max(m,n) K)

in total endpoint dimension, counted with multiplicities. The deleted modules can have arbitrary dimensions. In particular every set meeting all the simple paths on more than h vertices in a presentation by bounded-size modules has this minimum cost.

## Two inequalities with room for nonzero Hom

Work geometrically for the linear-algebra argument. Put Xᵢ=Hom(M,Tᵢ), Cⱼ=Ext¹(M,Fⱼ), Dⱼ=Hom(Fⱼ,N), Yᵢ=Ext¹(Tᵢ,N). An incoming tuple consists of Iᵢ⊆Xᵢ, Jⱼ⊆Cⱼ such that pullback of every e∈Lⱼᵢ by every x∈Iᵢ belongs to Jⱼ. An outgoing tuple consists of Pⱼ⊆Dⱼ, Hᵢ⊆Yᵢ such that pushout of every such e by every p∈Pⱼ belongs to Hᵢ. Each collection of tuples is closed under vertexwise sum and intersection. On them take the respective costs

    Σᵢ uᵢ dim Iᵢ + Σⱼ vⱼ (dim Hom(M,Fⱼ) − dim Jⱼ),
    Σⱼ vⱼ dim Pⱼ + Σᵢ uᵢ (dim Hom(Tᵢ,N) − dim Hᵢ).             (1)

They are bounded above by δ₁=dim Hom(M,W) and δ₂=dim Hom(W,N), respectively. In the long exact sequences the Hom dimension is the sum of the fixed endpoint Hom dimensions and the nullity of the corresponding connecting map. On the indicated input subspaces its output lies in the chosen output subspaces. This gives (1) even when the fixed endpoint Hom spaces are nonzero.

For rational nonnegative weights with positive total mass, upper bounds zero in both inequalities are sufficient. The zero tuples force the fixed endpoint Hom contributions to vanish on positive weights. The remaining inequalities say precisely that neither of the two spaces of connecting maps shrinks a subspace. Entries between any two individual copies can be chosen independently in Lⱼᵢ. Taking spans of the projections of an input subspace onto every copy gives the tuple inequalities, as in the [proof for full extension spaces](2026-11-18-182300-extension-class-inequalities-and-large-summands-in-the-radical-and-socle-quotient.md#pullback-pushout-and-the-two-inequalities). That proof works for any specified linear spaces Lⱼᵢ. Clear denominators and apply the two matrix blow-ups in the same affine space of extension entries. Both full-column-rank opens are nonempty there after common amplification. Their intersection gives the witness.

## Keeping only finitely many components at a separator

Let S be a set of boundary vertices. Let B₁,…,Bᵣ be disjoint parts of the graph meeting the rest only by edges to S, with no edges between the parts. Fix all weights outside these parts, including the boundary. Multiply the weights throughout each Bⱼ by a common variable λⱼ≥0 for that part. We will preserve their combined mass, meaning the sum of the endpoint dimensions times their weights, and preserve the upper bounds δ₁,δ₂ in (1).

For either inequality take a tuple z of subspaces on S satisfying its internal edge constraints. Let fⱼ(z) be the maximum cost in Bⱼ among its tuples compatible with z. Compute costs with the weights before scaling, including the fixed endpoint Hom contributions. Define f₀(z) by maximizing over the exterior, including the cost of S. All maxima exist since the individual dimensions are bounded integers. Every z extends on either part by taking interior inputs zero and interior outputs full. Choices in distinct parts and the exterior are independent once z is fixed. Thus the inequality with the original upper bound has exactly the rows

    f₀(z) + Σⱼ λⱼ fⱼ(z) ≤ δᵢ.                                       (2)

The functions fⱼ, including f₀, are supermodular on the lattice of boundary tuples. Take maximizing tuples above z,z′. Their sum and intersection are compatible with the boundary sum and intersection, and the two original costs add to the sum of the costs of these new tuples by the dimension formula. Maximizing the new costs proves the supermodular inequality.

At the original weights λⱼ=1 these constraints and the prescribed mass are feasible. There are finitely many distinct numerical rows even over an infinite field. The mass equality and nonnegativity make the feasible polytope compact since the parts are nonempty and have positive mass. Take a vertex and restrict to its positive coordinates. For each of the two inequalities the tight boundary tuples are closed under sum and intersection by (2) and supermodularity. Each fⱼ on the positive support is modular on this tight lattice, because equality for the positive weighted sum forces equality in every component.

If the tight lattice is nonempty, it has smallest and largest members, by sum, intersection and finite height. On a maximal chain from the smallest to the largest, the initial row and the successive row differences span all tight rows on the positive support. For consecutive chain members z₀<z₁ and any tight w, the tuple z₀+(w∩z₁) is either z₀ or z₁. Modularity makes the difference of the rows at w∩z₁ and w∩z₀ either zero or the full chain difference. Summing gives the assertion. The number of strict chain steps is at most the sum of the dimensions of the relevant spaces on S, since a strict inclusion increases their total subspace dimension. An empty tight lattice contributes zero rows.

At a vertex the tight rows of both systems and the single mass row must span the positive coordinate space. A direction orthogonal to all these rows would otherwise permit perturbation in both signs. Hence the number of retained parts is at most three plus the sum, over S, of the space dimensions in the two systems. For an upper vertex these dimensions sum to dim Xᵢ+dim Yᵢ, and for a lower one to dim Cⱼ+dim Dⱼ. Removing the zero-weight parts preserves the remaining inequalities. Any tuple on the surviving vertices extends across the removed parts by zero inputs and full outputs. The vertex is rational whenever the starting weights and bounds are rational.

## A bounded list from the initial presentation

First apply the separator calculation with S empty and the parts equal to the forest trees. At each retained vertex apply it to the subtrees at its children, taking that vertex and all its ancestors as S. Edges out of a child subtree must end in S by comparability. Process the finitely many levels in order. Each calculation scales whole parts, preserves total mass and both bounds, and leaves the weights outside them fixed. Ext¹(U,V) has dimension at most a dim U dim V, since vector-space-split extension cocycles are specified by maps U→V for the a algebra basis elements. Thus each application retains at most

    D = 3 + h b (a+1)(m+n)

parts. At the end at most s=Σᵣ₌₁ʰ Dʳ vertices remain. They come from the original presentation, and the allowed class spaces on them are unchanged. This argument controls the number of types and the two Hom bounds without changing the field of definition of a vertex.

Normalize the surviving weights to total mass one. Take variables for these weights and two nonnegative upper bounds in (1). Impose the mass equality, all tuple rows and the additional inequality that the two upper bounds sum to at most m+n. The compressed point with bounds δ₁/dim W and δ₂/dim W satisfies this last inequality. This nonempty polytope is compact. Its rows have integer coefficients of absolute value at most C=1+b(a+1)(m+n+1), including the mass row. A vertex minimizing the sum of the two bounds has a common denominator at most

    K = (C(s+2))^(s+2)

by Cramer's rule and the determinant bound. If the original ratio δ(W)/dim W is below 1/K, the minimum is zero. Clearing the common denominator produces integer multiplicities of positive total mass at most K. Any zero weights left at this step can again be discarded using zero inputs and full outputs in each inequality.

For these multiplicities, each connecting map with nonempty domain can be made injective geometrically after a blow-up of size at most 1+a max(m,n)K. Its codomain dimension is bounded by a max(m,n)K. Pad by unrestricted columns up to a square matrix space of the codomain size. A subspace projecting nontrivially to the added columns has full image span. All other subspaces satisfy the no-shrinking inequalities. The square bound then gives the stated blow-up. The positive product of the two sizes works for both tests by direct sums, with size one for an empty domain. Thus one may take

    H = K (1+a max(m,n)K)².

The matrix rank result used here is Ivanyos, Qiao and Subrahmanyam, version 6, source witness_accepted.tex lines 147–161 and 528–540. [Noncommutative rank and finite blow-ups](https://arxiv.org/abs/1512.03531v6)

On the joint affine space of extension classes in native bases choose one nonzero full-column minor from each test, with the empty minor equal to one. Their product is a nonzero polynomial over k of degree at most (m+n)H, since the two connecting-domain dimensions are bounded by mH and nH. Density gives a native point for infinite k. For finite k the product has a nonzero value over an extension of degree ℓ as in the theorem, by the polynomial degree bound. Restriction of scalars multiplies the endpoint multiplicities by ℓ. In a native field basis the restricted classes use k-linear combinations of the original class vectors, so all entries are still in their Lⱼᵢ. Hom from M and Hom to N remain zero under restriction, using the dual of the finite scalar field as a free rank-one module over it for the outgoing adjunction.

## Deleting vertices from an actual witness

Delete upper and lower vertices of total masses Lₜ and L𝒻, putting L=Lₜ+L𝒻. In an actual witness take the inverse image W₁ of the retained upper endpoint, then quotient it by the deleted lower endpoint to obtain W′. Its extension matrix consists of the retained blocks and dim W′=dim W−L. From Hom(M,W₁)=0 and Hom(W,N)=0 the two ordinary exact sequences give

    dim Hom(M,W′) ≤ a m L𝒻,        dim Hom(W′,N) ≤ a n Lₜ.

In a failing arithmetic model exclude all geometric witnesses of dimension at most H on one open by [bounded constructibility](2026-11-18-113505-faithful-bricks-in-the-finite-field-test-for-asai.md#every-finite-witness-has-a-degree-two-obstruction). If W′≠0 and its endpoints and forest satisfy b,h, the theorem forces δ(W′)≥dim W′/K. The two inequalities now give L≥dim W/(1+a max(m,n)K). For W′=0 the same bound holds directly. This argument is simultaneous in all witness dimensions, presentations and deletions on that open.

## Canonical implications

The short-path bound now holds over the starting field using the actual endpoint modules and extension-class spans. At fixed endpoint size and forest height, a uniformly small positive normalized Hom dimension already gives an exact witness. In an arithmetic failure, deleting a vanishing fraction of endpoint dimension cannot reduce the remaining extension graph to bounded height on bounded-size modules. The universal witness bound still requires information on presentations of unrestricted size and height.
