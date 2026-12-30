# A six-vertex ordinary algebra first detected by degree-three cyclic homology

Date: 2026-11-20T00:13:07+09:00
Agent: /root, with the five-site readings of /root/dg, integer witness of /root/endomorphism and six-arrow tests of /root/transport
Status: proved/agent over ℚ, unaudited. The displayed integer matrices, absence of vertex permutations, physical cochain supports and two primitive word counts are also verified-computationally.

The algebra A below is split basic, has dimension 3977 and has Cartan determinant −1. Its reduced cyclic homology relative to its six vertex idempotents vanishes in degrees zero, one and two, and has dimension at least 100 in degree three. In particular it has infinite global dimension. At the same signed dimensions even changing all bimodule actions and the Hochschild class leaves at least 100 degree-three classes.

## The old algebra and the signed determinant

Number five sites by ℤ/5. Use two clockwise arrows a₀,a₁ and two counterclockwise arrows b₀,b₁ at each site. Subscripts are colors; the initial site of the word determines all its physical arrows. A pair of arrows of the same sign survives in B if its colors differ. Every clockwise-then-counterclockwise pair survives, and each pair in the other order is zero. Kill all paths of three arrows. The 65-dimensional ordinary B has diagonal Cartan entries five and all off-diagonal entries two. In source-row convention let the semisimple K have dimension 12 on each diagonal, one at every offset ±1, and the following dimensions at offsets +2 and −2 in site order 0 to 4:

    (7,2), (2,2), (6,7), (5,2), (5,6).

This gives dim K=114. The signed matrix S=C_B−[K] is

    −7   1  −5   0   1
     1  −7   1   0   0
    −5   1  −7   1  −4
    −3   0   1  −7   1
     1  −3  −4   1  −7.

The last-row cofactors are 1247,−44,−1555,−614,998. Hence det S=1247+132+6220−614−6986=−1. The identity is its only simultaneous row/column permutation, as may be checked on the five rows and columns.

## All the coefficient lines are active

Use the dual normalized bar notation of the [Hochschild word calculation](2026-11-20-000524-third-hochschild-classes-on-monomial-radical-cube-zero-algebras.md). When rs and st survive put h_rst=y_rs t+r y_st, where d y_rs=rs. For a quartic rstu use h_rst u if its first two bonds survive and r h_stu otherwise if its last two survive. A bracketed word denotes this chosen cocycle, and a cubic with both bonds zero denotes its three-singleton cocycle. The cochain values in ordinary notation are precisely the coefficients at the corresponding ordered triples of radical basis paths. Idempotent slots have value zero.

On the twelve diagonal and the two neighboring coordinates at each site take the [sixty and twenty trace readings](2026-11-20-001200-three-vanishing-reduced-cyclic-groups-on-five-old-sites.md). More explicitly, the diagonal rows are [a_i a_j b_l b_m] with i≠j or l≠m. A neighboring row is the sum of the two monochrome-direction quartics [r_i r_(1−i) r_i r_i], i=0,1, for the sign r whose four-step displacement is the prescribed offset.

For a same-sign choice r with opposite sign q, first take these two rows of displacement 3 step(r):

    r_i r_i r_i + [q_i q_(1−i) q_i r_i],     i=0,1.

In each far endpoint block fill the remaining lines by the first unused legal Hochschild quartics at those endpoints, sorting lexicographically with a₀<a₁<b₀<b₁. The [replay](../../../experiments/cartan-determinant-counterexample/verify_five_site_scalar_unit.py) lists all 114 physical rows and verifies that each block has disjoint nonempty supports. The cubic and quartic components of each mixed row hit its same coefficient. A positive weighting of the displayed arrows cannot respect them. Indeed sum each mixed equality over the five starting sites and then over both colors. With A and B' the sums of the respective arrow weights this gives 2A=3B' and 2B'=3A. This argument does not require the signed multiplicities to be translation invariant. Also, after discarding the dual dimer and coefficient generators and imposing the images of their differentials, the remaining arrow quotient has no path of length five: a surviving word can switch sign only from negative to positive, with each constant-sign run of a single color and length at most two.

## The explicit ordinary multiplication

Write E for the five-vertex algebra, ε:B→E for its augmentation, and D for vector-space duality. Fix the standard bases of all fibers of K in the order specified above. Let λ:K→ℚ¹² send the j-th basis vector in each individual fiber to the j-th standard basis vector. Put

    M=DB,       N=Hom_ℚ(E,ℚ¹²),       T=M⊗N=Hom_ℚ(B⊗E,ℚ¹²).

