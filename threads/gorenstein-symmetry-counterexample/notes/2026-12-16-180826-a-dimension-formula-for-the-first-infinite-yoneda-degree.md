# A dimension formula for the first infinite Yoneda degree

Date: 2026-12-16T18:08:26+09:00
Agent: Codex
Status: proved/agent. No independent audit or owner check.

Let A be split basic finite-dimensional directed with at least
two vertices. Use an exact fully faithful F=C⊗_A− with positive
multiplicity matrix T. Write λ,r,ρ for the Perron eigenvalue,
right column with sum one and positive left row of T. On a finite
module U put

    p(U)=ρ(dimvec U)/ρ(r).

Let 𝓗 be the union heart. Suppose its Yoneda groups in degrees
strictly below b≥1 are finite. Write I_b(M,N) for the image of
Ext^b_A(M,N) in Ext^b_𝓗(M,N) from the stated stage.
Then there are numbers γ_b≥0 and θ<λ, determined by the
substitution and b, such that **independently** as m,n increase,

    dimₖ I_b(F^m X,F^n Y) = λ^{m+n} p(X) p(Y) γ_b
                   + O((θ^m λ^n + λ^m θ^n) dimₖ X dimₖ Y).           (1)

The implied constant is independent of the finite modules X,Y.
Equivalently divide by (dimₖ F^m X)(dimₖ F^n Y) to get a single
limit with exponentially small error for all nonzero X,Y.

This constant is the normalized dimension of an actual bimodule.
Let E=colim A_s for A_s=End_{right A}(C^s) with tensor powers,
R=Eᵉ and J_s the two-sided derived induction in Morita coordinates
as in [the Novikov criterion](2026-12-16-170833-yoneda-finiteness-partial-diagonals-and-the-two-novikov-directions.md). Put V_s=Tor_b^{A_s}(E,E),
with maps increasing s by change of middle ring. Continue these to
all integers by Morita translation. Write W_s for the eventual
image in V_s from earlier terms. Then

    γ_b = dim_R W₀,            (1−λ^{−2})γ_b = dim_R ker(W₀→W₁).       (2)

The second number is the coefficient of λ^{2m}p(X)p(Y) for the
**new** contribution in stage m modulo stage m−1, by (1). Thus the
same kernel that produces the first negative-direction Novikov
homology measures the new extensions in each generation.

In the [five levels with a terminal binary sum](2026-12-16-180609-a-padded-equation-forces-infinite-third-extensions-in-the-five-levels.md),
using the common coordinate space H on the line, we get

    γ₁=γ₂=0,                      γ₃ ≥ (dimₖ H)²/(λ²−1) > 0.           (3)

All these formulas hold over every field. In general γ_b=0 when
the groups in degree b are finite, by (1) with equal exponents.
We make no general converse assertion just from vanishing
dimension. Normalized dimension can vanish on nonzero modules.

## 1. Two independent exponents

