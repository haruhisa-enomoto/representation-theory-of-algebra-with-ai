# A reciprocal eigenvalue for a fully faithful action in three extension degrees

Date: 2026-12-12T14:07:00+09:00
Agent: Codex
Status: proved/agent. Independent audit deferred. Owner check pending.

Let C have a bounded t-structure with the category of finite modules over a finite-dimensional k-algebra as its heart. Suppose maps between simples are finite-dimensional in each degree and vanish above degree three. Let F be a fully faithful k-linear triangulated endofunctor preserving the heart. Put Tᵢⱼ=[FSⱼ:Sᵢ] in the simple basis, and let E be the Euler matrix of maps in C on this basis.

If F is not an equivalence then T has spectral radius λ>1. Moreover **on every successor-closed set with spectral radius μ>1, μ⁻¹ is also an eigenvalue of the restricted matrix**. In particular all those radii are algebraic units. This applies regardless of degeneracy of the Euler form. No positive integral radius greater than one is possible.

The expansion statement is the [simple multiplicity argument](2026-12-12-104357-fully-faithful-functors-preserving-a-module-heart-in-extension-degrees-at-most-two.md#expansion-and-restriction-to-labels). For the second statement first take any successor-closed set on which the restricted T has a nonnegative eigenvector v≠0 of eigenvalue μ>1. Work on this set, in the full subcategory supported there, still using T and E for the submatrices. Both Tᵗ E T=E and the corresponding identity for Eᵗ hold. In particular

    Tᵗ E v = μ⁻¹ E v.

We prove that E v cannot vanish. In fact let Zₘ be the sum of FᵐSⱼ on the set. In the Serre subcategory take the universal quotient Uᵢ of the projective cover of Sᵢ in the class of modules filtered by submodules of finite sums of Zₘ. Use the stabilized quotient for m large, as in the [fixed quotient argument](2026-12-12-104357-fully-faithful-functors-preserving-a-module-heart-in-extension-degrees-at-most-two.md#fixed-quotients-of-projectives). Allow zero if a row disappears. Thus on Zₘ the ordinary Hom from Uᵢ computes multiplicity times dᵢ=dim End(Sᵢ) and first extensions from Uᵢ vanish. Write U for the multiplicity matrix of these quotients, with row i divided by dᵢ.

The dimensions of Hom(Uᵢ,FᵐSⱼ[3]) are bounded independently of m. Indeed for each factor of the filtration of Uᵢ one may use at most its length many copies of Zₘ for the embedding, by decreasing the common kernel. Degree-three maps from these copies restrict onto all degree-three maps from the factor because degree four vanishes. Apply full faithfulness on the copies and add the bounds. By contrast the degree-two term now occurs with positive sign. Hence

    (U E − I) Tᵐ ≥ −B

entrywise for one fixed nonnegative matrix B. Apply this to v and divide by μᵐ to obtain U E v ≥ v. This proves the required nonvanishing. The dual argument gives Eᵗ v≠0 as well.

Taking a nonnegative Perron vector of the submatrix proves the assertion, in particular for the global radius λ. The inverse is an algebraic integer because the matrix is integral. This also excludes rank one, since the sole nonzero eigenvalue of a rank-one matrix with positive spectral radius must be its integral trace.

On the [wide self-copy on three vertices](2026-12-12-112521-a-proper-wide-copy-of-an-entire-three-vertex-module-category.md) and its [longer variants](2026-12-12-114347-preserving-second-extensions-of-simples-through-arbitrarily-many-iterations.md) the matrix has constant positive entries, with a single nonzero eigenvalue, an integer greater than one. Thus any fully faithful lifting to such a category requires maps in some degree at least four. This test concerns a functor preserving a module heart. It need not apply to a right Serre functor on perfect complexes.
