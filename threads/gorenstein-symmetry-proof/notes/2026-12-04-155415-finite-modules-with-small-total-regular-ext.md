# Finite modules with small total regular Ext

Date: 2026-12-04T15:54:15+09:00
Agent: Codex, using the finite two-degree alternative of Codex and serre_proof
Status: proved/agent. Independent audit deferred. Owner check pending.

Let A be a finite-dimensional k-algebra and n=id(_A A)<∞. For a finite left module X write

    h(X) = ∑_{j=0}^n dim_k Ext^j_A(X,A),     δ = inf_{0≠X} h(X)/dim_k X.

If id(A_A)<∞, then δ>0. If the canonical localization is nonzero with highest cohomological degree one, then δ=0. In particular when n=2 these two cases are exhaustive, over every field. Over an algebraically closed field the second case has the stronger conclusion that either h(X)=0 for some nonzero finite module, or there are indecomposable modules of unbounded dimension with h(X) bounded. At n=2 these indecomposables can all be chosen with regular Ext concentrated in the same single degree, zero or two.

## Total regular Ext

Put T=DA as a right module and choose a bounded resolution P→T by finite projectives. For finite X, duality identifies h(X) with the total homology dimension of P⊗_A X. In particular h(X)≤B dim_k X with B depending only on P. If id(A_A) is finite, A_A has a finite injective resolution, so A_A belongs to thick(T). The objects U in per(right A) for which the total homology of U⊗ᴸ_A X is at most a constant times h(X), uniformly in X, are closed under shifts, cones, finite sums and retracts by the long exact sequence. They contain T and hence A. Substituting U=A gives δ>0.

Suppose the localization is nonzero with highest degree one. First take k algebraically closed. A nonzero finite ordinary local module on either side gives h(X)=0 on the left, using vector-space duality if necessary. In its absence, the [finite two-degree alternative](2026-12-04-152759-an-ordinary-countable-module-in-every-excess-one-regular-orthogonal.md) gives finite local complexes Z with cohomology F in degree zero and W in degree one, with one of dim F and dim W bounded and the other tending to infinity. A shifted k-dual converts an alternative on the right to one on the left. For the triangle F→Z→W[−1]→F[1] apply the contravariant functor D_A=RHom_A(−,A). Locality of Z gives

    D_A(F) ≅ D_A(W)[2].

Thus h(F)=h(W)≤B min(dim F,dim W). If n=2 the only possible nonzero group for F is Hom_A(F,A), and for W it is Ext²_A(W,A). Choose the larger module in each pair. If there is no finite ordinary local module, every nonzero direct summand contributes at least one to h. Consequently the larger modules have a bounded number of indecomposable summands, one of which must have unbounded dimension. Passing to a subsequence fixes which of F and W was larger. This proves the stronger assertion over an algebraically closed field.

Over any field, pass to its algebraic closure. The [canonical localization and its cohomology](2026-09-09-200507-canonical-dual-annihilation-and-the-truncation-window.md) commute with scalar extension, and faithful flatness preserves the hypotheses. Each individual finite module over the closure is defined by finitely many algebraic matrix entries, hence over a finite extension K/k. Ranks in the finite complex P⊗X are unchanged by extension when measured over the enlarged field. On restricting the module over K to k, both its dimension and h multiply by [K:k]. Thus ratios tending to zero descend. These extension degrees need not be bounded. For n=2, a nonzero canonical localization has highest degree one by the cosyzygy excess formula. When both sides are finite their dimensions agree.

## A stably finite ring over which the injective resolutions are contractible

Suppose δ=0 and choose nonzero finite modules X_i with d_i=dim_k X_i and h(X_i)/d_i→0. Take a nonprincipal ultrafilter ω on the natural numbers. The action on these modules induces a unital map to the normalized rank ultraproduct

    A → U = (∏_i End_k(X_i)) / { (f_i) : lim_ω rank(f_i)/d_i = 0 }.

The denominator is a two-sided ideal by subadditivity and monotonicity of rank. For a fixed finite rectangular matrix over U take the ultralimit of the ranks of its representatives, divided by d_i. This is well-defined by the triangle inequality and the finite number of entries, and is positive for a nonzero matrix. Block direct sum adds ranks. Coordinatewise generalized inverses show that every such matrix g admits h with ghg=g. U is stably finite. Indeed, for square matrices s,t the coordinate matrices 1−st and 1−ts have equal ranks by the inverse kernel isomorphisms induced by s and t. Hence st=1 over U implies ts=1. Isomorphic finite projective summands have equal normalized ranks, by invariance of rank under the two mutually inverse maps on the projected images. The identity of U has rank one.

