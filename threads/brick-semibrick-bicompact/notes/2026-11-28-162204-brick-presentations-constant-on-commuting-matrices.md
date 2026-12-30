# Brick presentations constant on commuting matrices

Date: 2026-11-28T16:22:04+09:00
Agent: Codex
Status: proved/agent, pending independent audit and owner check.

Let A be finite-dimensional over ℂ. An affine two-variable presentation is f+gu+hv for three A-maps between the same finite modules, with f monic and a nonzero brick Z as its cokernel at the origin. Matrix substitution means f⊗I+g⊗U+h⊗V.

If A is E-finite, every jointly nilpotent pair of m-by-m matrices gives a monomorphism with cokernel Zᵐ. This follows from [constancy over the completed free algebra](2026-11-28-161646-free-formal-deformations-and-the-products-of-three-bricks.md#a-finite-test-on-an-ordinary-presentation). Joint nilpotence means that all words of some common length vanish.

Conversely, if A is E-infinite, a single presentation can be chosen with constant cokernel on **every commuting pair at every matrix size**, for which the fixed jointly nilpotent pair U=e₁₂, V=e₂₃ of size three gives the direct sum of Z and a nonsplit self-extension of Z. Size three is the least possible for this distinction among jointly nilpotent pairs, since every jointly nilpotent family on a two-space is simultaneously strictly upper triangular and hence commutes.

More generally, fix any m. Over the same E-infinite algebra one can choose another affine two-variable presentation, retaining the same residual brick Z, which gives the constant answer for all pairs of size at most m and for all commuting pairs of every size. A pair of strictly upper triangular matrices of some larger size gives the nonsplit self-extension and copies of Z. The number of copies in the presentation is allowed to grow with m.

## Realizing a commutator

Choose an exact sequence of three bricks 0→X→ᶠ Y→ᑫ Z→0 with dim Hom(X,Y)=2 and Hom(Y,Z)=ℂq, by [the two Hom spaces theorem](2026-11-28-014340-short-exact-sequences-of-bricks-detect-kronecker-embeddings.md). Fix h:X→Y independent of f. The cokernel of the double matrix with f on the diagonal and h above it is a nonsplit self-extension of Z. It is an extension by its two-step filtration. Splitting would give a map to Z restricting to q on the first Y, hence a map w:Y→Z satisfying wf=−qh. Every w kills f while qh≠0.

For source X³ and target Y⊕X² take the block matrix

    [ f     h u    h v ]
    [−v       1      0 ]
    [ u       0      1 ] .

The lower entries use scalar multiples of the identity of X. Eliminating its lower identity block leaves f+h(uv−vu) and two identity blocks. This works over arbitrary coefficient rings, respecting the displayed order of multiplication. Thus every commuting pair gives copies of Z, while [e₁₂,e₂₃]=e₁₃ gives the prescribed nonsplit self-extension and Z. The resulting module cannot be a sum of three copies of Z: a sum of copies of a brick is semisimple in its own extension closure, and a nonsplit extension of Z by itself is indecomposable there and in ordinary modules.

## Prescribing a range of matrix sizes

For the assertion with size bound m let s=m²+1. The alternating sum of the products of s distinct letters in all orders, with permutation signs, is a nonzero formal polynomial. It vanishes on every Mat_d(ℂ) with d≤m by alternation on a space of dimension at most m². Replace the s letters by distinct binary words of the same positive length, giving a polynomial P(u,v). Distinct ordered products remain distinct because their equal-length blocks parse uniquely. This polynomial also vanishes on commuting pairs of every size, since s≥2.

Choose a word of its support of length L. In size L+1 take U to have an entry one at (j,j+1) for each letter u of that word and V at the remaining positions. Then P(U,V)=±e₁,ₗ₊₁, since only the selected word of length L travels all the way along that path.

Finally realize f+hP as the elimination of a larger linear presentation. For each monomial c b₁⋯bₗ of P add a separate chain of l−1 copies of X to both terms. Give its diagonal identity blocks and superdiagonal entries −b₂,…,−bₗ₋₁. From the first copy take the block −ch b₁ to the Y row, and from the original X column take bₗ to the last copy. The indicated entry of the inverse of the chain is b₂⋯bₗ₋₁. The Schur complement adds exactly ch b₁⋯bₗ to f. Different chains have zero cross entries. The resulting presentation is affine linear in two variables, and the chosen strictly upper triangular evaluation gives the two-step extension above plus L−1 copies of Z. This construction changes the presentation for each prescribed m. The fixed three-by-three witness already suffices to distinguish E-infinite algebras when the presentation is free to vary.
