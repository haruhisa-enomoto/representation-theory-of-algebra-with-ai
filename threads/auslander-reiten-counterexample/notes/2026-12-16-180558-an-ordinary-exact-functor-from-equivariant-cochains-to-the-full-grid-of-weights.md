# An ordinary exact functor from equivariant cochains to the full grid of weights

Date: 2026-12-16T18:05:58+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

Given a simplicial complex K on [d] with ∅∈K, let

    P=k[v₁,…,v_d],      |vᵢ|=2,         k[K]=P/(v_I : I∉K),

where v_I denotes the squarefree product. Use all labels α∈ℕᵈ, and write S=S(α,β) for the set of their differing coordinates. Let

    R_K=k[K]⊗Λ(u₁,…,u_d)/(vᵢ², vᵢ uᵢ),     |uᵢ|=1,      duᵢ=vᵢ.

Exterior generators have square zero in every characteristic. The following arrow of dg categories, with composition given by multiplication, is induced on a collection of marks by **one exact functor between ordinary module categories**.

    α→β       v_S k[K]   →   v_S R_K ,               f ↦ f.               (1)

Both algebras are finite free over ℤ, and so is each individual representation. The result holds after arbitrary base change. It includes the dg arrow up to quasi-equivalence. Thus all weights and all products in the [relative cochain model of the comparison](2026-12-16-095021-relative-cochains-on-a-moment-angle-space-compute-the-multiweight-category.md) occur simultaneously, with the equivariant arrow. The previous [finite-label realization](2026-12-16-160332-equivariant-cochains-of-the-entire-weight-grid-as-ordinary-extensions.md) used separate ordinary models for the two ends.

One may require the marks at both ends to have infinite grade over fields, by tensoring both categories and the functor with the same [scalar infinite-grade exceptional point](2026-12-12-101932-two-polynomial-extension-rings-give-a-type-ii-witness-over-every-field.md). The target here gives a realization of the **map category** of the moment-angle marks. We do not identify its ambient ordinary algebra with the original diagram of gates.

## 1. Construction on faces

Take the [square of one-coordinate functors](2026-12-16-180422-the-period-of-a-two-cycle-pulls-back-to-one-triangle-of-a-disk.md) with tags supplied by [the infinite semibrick](2026-12-16-175644-an-infinite-self-orthogonal-semibrick-over-every-field-from-the-integral-comparison.md). On each of the two rows form the ordinary diagram algebra on faces of K. At face σ use the tensor of the d active or inactive algebras, active exactly on σ. In a descending inclusion σ⊃τ use restriction ρ from active to inactive in the deleted coordinates. A module has a value X_σ on each face and compatible arrows

    ρ X_σ → X_τ.

