# A twenty-dimensional original extension defect and the two-differential bound

Date: 2026-11-18T13:18:26+09:00
Agent: Codex /root
Status: proved/agent for the deductions below, using the specified finite vertex-four calculation. No independent mathematical audit or owner check.

Let C and its extension B by old rows be the [two-matrix coefficient](2026-11-18-131313-two-square-zero-matrix-relations-give-a-row-of-projective-dimension-two.md) over ℚ(λ). No triangular action on B can make all the original regular comparisons surjective. Even if it captures every ordinary Hom, it misses twenty dimensions in Ext¹ at original vertex four. Thus every resulting ordinary algebra has infinite right regular injective dimension. More generally a pair of square-zero linear coefficient matrices with invertible s coefficients and the same resolution and old exactness has a deficit of at least six times the coefficient dimension in this construction.

## The fixed right module and the comparison

Put Δ=End_{Γᵒᵖ}(J), Y=Ext¹_{Γᵒᵖ}(J,R₄) with its action by precomposition, and M=Y⊗_Δ J as a right Γ-module. Write n for the dimension of the generator space at two. Suppose C is given through column four by the minimal resolution with first differential [D₁,D₂] and second differential diag(D₁,D₂), where D₁,D₂ are n-by-n matrices of linear words with D_i²=0. Assume that right multiplication by each D_i on the corresponding tuples in J is exact at columns two and three. The concrete pair of the preceding note meets this assumption, and the same holds for the subsequent deductions whenever this exactness is imposed.

A first-extension cocycle into J consists of two independently lifted tuples at column three. Exactness gives lifts A₁D₁ and A₂D₂ from column two. Coboundaries identify the simultaneous diagonal change of A₁,A₂ and the lift ambiguities are precisely the two images from column one. Consequently X=Ext¹(C,J) has the Δ-module presentation

    (J e₁)^{2n} → (J e₂)^n → X → 0

with the two maps given by D₁,D₂. For any extension B of C by a sum of old rows whose connecting map onto X is surjective, and with Ext²(C,J)=0, the [Yoneda tensor formula](2026-11-18-131313-two-square-zero-matrix-relations-give-a-row-of-projective-dimension-two.md) identifies the missing original first extensions at vertex four with Y⊗_Δ X when the triangular map covers Hom. For arbitrary h its image is contained in that of this maximal comparison. Right exactness further identifies Y⊗_Δ X with

    coker( (M₁)^{2n} → (M₂)^n ).

The [exact fixed-row calculation](../../../results/gorenstein-symmetry-counterexample/two-matrix-row-regular-comparison.md) gives dim(M₀,M₁,M₂)=(8,40,70) and says that the five linear arrows jointly identify M₀⊗E₁ with M₁. Therefore any one D_i whose s coefficient is invertible maps M₀^n injectively into M₁^n. Its square is zero, so the rank of M₁^n→M₂^n is at most (40−8)n=32n. The two images together have dimension at most 64n in their 70n-dimensional target. The common cokernel has dimension at least 6n for every such pair over the characteristic-zero base. Scalar extension preserves these finite Hom and tensor calculations.

For the two standard coefficient matrices with n=2, the dual pencil has generic rank 120 on its 140-dimensional domain. This gives dim(Y⊗_Δ X)=20, with the same value at λ=7. Finite right dimension would force T to survive by the [lowering-sequence argument](2026-11-18-131024-death-of-the-intermediate-simple-preserves-the-entire-right-lowering-sequence.md). With T surviving, even one missing original first extension gives a shift of T in that regular cone. This proves infinite right regular dimension for every h, first arm and first product on the specified B. If T dies the lowering sequence already gives that infinity.

## Adding a third condition

For the same n=2 pencil, an independent z block gives zero cokernel in the fixed M calculation. Adding another copy of the second linear relation with a different central parameter imposes exactly that additional z direction on the original generator space. The resulting right-module quotient C′ of C has vector (0,0,2,4,0). Indeed its degree-one space is (V⊗U)/P U, and its degree-two space is (Λ²V⊗U)/P(V⊗U), with P=eA+fB₀+hC₀ as in the preceding note. If P(ea+fb+hc)=0, the eh and fh equations give a=C₀⁻¹Ac and b=C₀⁻¹B₀c; the ef equation gives (A C₀ B₀−B₀ C₀ A)c=−c=0. Thus the map in degree two is bijective. This calculation concerns the generator quotient itself; its resolution no longer has the two-block form above.

The alternating dimension sum of C′ is −2. Every extension of C′ by old rows has the same sum because each R_i has sum zero. The [graded regular obstruction](2026-11-18-124512-coupling-the-entire-last-column-and-the-graded-kernel-at-the-two-roots.md) excludes all such extensions for a nonzero first arm, and a zero first arm already gives an unbounded right lowering family. Thus appending this single central relation repairs the indicated linear pencil but fails to produce a viable row.

## Canonical implications

The 3692-dimensional coefficient satisfies the simultaneous higher extension vanishings and the generation condition at four, yet its maximal original comparison fails at that very vertex. Two independent square-zero relation blocks with invertible s coefficients have a uniform positive defect under the stated hypotheses. The extra central relation changes both this defect and the alternating dimension sum.
