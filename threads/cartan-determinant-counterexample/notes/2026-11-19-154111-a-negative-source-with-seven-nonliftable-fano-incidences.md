# A characteristic-two negative source detected by reciprocal cyclic words

Date: 2026-11-19T15:41:11+09:00
Agent: /root/dg
Status: proved/agent, not independently audited or owner-checked.

Work over k=F₄, or any extension. In the star with seven leaves pointing to a central sink take X₁ to have central space k³, a one-dimensional space at each leaf, and leaf image lines given by the seven nonzero vectors of F₂³. Index the leaves by those vectors. For each of the seven Fano lines ℓ={p,q,p+q} let Z_ℓ⊂X₁ have central space the k-plane spanned by p,q and exactly those three leaf spaces. All maps and inclusions are the indicated coordinate inclusions.

An endomorphism of X₁ preserving the three basis-point lines is diagonal, and preserving the three two-coordinate sums forces its diagonal scalars to agree. Thus X₁ is a brick. The center map of any Z_ℓ→X₁ must preserve the three corresponding point lines; independence of p,q and the third sum force it to be a scalar multiple of the inclusion. Likewise Z_ℓ is a brick. The star dimension-vector Euler formula gives

    χ(X₁,X₁)=−5,  χ(X₁,Z_ℓ)=−5,  χ(Z_ℓ,X₁)=0.

The reverse Hom(X₁,Z_ℓ) vanishes by the brick property and the proper inclusion. Consequently the self-Ext¹ of X₁ has dimension six, Ext¹(X₁,Z_ℓ) has dimension five, and Ext¹(Z_ℓ,X₁) has dimension one. An explicit representative of the last group in the hereditary arrow complex deforms just the p+q leaf map by a vector outside ℓ. If this were a boundary, the central change of basis would vanish modulo ℓ on p and q and hence on p+q; the leaf scalars only add vectors in ℓ.

Take B to be the product of this star algebra and two five-leaf star algebras. In each of the latter use the brick X_i with central k² and leaf images e₁,e₁,e₂,e₂,e₁+e₂. Both have self-Ext¹ of dimension two. Write P_ij=X_i⊗DX_j. Let the lower positive bimodule A have one copy of P_ij at every i≠j. In the top C use one P_ii per diagonal. At 12,23,31,32 use two P_ij each; at 13 use one P₁₃. At 21 use the seven distinct X₂⊗DZ_ℓ, one for each Fano line.

For β on each composable pair evaluate the two inside factors. Into the P blocks take this canonical product into the first listed copy, with coefficient one, except multiply the 1→2→1 product by ξ∈F₄ outside F₂. At 2→3→1 use all seven dual inclusions DX₁→DZ_ℓ as the seven product coordinates. Both reciprocal products are active on each pair, and the scalar incidence map from their three necklaces to the three diagonal top traces is invertible: its two determinant monomials have coefficients 1 and ξ, with distinct values in characteristic two.

Choose η:A→C[2] from the external Ext¹⊗Ext¹ description over Bᵉ. Use a fixed nonzero class of Ext¹(X₂,X₂) and the explicit Ext¹(Z_ℓ,X₁) class above in each of the seven 21 coordinates, with dualization on the right. On each P target choose nonzero coordinates, for instance the first one or two distinct elementary tensors in any fixed bases of the self-Ext¹ factors. A concrete finite dg realization comes from pushing out the product of the two hereditary arrow resolutions along these representatives: for the resulting exact sequence 0→C→V₂→V₁→A→0 put B in degree zero and V₁,V₂ in degrees one and two. The product of V₁ elements is through A⊗_B A→C→V₂. Its Peirce Euler matrix is [B]−[A]+[C].

For the rank update all left external factors are X_i, and for the right-hand contraction χ(X₁,Z_ℓ)=χ(X₁,X₁). Thus all seven replacements count numerically as P₂₁. Writing M for the top-minus-bottom multiplicities gives diagonal (1,1,1) and off-diagonal M₁₂=M₂₃=M₃₁=M₃₂=1, M₁₃=0, M₂₁=6. Since each B_i is hereditary directed with Cartan determinant one, the determinant lemma reduces the sign computation to

    det(I+M diag(−5,−1,−1))
      = det [[−4,−1,0],[−30,0,−1],[−5,−1,0]]
      = 4−5 = −1.

## The characteristic-specific incidence

The prescribed representation and product data have no lift of the same free-vertex-space, external-summand construction to a mixed-characteristic DVR. Indeed, on a lift the seven nonzero product maps to their individual off-diagonal outputs remain nonzero on the generic fiber. Over a field such a map out of P₂₃⊗_B P₃₁ requires a nonzero Z_ℓ→X₁ for each ℓ by the external decomposition; equivalently one can require the seven inclusions themselves as marked maps. On the special fiber the seven point lines are distinct, with every independent triple still independent in the generic fiber by a minor. Each central generic map of the two-dimensional line-object Z_ℓ must be injective: if its rank were one at most one of its three distinct input point lines could be killed, while the other two would have to lie in two distinct target lines within the same one-dimensional image. Thus all seven required collinearities persist in characteristic zero. Nonzero special extension coordinates alone would not suffice, since a lifted torsion Ext class can vanish on a generic fiber.

Normalize the three independent basis points to the standard axes. Rescaling these axes makes the points 12 and 13 their sums. Incidence of the seventh point with the line through 12 and 3 and that through 13 and 2 forces it to be proportional to (1,1,1). Its line with the first basis point therefore forces the point 23 to be (0,1,1) up to scalar. The three points 12,13,23 must also be collinear; their coordinate determinant is −2. This is impossible in characteristic zero. This argument addresses lifts preserving these module and product summands; it does not claim there is no unrelated lift of the abstract dg algebra.

## Nonzero fifth cyclic homology

Apply the arbitrary-characteristic bound in [the reciprocal-word bound](2026-11-19-154111-reciprocal-cyclic-words-in-arbitrary-characteristic.md). For the seven tops at 21 the two cuts have Hom/Ext¹ dimensions (1,2) on the unchanged side and (0,5) on the Fano side, giving 35 dimensions in total. The remaining off-diagonal P outputs contribute respectively 16 at 12, 8 at 13, 8 at 23, 16 at 31 and 8 at 32. The projected target therefore has dimension 91. Heredity makes the degree-three two-cut source zero. The two all-bottom triangles with one decoration contribute at most 2(6+2+2)=20. It follows that

    dim HC₅(R relative to B) ≥ 71

in characteristic two, for every choice of the operations on these bimodules. Hence this proper negative dg algebra has unbounded simple Tor. The proof uses the primitive marked cyclic sectors directly, so it still applies even though the incidence data cannot be lifted for a characteristic-zero comparison.
