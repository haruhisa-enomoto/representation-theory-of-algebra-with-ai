# The triangle of three matrices detects a divided power at every prime

Date: 2026-12-16T18:48:16+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

In the extended cup complex of Lin and Miller Eismeier, for each prime p the first possible differential after d₃ over ℤ localized at p occurs on page 2p+1. It occurs for the alternating cubic on the entries of three matrices

    tr(ABC),           A of size 2×2,   B of size 2×(2p−1),   C of size (2p−1)×2.

Here the matrix entries are distinct exterior generators. In particular this is the usual matrix multiplication tensor, placed in the exterior algebra of the direct sum of its three factors. Its ambient rank is 8p. The differential is nonzero both over 𝔽_p and over ℤ. The ordinary and extended cup homologies of this example are nonisomorphic as Laurent modules over either coefficient ring.

At **p=2** this gives d₅≠0 in rank 16. It conflicts with a consequence stated in the introduction of the cited paper. Everything below is a direct proof about their explicit algebraic complexes. No Floer comparisons are hypotheses of the proof.

For the exterior convention, the dual homological statement, the universal coefficient argument and references see [the fourteen-plane calculation](2026-12-16-183550-the-fourteen-affine-planes-give-a-seventh-differential-in-extended-cup-homology.md). The source defining the insertion signs and powers is [Lin and Miller Eismeier, Monopoles, twisted integral homology, and Hirsch algebras](https://arxiv.org/abs/2108.00984v3), local `references/items/arxiv/2108.00984v3/source/torus-formulas.tex` lines 18–24, 35–52 and 58–63. The mod-two implication under discussion is in `introduction.tex` lines 57–60.

## 1. Grouping the trees one letter at a time

Let a be any integral alternating cubic. Work in the two-periodic exterior convention, filtering by exterior degree. Write A(a) for the multiplier a+a^{∘2}+⋯, with the periodic variable suppressed. We will compute this element successively, treating each exterior letter once in any fixed order.

For an even sum b of positive exterior degrees, γ_j(b) denotes its divided power. Expand it as a sum of products over unordered sets of j distinct monomial summands, including their coefficients. Equivalently take bʲ/j! over ℚ. The formula is integral, also for arbitrary degree-one linear substitutions by polynomial identity. Write ∂_v for contraction by the covector dual to the letter v.

Start with F=a. When treating v write

    F = F₀ + v b,           b=∂_v F,

with v absent from F₀ and b. Replace F by

    F₀ + v ( b − γ₂(b) + γ₃(b) − ⋯ ).                                      (1)

After all letters the result is A(a).

Here is a proof of the rule. Use the bipartite incidence graph on the chosen cubic monomials and their letters, joining each monomial to each of its three letters. The tree condition in the definition of insertion powers is exactly that this graph be a tree. Indeed replacing the three-edge star of a monomial by its two-edge path preserves connectivity and the difference between edge and vertex counts. Multiple edges in the path version are counted with multiplicity.

After treating a set of letters the terms are the trees in which all shared letters belong to this set. When v is next, a new tree using v as a shared letter splits on separating the occurrences of v into an unordered collection of old trees, each containing v once. They have no other letters in common. Conversely those are exactly the collections giving a nonzero exterior product after deleting the v's. The signs are as in (1). Writing two such oriented terms as v b₁ and v b₂, insertion at v gives −v b₁ b₂. Moving v from within either term to the front introduces exactly the exterior permutation sign, since the inserted term is odd. The remaining factors bᵢ are even. Equivalently root the incidence tree at v and do the insertions from its leaves toward the root. Each joining of two branches at a single letter is the signed substitution in the definition of the insertion product. The order within a branch gives the same sign by associativity of substitution on disjoint sets of other letters. This yields (−1)^{j−1} for joining j branches at v. The expansion of γ_j on a sum counts unordered choices with precisely these signs, including the case of coinciding supports, which contribute zero products. This proves the rule by induction.

## 2. The first possible obstruction

Work over ℤ localized at p. For the part of (1) with j<p simply perform the exterior algebra automorphism fixing the other letters and taking

    v ↦ v · Σ_{1≤j<p} (−1)^{j−1} b^{j−1}/j!.

It is invertible since b has positive degree and does not use v. It preserves the filtration and acts identically on the associated graded. The first omitted part in (1) has exterior degree 2p+1, with component (−1)^{p−1} v γ_p(∂_v a). The cubic part throughout is a. Later such automorphisms leave this component unchanged in that degree. Therefore pulling back by the composite automorphism gives, through exterior degree 2p+1,

    a + (−1)^{p−1} D_p(a),               D_p(a) = Σ_v v γ_p(∂_v a).           (2)

All subsequent terms have exterior degree at least 2p+3. This is an isomorphism of filtered complexes acting identically on the associated graded. It works also modulo p. For p=2 the automorphisms above are just identities and the degree-five formula is the elementary pair insertion formula.

Consequently all the intervening differentials vanish. The page at 2p+1 is the cohomology of exterior multiplication by a, and the differential is multiplication by the correction in (2). Indeed one can take a homogeneous a-cycle and its first possible remaining differential is exactly that component. The Laurent variable if restored contributes its p-th power.

There is an intrinsic reason for p here. Multiplication by ∂_v a induces zero on the a-cohomology, by the contracting operator ∂_v and its graded commutator with multiplication by a. But a divided power of ∂_v a need not act by zero. In fact p times D_p(a) does induce zero, by p γ_p(b)=b γ_{p−1}(b). On the cohomology the assignment from a covector ξ to multiplication by γ_p(∂_ξ a) is additive modulo p and scales by the p-th power. For additivity use the divided power addition formula. Each mixed term contains a lower positive divided power, hence an ordinary multiple of a first derivative since all smaller factorials are units. This explains the Frobenius dependence behind (2) and why its contraction with the letters is basis independent over the prime field.

## 3. A relation among matrix entries

Put n=2p−1. Write

    A = ( y₀  v ),          B = ( a₁ ⋯ aₙ ),           C has row i equal to (bᵢ  mᵢ).
        ( y∞  e )              ( y₁ ⋯ yₙ )

All letters in this display are distinct. Let J={0,1,…,n,∞} in the indicated order and put

    β = Σ_i aᵢ bᵢ,             B₀=β,           Bᵢ=bᵢ v−e mᵢ,          B∞=Σ_i aᵢ mᵢ.

Here and below sums with i alone run from 1 to n. Expanding the trace with the exterior signs gives

    a = tr(ABC) = Σ_{j∈J} yⱼ Bⱼ.                                              (3)

Write Y for the product of the y's in order, Yⱼ for the product omitting yⱼ with the sign chosen so yⱼ Yⱼ=Y. Consider the class in degree n+2=2p+1 represented by

    c = Y₀ v − Σ_i Yᵢ aᵢ + Y∞ e.

This is an integral cycle. Indeed the coefficient of Y in a c is

    β v − Σ_i (bᵢ v−e mᵢ) aᵢ + (Σ_i aᵢ mᵢ) e = 0.                           (4)

The correction in (2) is particularly simple on c. For a letter outside the y's every monomial in its derivative contains a y. Thus its p-th divided power has y-degree p, which annihilates c. For yⱼ the derivative is Bⱼ, giving

    D_p(a)c = Y ( γ_p(β) v − Σ_i γ_p(Bᵢ) aᵢ + γ_p(B∞) e ).                   (5)

## 4. A functional detecting (5)

In top y-degree the boundaries of multiplication by a are exactly Y times the ideal generated by all Bⱼ in the exterior algebra on the other letters. Give v and the mᵢ degree one in a separate grading, all other letters degree zero. That ideal is homogeneous since β has degree zero and each other Bⱼ degree one. Project (5) onto degree one in this grading. After removing Y only

    γ_p(β) v

remains, since the other powers have degree p. On this graded piece apply the substitution

    v ↦ e,             mᵢ ↦ −bᵢ,

keeping aᵢ,bᵢ,e. Each Bᵢ goes to zero, B∞ goes to −β and B₀ to β. Thus boundaries go to the ideal (β). To prove nonvanishing it suffices to show

    e γ_p(β) ≠ 0 modulo (β) over 𝔽_p.                                       (6)

Write xᵢ=aᵢ bᵢ. In exterior degree 2p+1 give each monomial e ∏_{i∈S} xᵢ with |S|=p value 1, orienting in the displayed order, and all other monomials value zero. The only inputs to multiplication by β that can contribute are e times p−1 whole pairs. Each has exactly

    n−(p−1) = p

ways of adding a pair. Thus the functional annihilates (β). Its value on e γ_p(β) is

    binomial(2p−1,p) = 1 modulo p,

by comparing coefficients of degree p in (1+t)^p (1+t)^{p−1} over 𝔽_p. This proves (6), and hence d_{2p+1}[c]≠0. In particular c is not a boundary. The functional also detects the integral formula over ℤ localized at p by reduction. The differential there has image killed by p by §2 and is nonzero. Localization commutes with the finite spectral sequence, which proves the integral assertion.

The two gradings used in this proof have different roles. We first use top y-degree to test membership in the ideal of the coefficients of the y's. We then project onto degree one in v,m before substituting. Substituting before this projection would allow cancellation with the term from B∞.

As in [the comparison of homology groups](2026-12-16-183550-the-fourteen-affine-planes-give-a-seventh-differential-in-extended-cup-homology.md#6-consequences-for-homology), the sum of parity dimensions over the field drops strictly at this page. The integral Laurent modules cannot be isomorphic by the universal coefficient sequence. Thus none of the primes are exceptions to the phenomenon for the explicit extended complexes.
