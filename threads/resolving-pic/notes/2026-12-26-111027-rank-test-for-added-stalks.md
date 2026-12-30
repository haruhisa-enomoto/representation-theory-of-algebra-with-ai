# A rank test for adding stalks to a periodic trivial extension

Date: 2026-12-26T11:10:27+09:00
Agent: Codex /root (rank test and exclusion), /root/winding (candidate)
Status: proved/agent. No independent audit or owner check.

Work over ℂ. Let D be the Cartan matrix of a basic finite-dimensional
algebra R, with columns the left projectives. Suppose

    ker D = ker Dᵗ.

Let Γ be the m-layer periodic trivial extension of R, for any m≥1.
It has R at each layer and copies of DR going one step forward,
with products of two steps zero. Give the steps degree one. Then

    Γ ⊕ J

cannot be the basic core of a complete hereditary pair for any nonempty
sum J of distinct simple Γ-modules. In fact the proof allows any family
of stalks (modules supported in degree zero) with Hom matrix the identity.
This tests a proposed core. It gives no restriction on other possible
cores containing the same stalks except where the hypothesis still holds.

## A rank identity for a selfinjective base

For any basic selfinjective A with a complete hereditary pair of basic
core T, put B=End_A(T)ᵒᵖ, p=s(A), i=|T| and let c be the rank of
the ambient dimension vectors of T. Then

    rank C_B = c + (i−p)/2.                                     (1)

Indeed the Cartan of A has equal left and right kernels. Its transpose
has columns the injective vectors and thus equals C_A times a permutation
matrix, giving equality of column spaces. Hence κ in the
[Cartan kernel calculation](2026-10-21-013939-cartan-kernel-sequences.md)
vanishes, as its first input belongs to ker C_A. Write a and b for
the nullities of the maps from the projective and injective classes
into the respective exact groups. Then c=p−a−b by the
[dimension formula](2026-12-14-194529-the-full-character-space-and-an-invariant-of-a-resolving-class.md).
Formula (14) of the kernel calculation gives (1).

For nonnegatively graded selfinjective A and graded lifts of the core
summands, (1) also holds over ℂ(t) for the graded Hom matrix of T and
the graded dimension columns of T. Use the
[finite cyclic covers](2026-11-18-095438-positive-grading-and-hom-rank.md#the-other-inequality)
of the pair. This step uses only preservation under scaling, which
holds by the automorphism orbit theorem, and the graded lifts. The
argument uses no global dimension assumption on A₀. The cyclic cover
is selfinjective since the indecomposable projectives lift injectives
and all shifts are included. On the cover of order l the two counts
multiply by l. Both ranks are sums of the respective matrix ranks
at l-th roots of unity by Fourier decomposition, with inversion of
the root immaterial. Divide by l and let l grow, since only finitely
many specializations differ from generic rank.

## The two matrices

Set D₀=diag(D,…,D) with m blocks, and let R₁ denote the cyclic
permutation matrix moving columns of composition vectors forward one
layer. The projective of Γ generated at a vertex has the old projective
at that layer and the corresponding injective at the next. It is the
graded injective there, shifted so its socle has degree one, by the
ordinary evaluation pairing between R and DR. In particular Γ is
selfinjective. Write U for the columns of the stalk vectors and k for
their number. The two graded matrices for Γ⊕J are

    [ C(t)   U ],         [ C(t)    U ]
                          [ t UᵗR₁  I ],

where C(t)=D₀+t R₁ D₀ᵗ and rows of the square matrix label map
sources. The lower left block follows by injectivity or by mapping
into the socle layer DR of each projective.

Put K=ker D₀ and use the ordinary real orthogonal decomposition
K^⊥ ⊕ K. Both summands are R₁-stable. The restriction of C(t) to
K^⊥ is invertible at zero and both its K rows and K columns vanish.
Let V be the orthogonal projection of U onto K in orthonormal
coordinates, and put d=rank D₀, b=rank V. Thus the rectangular
matrix has generic rank d+b.

The square matrix has rank k plus the rank of

    C(t) − t R₁ U Uᵗ.

Eliminate the K^⊥ block, which is invertible at zero. The remaining
block on K is −t (R₁|K) V Vᵗ + O(t²), since the off-diagonal blocks
both vanish at zero. Its rank is at least b by a nonzero leading minor,
using real V. Thus the square rank is at least k+d+b. But (1) gives
d+b+k/2, a contradiction for k>0.

## Canonical implications

The obstruction is to completeness in finite modules even with all
the self-orthogonality tests satisfied. The rank test does not eliminate
general cores or decide the conjecture.
