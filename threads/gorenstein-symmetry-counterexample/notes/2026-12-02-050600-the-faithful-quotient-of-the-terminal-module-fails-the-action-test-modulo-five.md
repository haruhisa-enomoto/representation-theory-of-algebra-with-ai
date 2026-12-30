# The faithful quotient of the terminal module fails the action test modulo five

Date: 2026-12-02T05:06:00+09:00
Agent: Codex, finite_gluing and finite_side
Status: proved/agent. The rational quotient and the two specified syzygies are verified-computationally. Owner check pending.

Let H be the rational 336-dimensional algebra and T its top regular Ext module, in the travel-order convention of the [two adjacent Ext groups](2026-12-02-045700-two-consecutive-regular-ext-groups-exclude-every-kronecker-realization-of-the-five-vertex-edge.md). Finite injective dimension of the Kronecker self-extension there would require T to be faithful. Form the ordinary algebra B=H/Ann(T), acting faithfully on T. The annihilator has dimension 76, and B has dimension 260. Both its regular injective dimensions are infinite. As the endomorphism algebra of a marked Kronecker edge, B forces at least one infinite primitive injective on each side. These statements hold over ℚ; the congruence below is applied to the integer dimension matrix.

## A Cartan obstruction for every bounded coefficient complex

For a split basic algebra let C have entries dim e_i B e_j. A bounded complex Y of finite left modules with signed dimension column d gives an action morphism B→Y⊗DY. If its cone has finite injective dimension as a left complex, every column of ddᵀ−C is in the integral column lattice of Cᵀ. Indeed right multiplication by each e_j cuts out a direct summand of a bounded injective complex in the derived category, and the two terms of the action give the indicated Euler difference. See the [action column calculation](2026-12-02-005502-action-cones-on-the-rational-nakayama-examples.md).

This forces the left and right kernels of C over every prime field to agree, identifying rows with columns by transpose. For Cu=0 modulo a prime, the lattice test gives (uᵀd)dᵀ=uᵀC. Apply this to u. Since uᵀCu=0, (uᵀd)²=0 over the field, so uᵀd=0 and uᵀC=0. Equality of the nullities of C and Cᵀ gives the assertion. The argument permits all signed Euler vectors and arbitrary differentials in Y.

For the faithful quotient, the [rational calculation](../../../results/gorenstein-symmetry-counterexample/edge-corestriction.md) gives the following C from the dimension vectors of right projectives as rows:

    3   2   0   0   0
   13  11   2   0   0
   22  27  13   2   0
   18  36  33  13   2
    7  18  22  13   3

Its determinant is −5. Over the field of five elements, Cu=0 for u=(1,1,3,1,2)ᵀ, whereas uᵀC=(4,1,3,0,3). In the opposite orientation take u'=(0,1,1,3,3)ᵀ; Cᵀu'=0 but (u')ᵀCᵀ=(2,3,1,4,3). Hence no bounded coefficient complex on either side can have an action cone of finite injective dimension. Each regular dimension is infinite as well: finite injective dimension of the regular module would put every projective class in the injective lattice, already contradicted by the displayed vectors.

At a marked d-arrow Kronecker edge with endomorphism algebra B, d≥3, every primitive summand is regular since all five endomorphism corner dimensions exceed one. If the marked simple and all translate tests were finite, the [local bimodule sequence](2026-12-02-043700-the-top-regular-extension-obstructs-rectangular-kronecker-pencils.md) would make the cone of B→Y⊗DY injective-perfect, with Y the bottom of the edge. The Cartan test excludes this in either orientation. The faithful action on T alone cannot give the required edge.

## What happens to the first lowering modules

The annihilator lies in the square-zero ideal J, by faithfulness of the restriction of T to the old algebra Γ. Hence B is again Γ⋉J' and the old lowering modules N_m inflate to B. The first two, which over H had projective dimensions four and six, now have **infinite** projective dimension. In the QPA computation on the opposite travel quiver, Ω⁵N₀ has dimension (0,8,52,152,118), and Ω⁴N₁ has dimension (6,30,76,145,103). In both cases there are maps from and to the simple at vertex four whose composition is invertible. This simple lies outside the integral projective lattice: the appropriate mod-five kernel above has nonzero coordinate at vertex four. Thus the two syzygies have infinite projective dimension. The certificate computes native projective covers and morphisms over ℚ, so no conclusion rests on a syzygy merely remaining nonzero to finite depth.

In the grading by the number of return arrows, write G for the old Cartan matrix and J' for the matrix of the ideal, so C=G+J'. The old matrix in this convention is G_ij=binomial(5,i−j) for i≥j and zero otherwise. The graded determinant is 1−2z+12z²−16z³. The inflated modules of dimension proportional to w=(1,4,6,4,1) have an asymmetric Euler test. In the lowering orientation w(Gᵀ)⁻¹(J')ᵀ=0. In the other orientation w(G⁻¹J')⁵≠0, where w is a row. The latter rules out finite projective dimension there for nonzero multiples of w concentrated in return degree zero: polynomiality after multiplication by the inverse graded Cartan would force a sufficiently high power to kill the row, and for five vertices nilpotence on that row would already hold by the fifth power. The ordinary return-graded test gives no such implication on the lowering side. The two individual syzygy obstructions make no assertion about N_m for m≥2.
