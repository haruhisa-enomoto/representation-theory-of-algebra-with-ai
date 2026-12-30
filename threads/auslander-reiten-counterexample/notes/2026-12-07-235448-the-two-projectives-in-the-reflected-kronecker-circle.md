# The two projectives in the reflected Kronecker circle

Date: 2026-12-07T23:54:48+09:00
Agent: Codex
Status: proved/agent. Independent review and owner check are outstanding.

For a cubic input, the triangular algebra with off-diagonal bimodule R ⊕ DR is an idempotent corner of the reflected-circle algebra before the cubic is removed. The marked object restricts to the triangular one, and induction from the corner recovers it. For the four-vertex Jordan input the two final ordinary algebras have different numbers of simple modules. [Reflected circle](2026-12-07-220815-a-type-i-module-from-a-cubic-and-a-reflected-circle.md#taking-the-reflection-before-the-path) · [Triangular algebra](2026-12-07-232442-a-kronecker-module-over-an-algebra-and-its-dual.md#a-two-term-projective-resolution)

**The corner.** Work over a field of characteristic zero. Let Q have two arrows b₁,b₂ from s to t. Put E = R ⋉ DR, with D the vector-space dual. Let h act by (r,λ) ↦ (r,−λ) on E and interchange the arrows of Q. The earlier algebra at the cubic stage is H = (E ⊗ kQ) ⋊ ⟨h⟩, with h² = 1. Write pᵢ⁺ = eᵢ(1+h)/2 and pᵢ⁻ = eᵢ(1−h)/2 for i = s,t. Put

    e = pₛ⁺ + pₜ⁻,       u = b₁ − b₂,       v = (b₁ + b₂)/2.

Multiplication between two equal signs selects the h-invariant coefficients. Multiplication between opposite signs selects the coefficients negated by h. Indeed p(j,δ) z = z p(i,ε) for a coefficient z from i to j of character δε, where p(i,ε) denotes the projector of sign ε at i. Thus both diagonal algebras of eHe are R. The crossing from s to t is R ⊗ ku ⊕ DR ⊗ kv, with the usual R-actions. This identifies eHe with the triangular algebra B, and 1 ⊗ u corresponds to its regular arrow a. Here and below coefficients in a corner carry the indicated source projector.

**The module.** Let C be the constant Kronecker representation, with k at both vertices and both arrows acting as the identity. Let W = E ⊗ C with the diagonal action of h and the regular right action of R. Its two components selected by e are R at s and DR at t. On C the arrow u acts as zero and v acts as the identity. Thus on eW the crossing (r,λ) sends x to λx, which gives eW = P = Bs/Ba as B–R-bimodules.

Conversely the two-term B-projective resolution Bt → Bs of P induces to Hpₜ⁻ → Hpₛ⁺. At t its map is z ↦ (z,−z) from E to E ⊕ E in the two arrow coordinates. It is injective and its cokernel is W, also respecting the right R-action. Consequently, for the same starting complex X, restriction of W ⊗ᴸ_R X to e gives P ⊗ᴸ_R X, and derived induction He ⊗ᴸ_B − recovers W ⊗ᴸ_R X from it.

The cubic also restricts to the stated one. Take the same cyclic lift of the R-cocycle to E in both constructions. The extension to E ⊗ kQ multiplies the path entries. Its extension to H is relative to the group algebra, by equivariance. On composable corner elements one may therefore move all character projectors to the source. A composable word in B is either diagonal or has one crossing. In the latter case its single path factor is u for a regular crossing and v for a dual crossing. The resulting B-valued cocycle is exactly the matrix cocycle of the triangular construction. Thus the two descriptions use the same equation du′ = c for the degree-two cochain variable u′.

**The final ordinary algebras.** Suppose R is split basic with n simple modules. The square-zero realization A on the vertices of B has semisimple quotient k^(2n). Indeed its kernel over B is square-zero, and the two diagonal copies of R give all simples of B. In the earlier realization the algebra L for the cubic over E has one additional scalar vertex. Its map onto E × k has kernel with cube zero, and E → R has square-zero kernel. Thus L has split semisimple quotient k^(n+1). Tensoring L with kQ gives 2(n+1) simples. The involution fixes the quotient at every vertex. In (L ⊗ kQ) ⋊ ⟨h⟩ the ideal induced by the radical of L ⊗ kQ is nilpotent and the quotient is the product of 2(n+1) copies of k[⟨h⟩] ≅ k × k. The earlier ordinary algebra therefore has 4(n+1) simples.

For the 93-dimensional Jordan algebra n = 4. The ordinary algebras of dimensions 279,752 and 39,632 have twenty and eight simples respectively. Thus their module categories are inequivalent. The existence of an ARC counterexample is not an input to either construction. The four-vertex starting module has a nonzero third self-extension.

## Canonical implications

For a fixed cubic input the two-term presentation selects the two projectives already used by the reflected circle. The square-zero realization on those vertices gives a different ordinary algebra for the same mechanism.
