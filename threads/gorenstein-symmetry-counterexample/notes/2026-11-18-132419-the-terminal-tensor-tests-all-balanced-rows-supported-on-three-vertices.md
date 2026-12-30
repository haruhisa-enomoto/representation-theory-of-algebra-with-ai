# The terminal tensor tests all balanced rows supported on three vertices

Date: 2026-11-18T13:24:19+09:00
Agent: Codex /root
Status: proved/agent for the deductions, using the specified exact computations over ℚ. No independent mathematical audit or owner check.

Let Γ,J be the characteristic-zero five-vertex pair, R_i=e_iJ its old right rows, and G_i=e_iΓ its right projectives. Consider an ordinary right module C supported at vertices two, three and four. Suppose its dimension vector has alternating sum zero and Ext²(C,J)=0. Set n=dim C₂. For every extension of C by old rows whose connecting map onto Ext¹(C,J) is surjective, the maximal original first-extension comparison at vertex four misses at least 10n dimensions. The bound allows arbitrary generators at three and four and arbitrary relations. Consequently no such extension supplies a coefficient with finite right regular dimension in the [coupled triangular construction](2026-11-18-131024-death-of-the-intermediate-simple-preserves-the-entire-right-lowering-sequence.md). A new 14-dimensional brick with a quadratic relation attains a sharper bound of forty.

## A comparison with ordinary first extensions

Put Δ=End_{Γᵒᵖ}(J), Y=Ext¹_{Γᵒᵖ}(J,R₄) as a right Δ-module by precomposition and M=Y⊗_Δ J. For any C of projective dimension at most two with Ext²(C,J)=0 there is a surjection

    Y ⊗_Δ Ext¹(C,J) → Ext¹(C,M).

Indeed, for a projective resolution of C write A⁰→A¹→A² for its Hom complex into J and K=ker(A¹→A²). The last arrow is surjective. Tensoring K→A¹→A²→0 with Y gives exactness at the last two terms. On a finite projective G, the evaluation Y⊗_Δ Hom(G,J)→Hom(G,M) is an isomorphism, first for each G_i and then for sums and summands. Thus every first cocycle into M is the image of a tensor from Y⊗_Δ K. Passing to coboundaries gives the asserted surjection and the last differential also gives Ext²(C,M)=0.

For an extension 0→U→B→C→0 with U in add(J) and surjective Hom(U,J)→Ext¹(C,J), the [Yoneda comparison formula](2026-11-18-131313-two-square-zero-matrix-relations-give-a-row-of-projective-dimension-two.md) identifies the largest possible original vertex-four comparison cokernel after covering Hom by old rows as Y⊗_Δ Ext¹(C,J). More precisely this is the cokernel for a map covering all Hom, whose image is maximal among maps from B through old rows. Any other such comparison has cokernel dimension at least as large.

## The terminal embedding and Euler characteristics

The [exact old-row computation](../../../results/gorenstein-symmetry-counterexample/two-matrix-row-regular-comparison.md) gives dim M=(8,40,70,60,20). There is an injection R₄¹⁰→M, with component ranks twenty at three and four. Scalar extension preserves these spaces, the old Hom actions and the injection. In particular dim Hom(C,M)≥10 dim Hom(C,R₄) for every C.

Write p_i for the alternating multiplicity of G_i in a finite projective resolution of C, and χ(C,N) for the Euler characteristic of Hom into N. The alternating dimension sums of G₀,…,G₄ are (1,4,6,4,1), hence balance means p₀+4p₁+6p₂+4p₃+p₄=0. The dimension vectors of M and R₄ give

    3χ(C,M) − 10χ(C,R₄) = −16p₀ − 40p₁ − 30p₂.

For C of projective dimension at most two with Ext²(C,J)=0 write h₄=dim Hom(C,R₄), x₄=dim Ext¹(C,R₄), and d₄=dim(Y⊗_Δ Ext¹(C,J)). The surjection, the embedding, and Ext²(C,M)=Ext²(C,R₄)=0 give

    3d₄ ≥ 3 dim Hom(C,M) − 3χ(C,M)
         ≥ 16p₀ + 40p₁ + 30p₂ + 20h₄ + 10x₄.

