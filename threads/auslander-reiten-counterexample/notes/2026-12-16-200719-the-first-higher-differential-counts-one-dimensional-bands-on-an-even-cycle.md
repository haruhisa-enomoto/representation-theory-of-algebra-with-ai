# The higher differential counts repeated bands on an alternating cycle

Date: 2026-12-16T20:07:19+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

For a simple cycle of length 2r≥4, orient all edges from one part to the other. Let M be **any finite-dimensional quiver representation** over a field of characteristic p>0. Assign exterior letters to its vertices and edges and form the cubic a=Σ_e z_e β_e of [the graph construction](2026-12-16-200513-bilinear-forms-on-a-graph-and-the-insertion-differential.md). Use the signed insertion differential A(a) and the exterior filtration.

**Theorem.** After extension to the algebraic closure let m_λ count the copies of the band with dimension one at every vertex and monodromy λ, using a fixed traversal. The following are equivalent.

1. Some m_λ≥2p−1.
2. The differential d_{2p+1} is nonzero.
3. There is any nonzero differential after d₃.
4. The sum of the two parity dimensions in extended cup homology is strictly smaller than in ordinary cup homology.

A string contributes nothing to m_λ, and an indecomposable band of monodromy a single Jordan block of size l>1 also contributes nothing. The numerical test counts direct summands. It is independent of reversing the traversal since that inverts all λ. In characteristic zero there is always collapse, by the unit rescalings of the z_e in §1 below.

For an integral cubic with these coordinates this is also a test after reduction mod p for the presence of a higher differential in [the original universal coefficient sequence](2026-12-16-191526-higher-differentials-in-the-integral-ozsvath-szabo-spectral-sequence.md), given the Floer comparison proved there. On the purely algebraic side the same test detects whether the [polynomial maps from the torus](2026-12-16-190036-the-torus-fibre-calculation-before-inverting-the-loop.md) have any finite strings longer than one. When they do, a string of length p occurs. Neither interpretation is used in proving the theorem.

## 1. Reduction

We may extend scalars to the algebraic closure. The string and band decomposition and the change from A(a) to Σ_e z_e H(β_e) are explained in [the graph calculation](2026-12-16-200513-bilinear-forms-on-a-graph-and-the-insertion-differential.md), with H(b)=1−exp(−b) defined using exterior divided powers. Characteristic zero permits H(β_e) to be written as β_e times a unit. In characteristic p, [the conjugation argument](2026-12-16-200613-exterior-conjugation-and-the-multiplicity-of-one-dimensional-bands.md) and the forest calculation establish collapse when every m_λ≤2p−2. Indeed the full multiplier is then obtained from the cubic by an exterior automorphism.

