# An ordinary modular matrix centralizer with one added simple

Date: 2026-11-20T03:32:49+09:00
Agent: /root
Status: proved/agent, unaudited.

Let k be any field of positive characteristic p and let B be any nonzero finite-dimensional basic k-algebra. There is an explicit module V of Loewy length two over the elementary abelian group G=(C_p)³ such that

    C=End_(kG)(V⊕k) = End_k(V⊕k)^G

has the same Cartan determinant as B and one additional split simple. Its global dimension is infinite exactly when B has infinite global dimension. For finite global dimension d of B the construction gives gldim C=max(2,d+1). Thus this restricted family of ordinary modular fixed algebras of matrix algebras retains the entire positive-characteristic counterexample problem. A negative singular input stays singular. Compare the [two-matrix centralizer reduction](../../cartan-determinant-proof/notes/2026-07-24-031018-two-matrix-centralizer-boundary.md).

## Operators and the endomorphism algebra

Let b₁,…,b_s generate B as a k-algebra, for example take a basis. On U=B^(s+1) let X shift the summands forward, killing the last one. Let Y have only its first row nonzero, with entries the identity and the right multiplications by b₁,…,b_s. An operator commuting with X is lower triangular block Toeplitz. Commuting with Y forces it to preserve the first summand, the image of Y, so that it is the same operator on every diagonal block and has no other entries. That operator must commute with all the right multiplications, which is equivalent to left multiplication by an element of B. In particular the commutant is B over the original field, and U is free of rank s+1 as a left B-module.

On V=U_top⊕U_soc let three group generators act by I+N_j, where N_j sends the top to the socle by, respectively, I,X,Y and vanishes on the socle. These operators commute, N_iN_j=0, and (I+N_j)^p=I. The first one identifies the radical and socle with the second copy of U. An equivariant endomorphism of V acts by the same element of B on both diagonal blocks; an arbitrary k-linear map from top to socle supplies its only off-diagonal block. Equivariant maps k→V identify with U, and maps V→k with U*. Their products through k span End_k U≅U⊗U*, with no relations beyond bilinearity, and the composites k→V→k vanish. This describes C and its multiplication. Its simple-vertex idempotent e has eCe=k and

    Ce⊗_k eC ≅ CeC,                  C/CeC ≅ B.

In particular CeC is heredity. The primitive idempotents of B lift by acting diagonally on V. The off-diagonal blocks and End_k U generate a nilpotent ideal, so the lifted idempotents and e give all the basic vertices of C. For d_i=dim_k e_iU, the dimension matrix of primitive corners in C has old block (dim_k e_i B e_j+d_i d_j), adjoining column and row (d_i), and bottom-right entry 1. Its scalar Schur complement is the corner dimension matrix of B. Dividing by the dimensions of the corresponding residue division rings gives identical Cartan determinants, including for nonsplit basic B.

## Global dimension

The ideal CeC is projective on both sides and its tensor description makes C→B a homological epimorphism. Concretely the right projective resolution CeC→C of B becomes 0→B after tensoring with B, so the restriction of B-modules preserves all their derived Hom groups. In particular infinite global dimension of B implies infinite global dimension of C.

Put f=1−e. As a left B-module fC is a direct sum of B and copies of U. For a right B-module Z the functor Z↦Z⊗_B fC is exact and sends projectives to C-projectives. The natural epimorphism onto the inflated Z has kernel (Z⊗_B U)⊗_k eC. This follows directly from the three entries through e in the displayed description of the algebra. Hence pd_C Z≤max(pd_B Z,1), with pd_C Z≥pd_B Z. For the new right simple, the radical of eC is the inflated U*, a direct sum of copies of the right dual of the left regular B-module. If d=gldim B>0 is finite this module has projective dimension d over B. Indeed a minimal length-d left projective resolution has nonzero Ext in degree d against the left regular module: embed an indecomposable summand of its final term into the regular module, obtaining a nonradical component that cannot be a boundary. Thus the left regular module has injective dimension d. Dualizing proves the assertion about U*. The simple quotient of eC then has projective dimension d+1. All other simples satisfy the preceding bound.

If B is semisimple, the nonzero right B-module U* has projective dimension one over C. In the epimorphism U*⊗_B fC→U* both the domain and kernel are projective, and its nonzero kernel lies in the radical of the domain because the ideal through e in fC lies in f rad C. Here U*⊗_B U≠0 by freeness. The new simple therefore has projective dimension two. This gives the asserted formula in all finite cases.

The single extra trivial summand matters for this construction. For split basic B the old centralizer End_(kG)(V) has Cartan matrix C(B)+ddᵀ. In the corner convention used above, d=(s+1)C(B)1, hence the determinant is (1+(s+1)² dim_k B)det C(B) by the rank-one determinant identity, including when C(B) is singular. This unaugmented centralizer always has infinite global dimension.

## Exact realization by a finite group with an element of order two

If p is odd, adjoining an involution acting by +I on U_top and −I on U_soc conjugates each group generator to its inverse. For the resulting finite semidirect product (C_p)³⋊C₂ the invariants in End_k(V) are precisely B: commuting with the involution kills the unrestricted top-to-socle block. This realizes the original algebra itself as an ordinary modular fixed subalgebra of a matrix algebra. Both constructions use inner actions on the matrix host. They do not change the homological evidence required for an input B to refute the conjecture.

In characteristic two the exact realization also works over every field, using (C₂)⁶⋊C₃. Replace the socle by U⊗k² and take the six square-zero maps from the top with components I⊗v_j, X⊗v_j, Y⊗v_j for the two coordinate vectors v_j. The order-three matrix with rows (0,1),(1,1) acts on k² and on the corresponding three pairs of group generators over the prime field. It has no fixed vectors or fixed covectors, even after scalar extension. Thus its commutant on the top plus socle has no cross blocks. The two identity components require the socle operator to be f⊗I₂ for the same f as on the top. The other four require f to commute with X,Y. The fixed matrix algebra is again exactly B.
