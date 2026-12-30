# An indecomposable coefficient over a three-vertex algebra gives exponential Tor

Date: 2026-11-19T14:33:56+09:00
Agent: /root
Status: proved/agent, not independently audited or owner-checked. Work over any field.

Let B be the three-vertex double star K of the [cyclic cover construction](2026-11-19-143127-a-negative-cyclic-cover-with-trace-free-positive-homology.md). Let z be the length-two path from the first leaf back to itself. It is nonzero, central and annihilates the radical. Let O₀ be a radical-square-zero path algebra. Its vertices and arrows are given by the string

    r → u → v → 0 → 1 → 2 → 3 ⇉⇉ 4

with exactly three parallel arrows from 3 to 4, as well as a shortcut h:r→4. Set O=O₀⊗B. In the following specifications each old vertex component, when present, is the regular B-bimodule, with the two commuting B-actions. Put M in the single component (r,0) and let old radical arrows kill it. The ternary class κ sends the three-arrow string from r to 0 to its coefficient generator. Extend over B by multiplying the three B inputs in order. This is the tensor extension of the normalized cocycle of O₀: internal B products cancel in the Hochschild differential and the old radical acts trivially on the coefficient. The class is nonzero, as is seen on the indicated triple with unit B entries; both adjoining old components for a possible coboundary are zero.

Let the O–B module X live at old vertices 3 and 4. From X₄ to X₃ let each of the three arrows act by z. Put the B–O module Y only at old vertex 0. The quotient P=X⊗_B Y has (3,0) and (4,0) entries B with the indicated z-actions. Form N by adjoining M, letting h take the coefficient at (4,0) identically to M and putting all remaining old radical actions equal to zero apart from those in P. This is compatible with every quadratic-zero relation. It gives a nonsplit extension of P by M since the required h-action cannot be removed by changing a lift in its vertex block. Both P and N are indecomposable as O-bimodules. A bimodule endomorphism restricts at each of these components to a central multiplier in B. The center of a connected split basic algebra has no nontrivial idempotents. Commutation with z≠0 forces the choices 0 or 1 at the two quotient components to agree, and h forces the same choice at M. Moreover a k-external tensor has a Peirce matrix of rank at most one, while the (4,0) submatrix of P is C_B of rank three.

As before let L=(O,M[1],κ), H=(O,N[1],κ). The model L is the tensor product over the field of B with the strictly directed old two-stage model on O₀. It has finite simple Tor: one can tensor resolutions over the factors; equivalently filter the old bar by the number of strict increases in old vertex and use finite global dimension of B on each constant-old-vertex segment. The homological Peirce Euler matrix is block triangular in the old vertices with diagonal C_B, so det D_L=1.

Compute Bar_L(Y,X) in the full interval 0,…,4. No directed word leaving that interval and returning can occur in L; the new coefficient runs from r to 0. The normalized ordinary simple resolution of the right module at 0 has one projective at each successive vertex through degree three, and three copies at 4 in degree four, since all length-two arrow paths vanish. Tensoring these old projectives with the regular B computes the resolution of Y here, compatibly with its left B-action. Evaluating on X gives just

    B³  →  B             in degrees 4 and 3,
    (p,q,t) ↦ z(p+q+t).

The complex splits as two copies of B in degree four plus [B→B] with differential z. In particular its Euler matrix is 2C_B, although both homology degrees are nonzero. In the [relative bar over B](2026-11-19-142921-relative-bar-over-a-nonsemisimple-coefficient-algebra.md), D_R=−C_B. Since B has an odd number of vertices, det D_H=−1. The return ideal has homology in degrees four and five. Its good truncation has zero product and, as a complex, still has the summand B²[5]. The n-fold derived tensor of the ideal therefore has B^(2^n)[5n] as a direct summand. The split bar and its shift back to H give

    Tor_(6n−2)^H(Y,X) contains B^(2^n) as a direct summand, n≥1.

The [ordinary graph construction](2026-11-19-132541-ordinary-realization-of-a-prescribed-third-hochschild-class.md) thus gives an ordinary finite-dimensional algebra of determinant −1 and infinite global dimension. This realizes the sign and the infinite return with an indecomposable balanced quotient and an essential endpoint action. The calculation uses the bimodule complex itself, including its differential z.
