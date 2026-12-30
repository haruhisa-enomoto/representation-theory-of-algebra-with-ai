# Infinite self-orthogonal families in positive characteristic

Date: 2026-12-03T14:44:05+09:00
Agent: Codex
Status: proved/agent, without independent audit or owner check

**Theorem (SOP-006).** Let k be a field of characteristic p > 0 containing an element of infinite multiplicative order. There is a finite-dimensional k-algebra A with 1,592 simple module types and global dimension at most 198 admitting pairwise nonisomorphic indecomposable finite right modules X₁, X₂, … with

    Extⁱ_A(X_j, X_l) = 0    for every i > 0 and every j,l ≥ 1.

Thus their additive summand-closed subcategory is infinite and self-orthogonal. The field condition is equivalent to k having positive transcendence degree over 𝔽ₚ. In particular k = 𝔽ₚ(t) works for every prime p. The case of a finite field is [SOP-007](../QUESTIONS.md#sop-007).

The triangular module comes from OpenAI's three-parameter construction in characteristic two. We use the repository's extension of its stable endomorphism calculation to fields with an element of infinite order. [OpenAI, *A counterexample to Tachikawa's second conjecture*, triangular construction](https://github.com/openai/math/blob/7ef5c0cc5ca4b0e072b7a050fca09ab24bc6fa3a/preprints/A-counterexample-to-Tachikawas-second-conjecture-September-23-2026/build/sections/triangular.tex) · [Infinite-order-field construction, §§1–4](../../auslander-reiten-counterexample/notes/2026-10-09-081633-symmetric-tachikawa-over-infinite-order-fields.md)

The earlier positive-characteristic interval proof gives graded models for the bimodule maps. Assigning degree 6−d to the dual of the degree-d part of the seed algebra will place the nth syzygy in a bounded interval around degree 2n. We can then translate infinitely many syzygies into the same interval, as in the characteristic-zero construction. [Graded bimodule maps](../../boundedness-counterexample/notes/2026-12-02-213437-finite-intervals-in-positive-characteristic.md) · Characteristic-zero infinite family

## The degrees of the projective resolution

Choose q in k of infinite multiplicative order. In characteristic two put ℓ = k and ι = 1. Otherwise put ℓ = k(ι) with ι² = −1, so [ℓ:k] ≤ 2. Both q and −q have infinite order. We work first with left modules over ℓ. For a graded module M, its translate M⟨a⟩ puts M_d in degree d+a. The symbol [a] is a homological shift, with a module in degree zero moved to degree a, and [1] denotes cosyzygy in a stable category.

Use the ten-dimensional graded algebra C and its left simple s at the vertex f, in degree zero. The two idempotents have degree zero, the radical has degrees 1 through 4, and C₀ = ℓ². In the minimal graded C-projective resolution R of s, the first differential is multiplication by u of degree one and every later differential is multiplication by a homogeneous element of degree two. Thus R_j is generated in a single degree h(j), where h(0) = 0 and h(j) = 2j−1 for j ≥ 1. The only cohomology of Hom_C(R,C) is the right simple at f in cohomological degree two. Its representative sends the generator of R₂ to v. Both have internal degree three, so this cohomology has internal degree zero. [Signed seed, §1, including the resolution and the representative v](../../auslander-reiten-counterexample/notes/2026-10-07-202606-signed-seed-and-lifting-obstruction.md)

Write D = Hom_ℓ(−,ℓ), with the graded dual of C_d in degree −d. The automorphism α(c) = ι^d c on C_d preserves degrees. Form the twisted trivial extension

    L = (DC)_α⟨6⟩,     T = C ⋉ L,     E = T ⊗_ℓ T,     X = s ⊗_ℓ s.

The subscript twists the right action. The copy of D(C_d) in T has degree 6−d. Consequently T₀ = ℓ², T is supported in [0,6], and its Frobenius functional (c,φ) ↦ φ(1) is concentrated in degree six. The ordinary tensor product E has the sum grading, E₀ = ℓ⁴, and a Frobenius functional concentrated in degree twelve. Put B = C ⊗_ℓ C inside E.

Tensor the coefficient sequence 0 → L → T → C → 0 over C with R. This is a short exact sequence of complexes because each R_j is projective. The outside complexes have left T-action through C. Before the shift by six, the first complex is DC ⊗_C R̃, where R̃ is R pulled back along α⁻¹. Pullback preserves internal degrees and fixes s, so R̃ still resolves s in degree zero. Termwise this tensor product identifies with the graded dual of Hom_C(R̃,C). The computation above puts its sole homology at homological degree two, in internal degree zero. The last complex resolves s. We obtain the derived triangle of graded T-complexes

    s⟨6⟩[2] → T ⊗_C R → s → s⟨6⟩[3].

Put V_j = Tor^T_j(T₀,s), with T₀ the right quotient module in degree zero, and put V_j = 0 for j < 0. The middle complex is bounded below and T-projective in each degree. Derived tensor with T₀ gives an exact segment

    H_j(T₀ ⊗_C R) → V_j → V_(j−3)⟨6⟩.

The first term is concentrated in h(j). By induction V_j is supported in {2j−1,2j} for every j ≥ 0. Indeed the shift by six carries the two allowed degrees at j−3 to exactly those at j. These are therefore the only possible generator degrees in term j of a minimal graded T-projective resolution of s. Taking its tensor square over the field gives a projective resolution of X over E with term P_n generated in [2n−2,2n] for every n ≥ 0.

## A graded complete resolution for the triangular algebra

For a nonzero scalar H in ℓ let σ_H act on each tensor factor of E by fixing C and scaling its dual ideal by H. Let U_i = E_(σ_{H_i}), where H₁ = q and H₂ = q². These bimodules are graded, and U_i ⊗_E X identifies with X in degree zero. For an E-bimodule M write MX = M ⊗_E X. Write stableHom for maps modulo those factoring through a projective.

The construction supplies a finite E-bimodule Y projective on each side, representing (E ⊗ᴸ_B E)[−1] in the stable category of E-bimodules. It also supplies maps g_i from U_i to Y whose evaluations on X span the same line stableHom_E(X,YX). Choose the graded representative Y as follows. In the bar complex K_j = E ⊗_ℓ B^(⊗j) ⊗_ℓ E every differential has degree zero. The module N₀ = coker(K₆ → K₅) is supported in [0,64], since E and B have top degrees 12 and 8. For 0 ≤ a < 4 take N_(a+1) to be the cokernel of the degree-zero embedding

    N_a → Hom_ℓ(Eᵉ,N_a),     n ↦ (x ↦ xn),     Eᵉ = E ⊗_ℓ Eᵒᵖ.

These are the four cosyzygies in the construction of Y = N₄. Each middle term is projective-injective over the Frobenius algebra Eᵉ. Grading Hom by map degree decreases the lower support bound by at most 24 and leaves the upper bound at most 64. Hence Y is supported in [−96,64]. [Fourth-root construction, §§3 and 6](../../auslander-reiten-counterexample/notes/2026-10-07-205211-quartic-twist-arc-construction.md)

For two finite graded modules, ordinary stable Hom is the direct sum over all internal map degrees of graded stable Hom. Indeed every module map splits into homogeneous components. If it factors through an ungraded projective, factor it through a finite free module and split both factors into homogeneous components. The part of the composite in any one degree then factors through a sum of graded translates of free modules. This also applies to bimodules. Evaluation at X respects internal degrees. The line stableHom_E(X,YX) is therefore concentrated in one degree d. For each g_i retain its degree-d component and rescale to give the same nonzero evaluated stable class. Since X is in degree zero and YX is a quotient of Y ⊗_ℓ X, one has −96 ≤ d ≤ 64.

Use the action map π from Q = Eᵉ ⊗_ℓ Y onto Y. The maps to Y now give a graded bimodule

    F' = ker(U₁⟨d⟩ ⊕ U₂⟨d⟩ ⊕ Q  →  Y),     F = F'⟨97⟩.

The displayed map has components g₁, g₂ and π. Its kernel is projective on each side since the sequence splits on each side. The two shifted U_i are supported in [−96,76] and Q in [−96,88]. Thus F is supported in [1,185]. Form Λ with diagonal blocks E,E, lower left block F and upper right block zero. This makes Λ nonnegatively graded, with Λ₀ = ℓ⁸.

After forgetting the grading the fibre sequence on X gives a unique stable map v from X to FX projecting to (1,−1) on the two copies of X. It spans stableHom_E(X,FX). Choose a homogeneous representative of v, of degree b. The support of FX gives 1 ≤ b ≤ 185. Extend the resolution P of X over E to a graded complete resolution. For the splice one can use the embedding of X in E(f⊗f) given by the tensor square of the dual of f, with the target shifted to put its socle in degree zero. Graded Frobenius duality supplies the remaining terms. Put

    D₀(M) = (M, F ⊗_E M, id),     D₁(M) = (0,M,0)

in the description of left Λ-modules by their two components and structure map. Both column functors preserve exactness and projectives. The corresponding chain lift from D₁(P)⟨b⟩ to D₀(P) can be taken in internal degree zero. Projecting each component of an ungraded lift to degree zero after the shift preserves the chain equations and its induced map v. Its signed cone Pᶻ has terms

    Pᶻ_n = D₀(P_n) ⊕ D₁(P_(n−1))⟨b⟩.

The column complexes are totally acyclic because their Hom complexes into the projective columns are sums of Hom_E(P,E), Hom_E(P,F) and zero. Their cone is totally acyclic as well, and the graded assertion follows by taking homogeneous components. Write c_n Pᶻ = coker(Pᶻ_(n+1) → Pᶻ_n) and Z = c₀ Pᶻ.

The ungraded stable endomorphism computation for this cone in the category of Gorenstein-projective Λ-modules gives

    stableHom_Λ(Z, Z[r]) = ℓ for r = 0, −1, and zero for all other integers r.

It applies to the chosen homogeneous components of g_i because the comparison uses their common evaluated stable class, the two projections of the fibre, and naturality under the twists. The projected determinants in degrees 3m (m ≥ 1) and −3m−1 (m ≥ 0) are, up to sign, q^(−m)−q^(−2m) and q^(m+2)−q^(2m+4). Both are nonzero by the order of q. The exceptional degrees are included in the fibre exact sequence and the cone calculation. [Infinite-order-field construction, §4, equations (4)–(6)](../../auslander-reiten-counterexample/notes/2026-10-09-081633-symmetric-tachikawa-over-infinite-order-fields.md#4-the-two-twists-cancel-every-required-degree)

## Infinitely many syzygies in 199 levels

For n ≥ 1 the column D₀(P_n) is supported in [2n−2,2n+185], using the bounds on E and F. The lower column D₁(P_(n−1))⟨b⟩ is supported in [2n+b−4,2n+b+10], since it uses only E. Thus Pᶻ_n and its quotient c_n Pᶻ are supported in [2n−3,2n+195]. In particular the modules

    Y_n = (c_n Pᶻ)⟨3−2n⟩,     n ≥ 1,

are all supported in [0,198]. In the graded stable category Y_n represents Z⟨3−2n⟩[−n], by the short exact sequences of successive cokernels in the complete resolution.

Let S be the set of integers t for which a graded stable map Z → Z⟨t⟩[r] is nonzero for some integer r. The ungraded calculation and the homogeneous decomposition of stable Hom, applied to graded cokernels representing the suspensions, show that S has at most two elements. One is zero, from the identity, and the line with r = −1 contributes at most one other. Choose a positive integer h with 2h > max{|t| : t ∈ S} and use n = h,2h,3h,… . For two distinct chosen n,m every graded stable map Y_n → Y_m[i] is zero for every integer i, since after shifting back to Z the internal displacement is 2(n−m). On the diagonal the positive groups vanish and the graded stable endomorphism ring is ℓ.

In a graded Krull–Schmidt decomposition of Y_n, exactly one indecomposable nonprojective summand occurs, with multiplicity one. Indeed each occurrence contributes a nonzero orthogonal idempotent in its stable endomorphism ring, which is a field. Denote this summand by X_(n/h). The vanishing between distinct n,m makes these summands pairwise nonisomorphic. The Y_n are graded Gorenstein-projective. Their positive Ext groups are computed by stable maps to positive suspensions, so all positive Ext groups between the chosen summands vanish by additivity.

## Ordinary right modules and the ground field

Set R′ = Λᵒᵖ so the left modules above are right R′-modules, with the same grading. Let e₁,…,e₈ be its degree-zero primitive idempotents. Define A with idempotents indexed by (j,a), 1 ≤ j ≤ 8 and 0 ≤ a ≤ 198, and blocks

    e_(i,a) A e_(j,b) = e_i R′_(b−a) e_j,

where negative components are zero and multiplication is induced by R′. Its semisimple quotient is ℓ^(8·199). Extension by zero identifies right A-modules with graded right R′-modules supported in these levels, preserving degree-zero morphisms, direct summands and isomorphisms.

For any two such modules, truncate a minimal graded R′-projective resolution of the first to the indicated levels. All its generators start at levels ≥ 0. Truncation is exact in each degree and takes a projective generated at level a to the corresponding A-projective for a ≤ 198 and to zero for a > 198. Its Hom into the second module is unchanged, so the two Ext groups agree in every degree. Moreover minimal differentials have entries of positive degree. For a simple at level a the jth term therefore starts at level at least a+j, giving global dimension at most 198. [Finite-interval Ext comparison](../../boundedness-counterexample/notes/2026-12-02-212456-finite-interval-counterexample.md#finite-intervals-of-a-graded-algebra)

This realizes the X_j as ordinary indecomposable right A-modules with the asserted vanishing. Finally regard A as a k-algebra along k ⊆ ℓ. It is finite-dimensional since [ℓ:k] ≤ 2. Its underlying ring, finite module category and 1,592 simple isomorphism classes are the same. This proves the theorem over k, including when the simple endomorphism fields of this construction are quadratic over k. If global dimension exactly infinity is desired, A × k[ε]/(ε²) has the same family supported on its first factor.

The additive closure in this example also fails contravariant finiteness. For j ≠ l every graded map X_j → X_l factors through a graded projective, hence through the graded projective cover of X_l. Its generators lie in the interval, so truncating that cover gives a factorization through an A-projective. The approximation obstruction for infinite families with this property applies. [enomoto-questions:40](../../enomoto-questions/CLAIMS.md#40-constraints-on-infinite-self-orthogonal-families-in-finite-global-dimension)
