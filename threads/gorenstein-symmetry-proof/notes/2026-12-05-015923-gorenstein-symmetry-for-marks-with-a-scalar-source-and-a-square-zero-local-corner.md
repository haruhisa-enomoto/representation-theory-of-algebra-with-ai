# Gorenstein symmetry with a scalar source and a square-zero local corner in the marked algebra

Date: 2026-12-05T01:59:23+09:00
Agent: Codex and Codex subagent singular_kernel
Status: proved/agent

Let B=k⊕V with V²=0, let r=dim V≥2, and write A=End_B(B⊕N)ᵒᵖ. Take N basic with no projective or simple summand. Suppose its opposite algebra H of degree-zero Kronecker endomorphisms is

    H = [[k,U],[0,R]],       R=k⊕J,       J²=0.

Here U is any finite right R-module. Then the two regular injective dimensions of A are equal, including infinity. The obstruction on the left uses only the natural multiplicities in regular Ext. In fact no infinite-projective-dimension faithful brick K over this H can satisfy, for every finite left H-module Z and all sufficiently large j, the isomorphism of right H-modules

    Extʲ_H(Z,H) ≅ D Torⱼ^H(K,Z) ⊗ₖ K.                                (1)

This statement uses k as the endomorphism ring of the brick.

## The two regular tests

The right little finitistic dimension of H is at most one. The source component of a minimal projective cover is an isomorphism, so its kernel is supported at R, where finite projective dimension forces projectivity. For the left bound use the opposite triangular algebra, restrict the cover of a finite-pd module to the local source, and use that this restriction preserves projectives and minimality at that source. Its kernel is then supported at the scalar vertex. In particular H satisfies Gorenstein symmetry. When K=ker(V⊗top N→rad N) has finite H-projective dimension or T=top N finite H-injective dimension, the [perfect-factor descent](2026-12-05-011026-descent-through-a-square-zero-coefficient-with-one-perfect-factor.md) gives the result. Otherwise left finiteness implies (1) and makes K a faithful brick by the [singular evaluation and its scalar endomorphisms](2026-12-05-015923-a-faithful-brick-in-every-high-regular-extension.md). Right finiteness requires faithful regular Ext in arbitrarily high degrees for right H-modules by the [opposite evaluation](2026-12-05-014746-faithful-high-regular-ext-and-the-graded-endomorphisms-of-the-marks.md).

Write e for the scalar idempotent, f for the local one and d=dim J. If d=0 then H has finite global dimension. If d>0, every first syzygy of a right H-module is supported at f. For a right module (0,Y) the f-component of Extʲ_H((0,Y),H), as a left H-module, is Extʲ_R(Y,R), using the bottom right projective row. All these groups for j≥1 are annihilated by J: positive syzygies over R are semisimple and every map from a semisimple module into R lands in J. Thus the nonzero corner J⊂fHf annihilates every right-module regular Ext from degree two onwards. This excludes the finite-right case with both factors imperfect.

## The multiplicity on the left

Write S=R/J, W=UJ, U₀=U/W and A₀=ker(U₀⊗J→W), with b=dim A₀. In this argument Z=(0,S) is a left H-module. To compute its regular Ext, consider the triangle of left H-modules

    He⊗ₖ(U⊗ᴸ_R S) → Hf⊗ᴸ_R S → Z → .

Indeed the source and sink components of the second map are the zero map from U⊗ᴸ_R S to zero and the augmentation of the resolved S to itself. Apply RHom_H(−,H). The first two complexes in the resulting comparison are represented by RHom_R(S,fH) and D(U⊗ᴸ_R S)⊗ₖeH, respectively. Here fH=(0,R) as a right H-module. In degree j≥1 the comparison map is

    ρⱼ : ((Endₖ J)/k·1)⊗(J*)^{⊗(j−1)} → A₀*⊗(J*)^{⊗(j−1)}⊗eH .

Its image is supported in the bottom socle W of the projective rows. After reordering the factors it is ρ₁ tensored with the identity, where ρ₁ sends θ to the map A₀→W induced by multiplying (1⊗θ)A₀ inside U. For detail, the minimal free resolution of S over R has terms R⊗J^{⊗j} and differential multiplying the first letter. In positive degrees a cocycle into R takes values in J, and boundaries use the identity on the first J factor. Tensoring with U gives homology A₀⊗J^{⊗(j−1)}, since the boundaries are W⊗J^{⊗j}. Evaluation of a cocycle on such a tensor is precisely the indicated multiplication. The triangle therefore gives

    0 → coker ρⱼ → Extʲ⁺¹_H(Z,H) → ker ρⱼ₊₁ → 0.                      (2)

If b=0 then U is free over R and the right H-injective (k,0) has finite projective dimension. This contradicts the [primitive-injective consequence of the ordinary test](2026-12-05-011316-testing-the-remaining-local-generators-by-kronecker-extensions.md) in the Kronecker application. For the independent assertion about (1), use (2) directly. In (2) the entire left term vanishes when b=0, so all high regular Ext of Z are supported at f. If d≥2 they are nonzero and cannot be sums of a faithful K. If d=1 and b=0 the algebra H is Iwanaga–Gorenstein: U is free on the local side and R is Frobenius, so the two primitive right injectives have finite projective dimension (restrict their bottom fibres and use the two triangular rows). All regular Ext then vanish in high degrees. Equation (1) forces high Tor of K against each simple to vanish, so K has finite projective dimension.

Assume b>0. Then Extʲ⁺¹_H(Z,H) has nonzero scalar-vertex component of dimension b d^{j−1}. A faithful brick K satisfying (1) must be generated at e. Otherwise its quotient by the submodule generated at e is a nonzero module over the local R. It maps nontrivially to the simple socle of Kf, since Kf≠0, yielding a nonzero endomorphism of K that vanishes at e. The submodule coker ρⱼ already contains the whole e-component of the Ext group in (2). For large j the Ext group is generated there. Thus ker ρⱼ₊₁=0 and ρ₁ is injective. Put D₀=d²−1. We obtain

    Extʲ_H(Z,H) ≅ C^{d^{j−2}}   (j≥2),       C=(eH)^b / im ρ₁,
    Ω_H C ≅ (0,S)^{D₀}.

The displayed projective cover is minimal because its kernel lies in its radical. Krull–Schmidt and (1) now give C≅K^a with a a positive integer. If d=1 the kernel is zero, contrary to infinite pd of K. For d≥2 take large j. The multiplicity of K in the actual Ext group is a d^{j−2}. On the other hand a·dim Torⱼ^H(K,Z)=D₀ d^{j−1}, by dimension shifting to bottom R-projectives. Equation (1) forces

    a²=d(d²−1).

The two factors are relatively prime. The positive number d²−1 lies strictly between (d−1)² and d², so their product cannot be a square. This finishes both assertions. The [12-dimensional example](2026-12-05-015923-a-faithful-brick-in-every-high-regular-extension.md) shows why merely recognizing the single faithful brick in all the high groups can pass this test of isomorphism types while failing its multiplicity.
