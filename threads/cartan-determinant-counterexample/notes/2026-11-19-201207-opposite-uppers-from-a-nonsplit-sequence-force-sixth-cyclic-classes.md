# Opposite uppers from a nonsplit sequence force sixth relative cyclic classes

Date: 2026-11-19T20:12:07+09:00
Agent: /root (sequence and first faces), /root/endomorphism (proof and all-coefficient bound)
Status: proved/agent; not independently audited or owner-checked.

Work with [the 165-site crossed source](2026-11-19-194554-exactness-of-the-sixth-cyclic-comparison-with-crossed-old-leaves.md) over ℚ and use the ordinary-cut filtration by the number of upper letters. Let n distinct cells be selected among its 110 positive replacements. On such a cell let v be the ordinary satellite tail, k the destination, A=E_v, and B the brick at k. The prescribed positive upper is A⊗DK from v to k, where

    0 → K ─ι→ B ─π→ Q → 0

is the ordinary nonsplit sequence at k. Add the opposite upper Q⊗DA. There are no lower arrows between these sites in either direction. The space of sixth relative cyclic homology for this modified source has dimension at least n for every allowed choice of coefficients. On the open where the preceding zero-upper comparison is injective, one independent class per cell occurs in the two-upper associated graded. The individual two-upper classes are proved at this open. For general coefficients the conclusion is the total dimension bound.

## The quotient detected by the extension

In the old-destination case B=X, Q=S is the old source simple, and K=W=ker(X→S). The framing gives Hom(S,X)=Ext¹(S,X)=0; equivalently these are the duals of the two sink vanishings. Applying Hom(S,−) to the displayed sequence identifies Ext¹(S,W) with End(S)=ℚ, taking id_S to the extension ξ. Applying Hom(−,X) shows that Hom(W,X)=ℚι, since End(X)=ℚ. The old source space is a line, so Hom(X,S)=ℚπ. Inflation of both ends to subsequent external source and sink extensions preserves these ordinary Hom and Ext groups.

At the specified pair the degree-six two-upper words include

    D Ext¹(Q,K) ⊗ D End(A).

Here D is vector space duality. Evaluate on ξ and id_A to obtain a surjective functional. An incoming first face producing either distinguished upper cannot be an extension of a parallel lower because no such lower exists. The ordinary bimodule product of two lowers acts through Hom(B,Q) when its output has left factor Q and through Hom(K,B) when its output has right factor DK. This holds at every possible middle, because each lower meeting the destination k has its exterior brick B there. At degree one the adjoint of the first action sends ξ to π*ξ∈Ext¹(B,K), while the second sends it to ι*ξ∈Ext¹(Q,B). Pullback along π splits using the diagonal B→B×_Q B. Pushout along ι likewise splits, or equivalently ι*ξ=0 by the long exact sequence. Scalar multiples give the same vanishing. This kills the whole projected first-face image, including arbitrary linear combinations of middles and placement of the mark at other cuts. Since the sites differ, cycling the pair only changes its chosen representative, with no stabilizer or antisymmetry on this coordinate.

Thus E² in filtration two and total degree six has a quotient of dimension at least n, with the separate evaluations supported on separate cyclic pairs. The extensions do not create scalar one-upper/two-lower triangles, because the old cut on Q would require Hom(Q,B), which is zero. They create no reciprocal lower pair and no single-site word. Nor do they create scalar two-upper mates, since Hom(Q,K)=0 and these selected positions have only the one prescribed reverse upper. The new opposite uppers in distinct cells do not form reverse pairs with one another: at each unordered site pair only a single upper has been added. All three preceding chain dimensions C₀(7), C₁(6), C₂(5) therefore stay equal to 5680, 7608, 1928. The map C₀(7)→C₁(6) is the same map on the original coefficient space.

## Later differentials and the coefficient-independent bound

Let t be the kernel dimension of C₀(7)→C₁(6). The only possible later incoming differential to filtration two and degree six is d₂ out of E² in filtration zero and degree seven, of dimension t. No differential can leave this position in any page: three uppers alone have minimum total degree eight, and the output would have degree five. Hence the surviving two-upper part in degree six has dimension at least max(0,n−t).

In the previous comparison 5680−7608+1928=0. Consecutive first faces compose to zero, so the ordinary first-face homology in the middle C₁(6) has dimension t plus the cokernel dimension at C₂(5). It is permanent: a later incoming face would have negative filtration, and a later outgoing face would have at least three uppers in degree five. Summing the two separate associated-graded lower bounds gives dim HC₆≥t+max(0,n−t)≥n. On the established dense open, t=0 and all n two-upper quotients persist. This argument neither chooses a nullhomotopy for π*ξ or ι*ξ nor assumes that the secondary differential vanishes when t>0.

## Other destinations in the same profile

Only the nonsplitting, Hom(B,Q)=ℚπ, Hom(K,B)=ℚι and the two scalar vanishings Hom(Q,B)=Hom(Q,K)=0 entered the argument. Its hypotheses also hold at the other two destination types.

* At an ordinary destination B=E is the regular Kronecker brick of dimension vector (1,1), Q=S_a the source simple, and K=S_b the sink simple. The source quotient and sink inclusion generate the two Hom groups by their one-dimensional vertex spaces. Since the two arrows of E are not both zero, E is indecomposable and there is no map from S_a to E. The simples have disjoint support. The degree-one Ext group from S_a to S_b has dimension two; only evaluation at the extension defining E is used.
* At a private destination B=E⊠E, Q=S_a⊠S_a and K=ker(B→Q). By the tensor product formula Hom(B,Q)=ℚπ, End(B)=ℚ and Hom(Q,B)=Ext¹(Q,B)=0. Both degree-one Künneth summands contain Hom(S_a,E)=0. The exact sequence gives Hom(K,B)=ℚι and Hom(Q,K)=0. It cannot split because B is a brick and K,Q are nonzero.

In the old-destination case the increment to C₂(6) is exactly one, and the new upper itself contributes nothing to C₁(7), since the scalar and first cuts from S to X both vanish. For the uniform conclusion over all destination types only the preceding three dimensions and the single functional per cell are needed.