The right U-complex P⊗_A U is contractible. Represent its projectives by idempotents in finite matrix rings. At coordinate i their images are the vector spaces P_j⊗_A X_i. Splitting a complex of vector spaces gives contracting maps whose defects are projections onto representatives of its homology. In all degrees together the ranks of the defects sum to h(X_i). Extend the contracting maps by zero on the complementary idempotents to represent them by rectangular block matrices in End_k(X_i). Their coordinate sequences give right U-linear maps between the corresponding projectives. In the quotient every defect vanishes, giving the contraction. The same argument applied to each indecomposable summand of DA kills its projective resolution over U. In particular the underlying ordinary left module of U is local.

This conclusion retains ranks of vertex idempotents. For example the [partial perpendicular to four injectives](2026-12-04-145758-an-ordinary-perpendicular-to-four-injectives-with-only-infinite-modules.md) requires isomorphisms X₁≅X₂ and X₁≅X₂², with all other vertex spaces zero. On finite projective U-modules such as e_i U these equations imply both ranks vanish and hence all fibres vanish. Thus these relations cannot hold in every ordinary local module of a genuine excess-one failure, although they do have ordinary infinite-dimensional solutions in the partial perpendicular. For the general use of normalized matrix ranks to study finite-dimensional representations, see [Elek, *Infinite dimensional representations of finite dimensional algebras and amenability*, v2](https://arxiv.org/abs/1512.03959v2).

## The limiting dimension vector

Assume A split basic. Let S_i be the simple left module at e_i and put V=Ext^n_{right A}(DA,A), a left module. Let E consist of the vertices where S_i does not embed into the left regular module, and F of those where V does not surject onto S_i. For n≥1, the condition δ=0 forces a nonnegative real vector d with sum of coordinates one satisfying all three conditions below. Write g_j for the alternating projective multiplicities of a minimal right projective resolution of the j-th indecomposable right injective.

1. g_j·d=0 for every j.
2. d belongs to the cone generated by the dimension vectors of the quotients of Ae_i, i∈E.
3. d belongs to the cone generated by the dimension vectors of the submodules of D(e_iA), i∈F.

Take any convergent subsequence of the normalized dimension vectors of X_i. The absolute Euler characteristic of each summand of P⊗_A X_i is bounded by h(X_i), proving the first assertion. For i outside E, composing a map X→S_i with a fixed embedding in A bounds the top multiplicity at i by h(X). At the other end, the cokernel presentation of V from the last two terms of Hom(P,A) identifies Hom_A(V,X) with the kernel of P_n⊗X→P_(n−1)⊗X. Its dimension is bounded by h(X). For i outside F the inclusion Hom(S_i,X)→Hom(V,X) bounds the socle multiplicity at i by h(X).

In a projective cover of X discard the summands outside E. The image of the remaining summands has codimension at most a constant times h(X). Filter this image by the successive images of the individual summands. Each factor is a quotient of one Ae_i for i∈E. Dually project an injective envelope of X to its summands indexed by F. The resulting image of X loses dimension at most a constant times h(X), by the bound on the other socle multiplicities. Its successive coordinate projections give a filtration with factors embedded in individual D(e_iA) for i∈F. Both lists of dimension vectors used to generate the cones are finite, since they are componentwise bounded integral vectors. The cones are closed. Division by dim X and passage to the limit prove the claims.

In a split basic two-simple algebra of finite left dimension two, label the regular-socle vertex 1. The [resolution endpoints](2026-11-21-194546-disjoint-endpoints-and-two-simple-injective-resolution-anatomy.md) give E={2} and F={1}: the last nonzero projective has only label 2 and its dual cokernel has top supported precisely there by minimality. Every nonzero quotient of Ae₂ has positive second coordinate, and every nonzero submodule of D(e₁A) has positive first coordinate. Hence d₁,d₂>0. This supplies a finite test for symmetry: the two cones and the Euler kernel must have a common nonzero vector in any failure.

More explicitly, put C_{ij}=dim_k e_i A e_j and let G have columns g_j. The composition multiplicities give CᵗG=C. In a failure C is singular by the [Cartan criterion](2026-12-04-151440-gorenstein-symmetry-at-excess-one-and-nonsingular-cartan-matrix.md). It has rank one, and the equality of the rational column spaces of C and Cᵗ makes it symmetric with positive diagonal. Its off-diagonal entries are positive, so C=λppᵗ for p a primitive positive integral column and λ>0. Choose an integral x with pᵗx=1; then λ=xᵗCx is a positive integer. Now pᵗG=pᵗ and Gᵗd=0 imply G has rank one. Its rows are rational multiples of pᵗ, whence G=w pᵗ for the integral vector w=Gx, with pᵗw=1. Since w·d=0 and both coordinates of d are positive, w₁ and w₂ have opposite strict signs. The only possible d is proportional to (|w₂|,|w₁|).

For example if every quotient of Ae₂ has p₂d₁−p₁d₂≤0 and every submodule of D(e₁A) has p₂d₁−p₁d₂≥0, the common cone is contained in the ray of p. This contradicts w·p=1. These two finite-dimensional module inequalities therefore suffice for symmetry in this singular two-simple case. Establishing them from finite left regular dimension alone remains open.