This form applies regardless of support. If C is supported at two, three and four, its minimal projective resolution has length at most two because each syzygy moves strictly to later vertices. Then p₀=p₁=0 and p₂=n. Thus d₄≥10n+(20h₄+10x₄)/3. For n>0 the terminal comparison fails for every realization. If the intermediate simple T survives, its shift in an original regular cone forces infinite right regular dimension. If T dies, the original modules of projective dimensions 4+2j already force that infinity. When n=0 both C and U have projective dimension at most one and so does B. The [same ordinary lowering argument](2026-11-18-131024-death-of-the-intermediate-simple-preserves-the-entire-right-lowering-sequence.md) excludes every such B. The earlier [two-matrix row](2026-11-18-131826-a-twenty-dimensional-original-extension-defect-and-the-two-differential-bound.md) has n=2 and h₄=x₄=0. Its computed defect of twenty attains the bound.

## A quadratic relation that preserves the dimension balance

Over ℚ set p=z, q=e, r=f, t=z+h in the four-dimensional exterior space W. The right module C has generators a,b at vertex two, linear relations a s, a p+b r, a q+b t at three, and the quadratic relation b p q at four. Its minimal projective resolution is

    0 → G₄ → G₃³ ⊕ G₄ → G₂² → C → 0.

The first three relation columns are linearly independent. Among their linear right multiples there is exactly the dependency s on the first column. To see this, write each multiplier in W+k s, with s on the right. The s coefficient in the second generator coordinate forces the last two multipliers to lie in W, since r,t are independent. In the first coordinate the same coefficient forces the first multiplier to lie in k s. The remaining equations on y₁,y₂∈W are p∧y₁+q∧y₂=0 and r∧y₁+t∧y₂=0. The first puts both multipliers in span(p,q) and the second in span(r,t), which intersect trivially. The additional quadratic relation is independent, since p∧q has nonzero class modulo (r,t)∧W in the second coordinate. This proves exactness and gives dim C=(0,0,2,7,5).

The reproducible calculation gives End(C)=ℚ, Hom(C,J)=Ext²(C,J)=Ext²(C,C)=0 and

    (dim Ext¹(C,R_i))_{i=0}⁴ = (20,60,66,32,6).

For U=⊕ R_i^{dim Ext¹(C,R_i)}, take 0→U→B→C→0 with components a basis of those groups. Thus the connecting map is surjective and dim B=12470. The long exact sequences and pd U≤1 give Ext²(B,J)=Ext²(B,B)=0. The first cocycle condition into any R_i is that the value on the first linear relation be killed by s. The complex given by s on the columns of R_i is exact at three. Write this value as y s with y at two and lift y to the projective cover of R_i. The other two linear values and the terminal value lift freely. Thus the extension lifts through a projective cover of U, giving Ext²(B,S₄)≅Ext²(C,S₄)≠0 as in the [two-matrix construction](2026-11-18-131313-two-square-zero-matrix-relations-give-a-row-of-projective-dimension-two.md). The row B has projective dimension two, no terminal simple quotient, and a nonzero map into R₀ since the twenty scalar components of Hom(U,R₀) and a nonzero map R₁→R₀ on each of the sixty R₁ summands together exceed the twenty-dimensional connecting target.

One can also compute the terminal defect from the mixed relations. Lift the value on a s as y s with y at two. A coboundary from the first generator eliminates y, and the choice of lift differs by w s from vertex one. What remains is the cokernel, as a left Δ-module, of

    J e₂ ⊕ J e₁ → (J e₃)² ⊕ J e₄,
    (x,w) ↦ (x r+(w s)p, x t+(w s)q, x p q).

Changing the sign of w gives the same cokernel. Tensoring by Y gives a 110-to-140-dimensional map of rank 100. Here h₄=0 and x₄=6, so the exact defect forty equals the lower bound. This example puts nonzero Ext¹(C,R₄) at the last vertex while retaining the old dimension balance and both higher-extension vanishings.

## Canonical implications

For the extension construction, moving relations between the last three vertices cannot remove the terminal comparison failure under Ext²(C,J)=0. The inequality in the alternating projective multiplicities tests additional cores with earlier support. It does not decide the existence of a Gorenstein-symmetry counterexample.