In general the first higher differential that can occur is d_{2p+1}. Divide the individual H(β_e) by their units through order p−1 as in [the conjugation argument](2026-12-16-200613-exterior-conjugation-and-the-multiplicity-of-one-dimensional-bands.md#3-removing-all-higher-terms), using unit changes of z_e. This gives, through exterior degree 2p+1, the multiplier

    a + (−1)^{p−1} Σ_e z_e γ_p(β_e).                                      (1)

Thus the indicated page is the homology of multiplication by a, and its differential is induced by the correction term. The variables on each vertex can be changed freely throughout, using the naturality of divided powers. In particular the computation of a nonzero differential can use the bases for a direct summand and its complement.

## 2. A cycle from the two paths around the polygon

Suppose m_λ≥2p−1. Select n=2p−1 of the indicated summands. Name the alternating vertices X₁,B₁,X₂,B₂,…,X_r,B_r in cyclic order. Write x_i for their selected letters at X₁, y_{a i} for those at X_a with a=2,…,r here using a as an index, and b_{a i} for those at B_a. Use z₀,z_∞ at the two edges incident to X₁ and v_a,t_a at the two edges incident to X_a, in the order toward B_{a−1},B_a. All the other vertex letters belong to the complement.

Choose bases on the selected summands so the part of the cubic they contribute is

    z₀ λ′ Σ_i x_i b_{1i}  +  z_∞ Σ_i x_i b_{ri}
       + Σ_{a=2}^r Σ_i y_{a i} (v_a b_{a−1,i} − t_a b_{a i}),               (2)

with λ′≠0. Indeed all the scalar maps along the complementary path to the first edge can be normalized to the prescribed signs, and the remaining scalar is common to the copies by their isomorphism.

Form a list of letters consisting of z₀,z_∞ and **every** vertex letter at X₂,…,X_r, including the complement. Denote its ordered product by Y and the signed product omitting a letter j by Y_j, with j Y_j=Y. Every monomial of the full cubic has exactly one letter in the list. Write its coefficient after moving that letter to the left as B_j, thus the cubic is Σ_j j B_j. These coefficients are even.

Put

    V=v₂⋯v_r,               T=t₂⋯t_r,          β=Σ_i x_i b_{1i}.

Modulo the relations v_a b_{a−1,i}−t_a b_{a i} we have

    β V = (Σ_i x_i b_{ri}) T.                                             (3)

Indeed move the b letter through the sequence of v's using the relations in order, then move the resulting b back past the t's, with the two signs canceling. Equivalently telescope the difference by changing one pair at a time. This expresses the difference as a sum of the selected B_{y_{a i}} times homogeneous coefficients of degree r−1.

Let Ξ be the product of all complementary letters at X₁. It kills the complementary parts of B_{z₀},B_{z_∞}. Consequently (3) gives an exact relation Σ_j B_j s_j Ξ=0 with

    s_{z₀} = (λ′)⁻¹ V,          s_{z_∞}=−T,

the other s_j provided by the telescope on the selected indices and zero on the complement. A cycle for the cubic is

    c = Σ_j Y_j s_j Ξ.

## 3. A nonzero image

Apply the correction in (1), suppressing its global sign. At any edge incident to X₂,…,X_r the p-th divided power contains p letters from the list in §2, so it kills c. The other two edges give in top list degree

    Y ( (λ′)⁻¹ γ_p(B_{z₀}) V − γ_p(B_{z_∞}) T ) Ξ.                         (4)

Top list degree boundaries are exactly Y times the ideal generated by all B_j in the exterior algebra on the remaining letters. Set every complementary letter at B₁,…,B_r to zero. The image of this ideal is generated by the coefficients of (2), all the other generators having become zero.

Use an auxiliary weight with v_a of weight one, t_a and all X₁ letters of weight zero, and b_{a i} of weight a−1. The ideal is homogeneous. The two terms in (4) after deleting Y have weights r−1 and p(r−1), distinct since r≥2. Project to the first. Now set v_a=t_a and b_{a i}=b_{1i} for all a. The ideal goes into (β), while the projected term becomes

    (λ′)^{p−1} γ_p(β) T Ξ.

This is nonzero modulo (β). Indeed the functional giving value one to the products of p different whole pairs x_i b_{1i} times T Ξ and zero to other basis monomials kills multiples of β. Each eligible input has p ways of adding a pair. The value on the displayed element is (λ′)^{p−1} times binomial(2p−1,p), nonzero modulo p. This is the same functional as for [the trace of three matrices](2026-12-16-184816-the-trace-of-three-matrices-gives-a-nonzero-higher-cup-differential-at-every-prime.md#4-a-functional-detecting-5).

Thus the cycle has nonzero image on page 2p+1. Every nonzero differential strictly reduces total dimension over a field, and the filtration is finite. This proves the theorem.

## 4. Minimality in the trace example

For tr(ABC), A of size 2×2, B of size 2×n and C of size n×2, the entries of A are the four edge letters of a square. The rows of B and columns of C supply its four vertices. The n columns and rows indexed by the contracted index are n copies of the same scalar band. Thus the sharp threshold is n=2p−1. In particular in this example deleting *any nonempty collection* of the cubic monomials leaves a collapsing differential mod p at that n. Each damaged square has broken into strings, so there are at most 2p−2 intact copies.

For these deleted supports the collapse also holds over ℤ localized at p. In fact on the intact part all edge pairings are sums of at most 2p−2 independent whole pairs, with unit signs. Every γ_j for j≥p lies in the ideal of the pairing by the subset argument in [§2 of the conjugation calculation](2026-12-16-200613-exterior-conjugation-and-the-multiplicity-of-one-dimensional-bands.md#2-a-linear-calculation-with-weights), which inverts only the integers 1 through p−1. Normalize signed pairs individually in that ideal calculation. The terms with j<p are ordinary unit-denominator powers. Hence H of each intact pairing is a unit times the pairing and the forest argument applies over this ring too. This minimality concerns deletion of terms in the indicated coordinates. It gives no lower bound for arbitrary cubic supports or ambient dimensions.
