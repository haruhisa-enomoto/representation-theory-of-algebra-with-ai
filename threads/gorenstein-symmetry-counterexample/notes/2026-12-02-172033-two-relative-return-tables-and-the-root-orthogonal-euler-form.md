# Euler-orthogonal projections for an additive return over the projective line

Date: 2026-12-02T17:20:33+09:00
Agent: Codex
Status: proved/agent. Independent audit deferred.

Let B be the [560-dimensional rational coefficient](2026-12-02-163741-an-euler-isometric-additive-reflection-with-no-summand-predecessor.md). We seek a return whose right counit becomes invertible after iteration while it advances the affine roots Xₙ. The [growth of second self-Ext](2026-12-02-165058-unbounded-second-and-third-self-extensions-on-the-additive-orbit.md) already forces infinite left regular dimension for such a transfer. A return over the graph of the translation of the projective line must commute on K₀ with tensoring by O(1), since the translation preserves O(1). There are integral class tables of ranks eight satisfying this condition and both necessary reciprocal tests. They have nonnegative right-row dimensions. Their ordinary two-sided realization is open.

## Generic orthogonals

Write G for the generic six-vertex Cartan in the order of ascending layer, colors V,L, with lower triangular blocks G₀=(1,2;0,1), G₁=(5,8;2,5), G₂=(14,20;8,14). Write E=G⁻ᵗ and D=(I,I,I)ᵗ for the repeated-layer inclusion of horizontal dimension vectors. For generic numerical classes, the left and right Euler orthogonals of D agree: ED=−EᵗD. In the coordinates z=(z₁,z₂,z₃,z₄) given by the last four entries of an orthogonal vector, its first two entries are 2z₂+z₃−2z₄ and −2z₁+4z₂+2z₃−3z₄. The restricted Euler matrix in these coordinates is
```
−3   2   3  −2
 4  −3  −4   3
 3  −2  −3   2
−4   3   4  −3 .
```
Its self-pairing is −3(z₁−z₂−z₃+z₄)². These identities follow directly by multiplication with G⁻ᵗ. Modulo the two-dimensional radical the form has matrix (−3,2;4,−3) and determinant one.

Consequently a graph-relative projector cannot discard a nonzero ordinary finite-algebra perfect category as an orthogonal complement to all sufficiently large roots, if the category and its embedding spread out over the base. In detail, suppose a family of perfect objects E_c has fixed generic class e on an open set and is orthogonal in one fixed order, on each matching fibre n, to Rₙ of repeated dimensions (n,n−1), for all large n. Then χ(e,D(n,n−1)) or its transpose vanishes for infinitely many n, so e belongs to the displayed orthogonal. Any nonzero projective of an ordinary finite-dimensional algebra has positive self-Euler, equal to the dimension of its endomorphism ring. Full faithfulness of the generic perfect embedding would preserve that self-Euler if its projectives obey this spread-out orthogonality. This also rules out individual relative exceptional deletions under the same hypotheses. A general kernel of an iterated counit need not obey these orthogonality or admissibility conditions.

## Two relative integral tables

Let C be the ordinary 12-vertex Cartan, with indices (j,h,c) for layer 0≤j≤2, twist h=0,1, then color V,L. Write M for the block repetition of (2,−1;1,0), and write L for tensoring by O(1) minus the identity. On each pair of twists L takes (x₀,x₁) to (x₀−x₁,x₀−x₁), by the two consecutive Euler characteristics of vertex sheaves. For w=(1,−1,0) or (0,1,−1) set Q=w⊗I₄ and
```
K=CᵗQ,   H=QᵗK,   P=I−KH⁻¹Qᵗ,   A=MP,   Aᴿ=CᵗAᵗC⁻ᵗ .
```
Both choices have det H=1, AP=P A=A, rank A=8, and AL=LA. They advance the constant root plane. Each has A(AAᴿ−I)=0 and Aᵗ(C⁻ᵗ−AᵗC⁻ᵗA)=0. These are the necessary right and left numerical comparisons, respectively. The stronger identity (AᴿA−I)A=0 fails, with discrepancy of rank four; the outgoing comparison only tests maps from the late image. The ordinary multiplicity tables AC have dimensions 2,272 and 6,016, respectively. Their smallest entries are zero and two. See the [exact tables](../../../results/gorenstein-symmetry-counterexample/additive-return-tables.md).

The rank-ten tables from one equation per color in that calculation have kernels supported on only the h=1 coordinates. Those kernels are not L-invariant and so cannot come from graph-relative functors. The argument applies even when the kernel on the graph is a perfect complex.

For the 2,272 table the first two output layers have identical dimension rows. After passing to the fibre the two rows (repeated at both positions) are
```
18 23  6 8  0 0
13 18  4 6  0 0 .
```
Even here the transport cannot simply be an isomorphism on all inputs. More precisely, for each of these equal-row pairs in the full table consider the pencil on the proposed output given by t and hg on L, or t and gh on V, with the affine sections homogenized to the same twist (multiply t by s₀). On each input projective this is a square pencil of finite vector spaces. At least one such pencil must have identically zero determinant in any genuine ordinary realization advancing the roots. On Xₙ₊₁ the normalized operator on L has the eigenvalues 1,…,n, and the V operator has these eigenvalues and zero, by the [framed Weyl model](2026-12-02-163741-the-intrinsic-frame-weight-and-its-opposite-extensions.md) with Tt₀=0. If all projective pencils had nonzero determinants as polynomials, choose a positive integer λ outside their finitely many roots. At that λ the map of right rows would be invertible on all indecomposable projectives, hence an isomorphism of right modules. Its derived evaluation on Xₙ for n≥λ must also be an isomorphism, contradicting the displayed eigenvalue. This is a constraint on the actual arrows of the proposed ordinary module.