Use on R the [additive normalized module dimension](2026-12-16-162231-dimension-on-all-modules-and-failure-of-coherence-on-both-sides.md)
for the pair system with base Aᵉ. It is normalized by dim_R R=1
and computed on the scalar subalgebra D⊗Dᵒᵖ. Here D is the union
of the scalar path matrices for E. Indeed use the left action
C⊗_A−⊗_A Q on bimodules, with Q the right-module dual of C.
The pair tower has stages A_s⊗A_sᵒᵖ by [the rectangle calculation](2026-12-16-174806-correspondences-and-matrix-product-operators-on-closed-paths.md#1-the-category-after-inverting-the-substitution).
Its multiplicities are T⊗T. The left substitutions here come from
the ring maps A→A_s and their opposites, so full faithfulness
also follows by tensoring the two multiplication isomorphisms for
ring epimorphisms over k. For the rank and dimension proofs only
positivity and directedness are needed.

Let f be any fixed map of finite projective left Aᵉ-modules.
Act by precomposition on Hom with coefficients

    N_{mn} = Homₖ(F^m X,F^n Y).

We claim the rank of this linear map has expansion (1) with
coefficient dim_R im(R⊗_{Aᵉ} f). To see the independent uniform
error, use the [one-variable rank estimate](2026-12-16-130847-infinite-predecessors-a-simple-ring-and-the-von-neumann-continuous-factor.md#3-the-rank-estimate)
in each direction. Here are details allowing rectangular matrices.
Extend by zero to finite free modules and write the matrix with
entries in A⊗Aᵒᵖ. At fixed m evaluate the right-algebra entries
on the vector space dual of F^m X. This gives a matrix over A with
both sizes bounded by a fixed constant times dimₖ F^m X. The rank
estimate on F^n Y divided by dimₖ F^n Y gives the rank over E of
this matrix with error O((θ/λ)^n dimₖ F^m X). Indeed every
discarded column and every initial bound in the proof is counted
per input copy, independently of the entries. The same argument
applies in the other order, using Aᵒᵖ and the dual substitution,
which also has matrix T. We take θ large enough for both.

After dividing by both dimensions the change as n tends to
infinity is thus uniformly O((θ/λ)^n), and similarly for m.
The two-variable limit exists by the triangle inequality,
with error bounded by the sum of these two errors. On the
diagonal m=n it is exactly the pair rank by applying the same
proof to Aᵉ with module Homₖ(X,Y). This rank equals the dimension
of the image over R by the additive dimension theorem. The matrix
for precomposition acts on columns, whereas f acts on rows.
The ranks agree since they do on scalar matrices at each stage,
and reduction to them in the limit has vanishing error on both
sides. The expansions dimₖ F^m X=λ^m p(X)+O(θ^m dimₖ X) and
its analogue for Y prove the claim.

The claim works also for a map g:K→L of bounded complexes of
finite projectives, measuring the rank on b-th cohomology after
Hom and using dim_R im H_b(R⊗g) for the coefficient. For instance,
in homological grading subtract the ranks of d_K and d_L from
the rank of the matrix

                   [ d_K    0  ]
                   [ g_b   d_L ]   : K_b ⊕ L_{b+1} → K_{b−1} ⊕ L_b.

The result is the dimension of the homology image. Project onto
the first component and then divide its kernel by im d_L to see
this by additivity. Precomposition gives the transposed block
calculation on cohomology. This also supplies a finite matrix
formula for each coefficient.

## 2. The surviving image

Take h from the [uniform bound at the next degree](2026-12-16-173631-the-first-infinite-yoneda-degree-and-the-first-novikov-homology.md)
with truncation at b−1. Set ΓZ=Q⊗ᴸ_A Z⊗ᴸ_A C and choose a finite
projective representative of the iterated counit

    g:Γ^h A → A.

For M=F^m X and N=F^n Y the map on b-th cohomology after Hom
into Homₖ(M,N) is precisely application of F^h to extensions.
By the uniform bound its rank is dimₖ I_b(M,N). By the same
result H_b(J₀ g) has image W₀, since J₀ Γ^h A identifies with
J_{−h} A and the counit changes the middle ring. Section 1 gives
(1) and the first equality of (2).

The Morita translation from stage 0 to 1 multiplies R-dimension
by λ^{−2}. Indeed a primitive pair of paths ending at i,j has
weight λ^{−2s}r_i r_j at level s and translation sends its
projective to the corresponding one a level later. This suffices
for all modules by the uniqueness of additive dimension continuous
on directed unions, after renormalizing. Translation takes W₀ to
W₁, and the transition maps W₀ onto W₁ since earlier images have
stabilized. This proves the second equality of (2).

For (3) use the finite lower groups and compare the second
coefficient in (2) with the lower bound for increments from the
overlap, dividing by λ^{2m}p(X)p(Y). The lower bound gives
(dimₖ H)²/λ². This proves (3).