This is an ordinary algebra, with diagonal the face blocks and a block for each strict inclusion representing the indicated restriction, as in [the finite-label diagram](2026-12-16-160332-equivariant-cochains-of-the-entire-weight-grid-as-ordinary-extensions.md#3-the-face-diagram). These restrictions are corner restrictions. Multiplication uses the compositions of the corners. All terms are finite free over ℤ.

Use the external tensor product of the chosen marks at each face and identities on all transitions. This gives the required mark at α. The vertical functors on all faces commute strictly with these restrictions, so they act on such diagrams by applying them to entries and structure maps. This is the required functor. It is exact and sends the top mark at every label to the bottom mark with that label.

## 2. Derived maps as a diagram

For either row, the mapping category on the indicated marks is computed by the chain cochains of the diagram of facewise map categories, with restriction from larger to smaller faces, composing by cutting face chains. Here are verification details including compatibility with the vertical functor.

Use normalized bars over vertices. A full corner inclusion identifies each vertex and arrow at a smaller face with one in any larger face. At such a vertex there is a distinguished restriction arrow between its two occurrences, commuting with lifted arrows. Its action is the identity on these marks. Choose vertex splittings including the idempotent b of the tags.

A cochain on the ordinary diagram algebra gives a chain cochain as follows. For a strict chain of r face changes and a string of s internal arrows at its last face, sum its evaluations over the signed shuffles of the r distinguished restriction arrows with those s internal arrows, lifting each internal arrow to the current face. Use the total tensor sign. This commutes with the cochain differential. An adjacent pair of unlike kinds cancels with the opposite shuffle since their two compositions agree. Like kinds give the bar differential and the chain differential, including restriction for the last face. The initial and final actions agree since the distinguished arrows on the marks are identities. Cutting a shuffle into two segments is the same as cutting both strings and shuffling each pair of pieces, with the tensor interchange sign. Thus the comparison preserves composition.

To see it is a quasi-isomorphism filter by number of face changes. At a fixed strict chain the ordinary source cochains have blocks of internal bar letters between consecutive changes and at both ends. In the resolution these are the successive bars computing derived tensor of the initial module with each of the restriction bimodules, followed by the terminal bar for maps to the last module. Each change bimodule is a column on the retained vertices, projective on the input side, and the result of each tensor is just the next restricted module. Augment the bars **before** the last face successively to these tensor products. This is a quasi-isomorphism on resolution complexes at the last face, whose last bar makes them bounded above projective. It has the shuffle just described as a right inverse: after the augmentations only the term with all the changes first survives, and those entries give precisely the original last-face string. Here the right inverse is on the associated graded, before applying Hom. This proves the claim since the filtration is finite. The argument also works over ℤ and after base change, using free vertex values. Finally the vertical functor is by vertex sums and matrices, taking the distinguished arrows to sums of distinguished arrows and respecting the lifts to larger faces. Thus the shuffle comparison commutes with vertical restriction.

At each face the same shuffle comparison of bars in the d independent coordinates gives the tensor of individual mapping categories. This uses only internal letters now, and is the usual projective comparison lifting the identity for a tensor of resolutions. It respects composition by the same cut calculation. Every fixed degree has only finitely many length decompositions. These comparisons commute with projections to the tags and with matrix substitutions in each coordinate. We have obtained the required diagram of cochain models for the whole arrow.

## 3. Taking the limit

Replace the individual squares by [their simultaneous models](2026-12-16-180422-the-period-of-a-two-cycle-pulls-back-to-one-triangle-of-a-disk.md#3-the-full-diagram-with-composition). This remains a quasi-isomorphism through the zigzags on tensoring and taking chain cochains, by the split comparisons of the cited proof and the finite face filtration. In the upper diagram a monomial is available exactly on faces containing its support, provided that support contains S. On the lower diagram use monomials v_I u_J with I,J disjoint. They are available exactly on faces containing I, provided S⊂I, allowing equality. The faces carrying each such monomial have a least one, so constant compatible families on them compute the chain cochains. More explicitly the last face of a contributing descending chain must carry the monomial, hence the whole chain does. Appending the least face contracts the positive chain degrees. On the lower row use the bounded filtration by internal degree for this calculation. Taking the strictly compatible families respects multiplication and the downward map. They give exactly (1).

Finally (1) is the natural arrow to the derived fibre over v=0. The Koszul model of that fibre has maps v_S k[K]⊗Λ(u₁,…,u_d) with duᵢ=vᵢ. Passing to R_K kills just multidegrees with a repeated index. In any such multidegree choose a repeated coordinate and toggle one v against u with the exterior sign. The support and divisibility tests are unchanged since a v remains in that coordinate. This contracts each deleted multidegree. The product and the incoming map are preserved. Thus the square of four small functors realizes the passage to the fibre simultaneously for the entire category. In particular the infinite grid recovers the polynomial action by taking homotopy invariants of the contractions on this Koszul model as in [the equivariant comparison](2026-12-16-160332-equivariant-cochains-of-the-entire-weight-grid-as-ordinary-extensions.md#1-taking-the-fibre-and-recovering-the-category).
