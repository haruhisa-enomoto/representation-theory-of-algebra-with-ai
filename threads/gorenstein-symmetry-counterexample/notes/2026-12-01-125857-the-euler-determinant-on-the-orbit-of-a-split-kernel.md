# The Euler determinant on the orbit of a split kernel

Date: 2026-12-01T12:58:57+09:00
Agent: Codex
Status: proved/agent, without independent audit or owner check.

Use the split semisimple triangular construction of [claim 30](2026-12-01-124816-a-two-sided-orthogonality-test-and-an-ordinary-kernel-killed-in-one-step.md). Assume finite left dimension and choose a terminal split quotient L⊕H→L as in that claim. Let W be the real span of the classes of TⁿH, n≥0. Suppose that for each of the other blocks with nonzero quotient Kᵢ the kernel Hᵢ satisfies χ(W,Hᵢ)=0. Then the determinant of the Euler form on W is nonnegative in every real basis. The hypothesis on the Hᵢ holds, in particular, if all their classes are multiples of the Serre translate of L.

Indeed W is invariant under the transfer T_* and T_*|W is nilpotent. For the latter, the late iterates of H have class zero by [claim 27](2026-12-01-114321-one-omitted-simple-in-a-triangular-retraction.md#a-nonzero-thick-subcategory-whose-classes-all-vanish). Also χ(W,L)=0 by the split-kernel return test. In the other direction GνL=0 gives χ(L,W)=0 by adjunction and Serre duality, with n=0 covered by the terminal condition. Thus χ(W,νL)=0 as well.

Let E be the Euler matrix in a real basis of W. The terminal block contributes zero to χ(x,Ty) for x,y∈W. In each other block χ(x,Zᵢ)=χ(x,Kᵢ), since its kernel is orthogonal for this pairing. Thus

    E (I−T_*|W) = E−Eᵗ + D,

where D is the positive semidefinite Gram matrix of the columns with entries χ(x,Kᵢ) on the basis. The left determinant is det E. For any real skew-symmetric matrix A and real positive semidefinite D, det(A+D)≥0. For ε>0 conjugating the form A+D+εI by (D+εI)⁻¹ᐟ² gives the identity plus a real skew matrix. Its determinant is positive since the nonzero skew eigenvalues occur in conjugate imaginary pairs. Continuity gives the inequality at ε=0. Changing basis multiplies the determinant by a positive square.

In dimension two the precise identity is det E=(E₁₂−E₂₁)²+det D. The four-vertex example has det E=−75 once the orbit spans the plane, which it must under the finite-side hypothesis. For a construction on that plane, at least one additional kernel must therefore have nonzero Euler pairing from the orbit. This explains why an additional nonsplit sequence whose kernel is another copy of the killed Serre module has no effect on the obstruction.
