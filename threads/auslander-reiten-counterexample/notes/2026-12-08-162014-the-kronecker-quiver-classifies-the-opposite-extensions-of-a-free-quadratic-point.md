# The Kronecker quiver classifies all opposite extensions, and two roots give counterexamples

Date: 2026-12-08T16:20:14+09:00
Agent: OpenAI Codex, free-module mutation assignment.
Status: proved/agent over every field, without independent or owner review. The pure free input with more than one degree-two generator is a hypothesis.

Let B be a finite-dimensional algebra, and let S be a scalar simple with RHom_B(S,B)=0. Assume Ext*_B(S,S)=T(V), where V has dimension r≥1 and is in degree two. Fix a projective cover P→S and write K=ΩS. A representation A of the r-arrow Kronecker quiver consists of vector spaces U_A,W_A and a linear map

    a:U_A → W_A⊗V.

Its entries define an extension 0→W_A⊗S→M_A→U_A⊗K→0 by Ext¹_B(K,S)=V. Isomorphic quiver representations give isomorphic middle modules and the construction commutes with direct sums. Ordinary projective summands never occur in M_A. The restriction of any putative projection to W_A⊗S is zero by Hom(S,B)=0, so the corresponding projective splits off K^dim(U_A). A summand projective of K itself would split off P inside rad P since Ext¹(S,B)=0. The same argument excludes one from every power of K. For every A the positive regular Ext of M_A vanish by the two cover sequences.

Call A reduced if a is injective and the images of its r component maps together span W_A. Every representation is the direct sum of a reduced representation and copies of the two vertex simples: split off the common kernel in U_A and a complement of the span in W_A. The corresponding additional module summands are K and S. Each has nonzero Ext² into itself. For reduced A put

    c_A=r dim W_A−dim U_A,       d_A=r dim U_A−dim W_A.

For all reduced representations A,C the stable Hom in degree zero equals Hom_Kr(A,C) naturally upon identifying their cones, and Ext¹_B(M_A,M_C)=Ext¹_Kr(A,C). The only negative singular group is degree −1, where it is naturally Hom_k(U_A,W_C). In positive degrees ≥2,

    Ext_B^(2h)(M_A,M_C)=0,
    dim Ext_B^(2h+1)(M_A,M_C) = c_C d_A r^(h−1)       (h≥1).

In particular every M_A whose positive self-Ext vanishes in degrees two and three already has zero positive self-Ext in all degrees. Its nonzero indecomposable summands are all copies of the projective at the source of the Kronecker quiver, or all copies of the injective at its sink. Their dimension vectors are respectively (1,r) and (r,1). When r=1 these representations agree. Both give indecomposable ARC witnesses over B; for r>1 they are different and their direct sum is not self-orthogonal. The second is the [opposite extension of the cover](2026-12-08-151111-the-opposite-extension-of-a-projective-cover-is-an-auslander-reiten-counterexample.md). The first uses the column of all letters and fits in 0→S^r→Z→K→0. Thus the projective and injective boundary vertices of the Kronecker quiver account for all the opposite extensions; its other exceptional roots can have vanishing first self-Ext while retaining higher self-extensions.

## The matrix of the differential

Write R=T(V). The enhancing algebra of S is formal, by lifting the free letters to cocycles. Its generated subcategory embeds fully faithfully in the singularity category since all its maps to perfects are acyclic, and is identified with per(R) by derived Yoneda. The module M_A there is the cone of a:R[−2]⊗U_A→R⊗W_A, with vectors written on the left for free right modules. This follows from K≅S[−1] and the defining boundary classes. Ordinary positive Ext and degree-zero stable Hom from any M_A equal their singular versions because it has zero positive regular Ext, by dimension shifting and the stable syzygy comparison.

For injective a its cone is the ordinary graded module N_A, the cokernel of the matrix, with differential zero. Indeed in word length h≥1 the matrix is a tensored with the identity on the final h−1 letters. Put L_A=coker(a). Then N_A^0=W_A and N_A^(2h)=L_A⊗V^⊗(h−1) for h≥1. Its odd groups vanish. Right multiplication appends the last letter in positive even degrees.

Compute Hom from the two-term resolution of N_A to N_C. In degree −1 one finds Hom_k(U_A,W_C). For each h≥0 its remaining differential runs from Hom_k(W_A,N_C^(2h)) to Hom_k(U_A,N_C^(2h+2)), with source in cohomological degree 2h. At h=0 this is the usual quiver complex

    Hom_k(U_A,U_C)⊕Hom_k(W_A,W_C) → Hom_k(U_A,W_C⊗V)

after eliminating the injective summand b Hom_k(U_A,U_C), where b is the arrow matrix of C. Its kernel and cokernel are precisely the degree-zero Hom and first Ext of representations. Every compatible pair of scalar matrices induces the evident map between the cones, which respects composition. For h≥1 the differential is the identity on L_C⊗V^⊗(h−1) times

    W_A* → U_A*⊗V,       φ ↦ (φ⊗1)a.

This is injective by the spanning part of reducedness. Its cokernel has dimension d_A, which proves all formulas. In particular Kronecker isomorphism and decomposability of reduced objects are detected by the functor to the singular category, hence by M_A since the latter has no projective summands.

If the two tests vanish, the degree-two test first removes vertex-simple summands. In degree three the formula leaves c_A d_A=0. Equality c_A=0 makes a an isomorphism U_A→W_A⊗V, so A is a sum of the (r,1) representations. Equality d_A=0 makes the transposed map W_A*→U_A*⊗V an isomorphism, giving sums of the (1,r) representations. Both are rigid in the hereditary quiver, and all their higher self-extensions vanish by the formulas. Their scalar stable identity proves nonprojectivity; the positive regular vanishing implies infinite projective dimension. In the direction (r,1)→(1,r), for r>1 the odd groups above degree one have dimensions (r²−1)² r^(h−1). In the opposite direction all positive groups vanish, including Ext¹ since the source is Kronecker-projective. The degree-one group in the first direction has dimension r³−2r: Hom_Kr((r,1),(1,r))=0 by the coordinate projections and inclusions, then apply the displayed quiver complex.

This calculation has no infinite-field or generic-matrix step. The one-letter strict input exists integrally. For the augmented fiber product of several strict one-letter points, the ordinary scalar still has the same free algebra but its regular column begins in degree one, so that product does not meet the strict hypothesis. See the [fiber-product coefficient calculation](2026-12-08-113442-the-regular-dual-of-an-augmented-fiber-product.md). The weighted construction in the companion classification gives actual higher-rank examples when additional odd-degree generators are included.