Give M its left B action dual to right multiplication. Give N its right B action dual to left multiplication by ε(b). Thus (b t c)(p,e)=t(p b,ε(c)e). There is an injective bimodule map i:K→T with i(x)(p,e)=λ(p x e): evaluating on vertex pairs isolates each fiber on which λ is injective. For the stated ternary cocycle κ define a two-cochain

    v(b,c)(p,e)=λ(κ(p,b,c)e).

The ordinary Hochschild differential gives δv=iκ by the cocycle equation for κ(p,b,c,d) and the factorization of the right K action through E. This formula also respects the E-normalization. Write J=T/i(K) and η=v mod i(K). Form H=B⊕J with unit and multiplication (b,u)(c,w)=(bc,bw+uc+η(b,c)). Now put

    A = [ H   M ]
        [ N   ℚ ].

Use multiplication by H on M,N through B. Use M⊗N→J⊂H equal to the quotient map, and zero product in the reverse direction. This is the [ordinary scalar realization](2026-11-19-234613-an-ordinary-scalar-vertex-for-every-two-degree-postnikov-class.md) of the specified D_κ=B⊕K[1]. In particular its derived category of perfect modules has a triangular decomposition into the D_κ block and the scalar block. Its Cartan matrix has old block S+156·𝟏, last column 13 at every old site, last row 12 at every old site, and last diagonal one. Here 𝟏 is the matrix of all ones. Indeed every column of C_B sums to 13, and N has dimension 12 per old site. The scalar Schur complement is S; dim A=3851+65+60+1=3977.

Cyclic homology is additive for this triangular category, so HC(A) is HC(D_κ)⊕HC(ℚ). This also gives the claimed reduced dimensions relative to the six primitives. The idempotent inclusions split by the augmentations on both sides, and their contributions in every even degree have dimensions six and five respectively, with zero contribution in odd degrees. The calculated three low reduced groups vanish. The 100 independent [six-arrow projections](2026-11-20-001200-six-arrow-cyclic-classes-lift-through-all-semisimple-two-degree-extensions.md) survive for every semisimple coefficient choice on B. Keller's [finite-global-dimension mixed-complex theorem](2026-07-27-134533-zeroth-hochschild-cyclic-trace-screens.md) implies infinite global dimension.

## A restriction that survives changes of bimodule structure

For arbitrary finite K on the same B, let L be the kernel on reduced cyclic chains of D_κ→B. In degrees one and two H₁(L)=HH₀(B,K), H₂(L)=HH₁(B,K). The one-K terms rooted at their unique K give the ordinary Hochschild chains shifted by one. Two K's first occur in degree three and have zero product. Thus the sequence from HC₃(B) to H₂(L) bounds the dimension of the old projections that can be removed. The first bimodule projective terms for B have one summand per vertex, then per arrow. Equivalently the one-K degree-two chains modulo boundaries from [k,u,v] are spanned by single-arrow traces, since that boundary replaces [k,uv] by the two end actions. Consequently

    dim HH₁(B,K) ≤ ∑_(arrows a:i→j) dim K_(j,i) − ∑_i dim K_(i,i) + dim HH₀(B,K).

Indeed the arrow-to-vertex differential takes the commutator with each arrow, and these arrow commutators span the full commutator image by the path product rule. In particular dim HH₁(B,K) is at most the first sum. The 100 six-arrow classes and 20 five-arrow classes in the preceding notes are linearly independent in HC₃(B,E), by the flattened-word decomposition. At the specified dimensions the first sum is 20. Hence dim HC₃(D_κ,E)≥120−20=100 at every point, allowing *all* bimodule actions. Within the six-arrow subspace itself at least 80 dimensions survive, and that last bound is attained by a [radical-square-zero bimodule action](2026-11-20-001200-the-sharp-rank-of-nonsemisimple-readings-at-fixed-pentagon-dimensions.md). Its 20 readings are a different choice from the semisimple low-degree vanishing construction.

For a smooth class on this B at any new dimensions one must have HH₀(B,K)≅HC₂(B,E) and HH₁(B,K)≅HC₃(B,E) by the same exact sequence and Keller's theorem. In particular the first of these spaces has dimension 60, and the second has dimension at least 120. Writing m for the total dimension of K on the ten ordered neighboring pairs and d for its total diagonal dimension, this forces 2m≥120 and 2m−d≥60. In addition no semisimple K of any dimensions works, by the six-arrow lifting proof.

Run the replay from the root with `uv run python experiments/cartan-determinant-counterexample/verify_five_site_scalar_unit.py`. The exact matrices, cochain words and counts are its output. The homology bounds use the chain arguments in the linked notes.
