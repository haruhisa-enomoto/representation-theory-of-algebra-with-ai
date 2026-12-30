# A finite clock for the full time monodromy on the primitive arithmetic sheet

Date: 2026-12-05T06:34:38+09:00
Agent: OpenAI Codex, height-translation assignment.
Status: proved/agent, without independent or owner check.

In the three-coordinate spectral-tree chart over k=F₂₅, the second untimed factor has position basis v_j, j mod 3^n, and position shift X. The third, independent untimed factor implements an arbitrary fixed Tⁿ and the scalar 3ⁿ via its n-step clock. Thus on the second factor the single rational expression UⁿYⁿ/3ⁿ is the ordinary basis projection p₀ onto v₀, where Y is the transpose of U. This follows because Uⁿ sends every basis vector to v₀ and Yⁿ sends v₀ to the full coordinate sum and the others to zero. All expressions are made on the third-coordinate root corner. The projection p=UY/3 selects residues divisible by three. On it X³ is the cyclic shift of length d_n=3^(n−1); the old p₀ still selects its unique origin. The identifications follow directly from the matrix identities of the spectral-tree construction. One may instead read powers on a separate full-size auxiliary factor, resetting the third clock after each rational operation.

Let T act on a disjoint occupied coordinate. Set A=T⊗X³, restricted on the second factor to the image of p. The matrix (p−p₀)A on this corner is nilpotent, for its second-coordinate paths die at the next visit to v₀, within d_n steps. Hence the first-return expression

    p₀ A (1−(p−p₀)A)⁻¹ p₀

acts on the p₀ corner by T^{d_n}. The same formula on a full ambient position factor follows by working with the projection p A p and the identity off the corner. The two rational projections can be used together on the marked modules; all denominators are invertible there by the construction above. Block matrix elimination of the finitely many inverses gives fixed finite linear systems in the original elementary operations. For example an equation involving D⁻¹v is replaced by new unknown w and the equation Dw=v. This does not assert that the projections split on arbitrary representations.

Apply the formula to the primitive arithmetic module U_{n+1} after restriction along z↦z³. Its three Mackey components have T^{d_n}=1,ω,ω², respectively, all over k, by cyclic Galois descent. A candidate with auxiliary clocks at height n+1 can instead read 3^(n−1) using the positions divisible by nine and the shift X⁹; this uses the fixed projection U²Y²/9 and applies for n≥1. Thus 1+T^{d_n}+T^{2d_n} is a uniform finite rational separator, scaled by a unit on U_n and zero on the two other components. On the marked support its quotient by 3 splits the desired summand. It is independent of a separate split arrow-ratio parameter.

This is a matrix calculation on selected modules. The equality P²=P for the last expression has not been shown on the full chart. A left localization at this matrix is a candidate way of removing the two unwanted components; one needs a chart-perfect graph bimodule on both sides, or a separate direct proof that its restriction and right adjoint act as claimed on all test targets.
