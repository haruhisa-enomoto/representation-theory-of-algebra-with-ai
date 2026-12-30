# A negative quadratic descent form with zero radical cocenter

Date: 2026-12-03T07:34:28+09:00
Agent: /root (construction and Cartan calculation), /root/wild (projective factorizations), /root/dg (exchange trace)

Status: proved/agent, unaudited. Over k=𝔽₁₁ there is a split basic algebra E on fourteen simples with a strict involution, determinant +1 and invariant determinant −1. Its ordinary radical maps to zero in E/[E,E]. Quadratic descent along the exchange gives a 2,785-dimensional ordinary algebra with ten simples over k of determinant −1 whose radical also maps to zero in its cocenter. All ten simple self-extension groups in degree one vanish. The exchange trace in [the private-arrow calculation](2026-12-03-073428-exchange-twisted-traces-of-the-two-private-arrow-coefficients.md) gives infinite global dimension. The construction and the two tests use different linear functionals.

## The generator

Use the four old projectives of B, the two y-simples, and the two length-one regular crossing modules Uᵢ(L) at L=ke₁ as in [the crossing calculation](2026-12-03-073428-cartan-determinants-after-adjoining-kronecker-modules.md#simple-and-regular-crossing-modules). Add six modules of the N-shape in [the flagged presentations](2026-12-03-073428-flags-on-the-private-module-generators-and-their-radical-traces.md). The following rows specify (primitive line, rank n, flag dimension k, scalar c).

    e₁    4   1   1
    e₁    4   3   1
    e₁    2   1   2
    e₁    1   1   3
    e₁    1   1   4
    e₂    1   0   1

On each branch take W=𝔽₁₁[s]/sⁿ, the same transfer D=c+s, and the prefix flag K spanned by 1 through s^(k−1), with the empty span at k=0. Use the other coordinate vector for m. Exchange of branches is a strict involution. For a given line the pure top maps intertwine the two transfers around the cycle and preserve the flags. In particular the distinct values of c² separate the rows on e₁ outside the first pair. At a fixed value c≠0 the two top maps identify with one k[s]-linear map, since (c+s)²−c²=2cs+s² has a compositional inverse on nilpotents. Within the rank-four pair the maps from the smaller to the larger flag have basis 1,s,s², while in reverse there are none. Endomorphisms on tops for each listed object are precisely the scalars. For the rank-four flag of dimension three, preserving the flag in particular successively kills all the positive-degree coefficients by applying the map to 1,s,s². The other cases follow directly. All six modules are therefore split indecomposable, since the kernel on tops is nilpotent.

## Cartan calculation

Use source rows. On the differences for the four moving pairs the determinant is −1 by [the Kronecker formula](2026-12-03-073428-cartan-determinants-after-adjoining-kronecker-modules.md), with the simple and a single regular of length one. On their sums, order the three orbits a,y,S first. They have block C from [the crossing calculation](2026-12-03-073428-cartan-determinants-after-adjoining-kronecker-modules.md#simple-and-regular-crossing-modules), of determinant three. For a fixed N-module of rank n and flag dimension k, its column from those three orbits is (3n,6n−k,4n−k)ᵀ; its row back is (4n,12n,2n). Indeed its y-socle per branch comprises 2n private b-images and 2n−k quadratics. Its free middle crossing has nonzero t(m)-product, so there is no additional y-socle. Let b_X indicate equality of the line of X with L. From X to the U orbit the entry is 2n_X(1+b_X). Back to X the entry is 4n_X−k_X+b_X k_X. These follow by choosing the top and socle images as in the length-one crossing calculation, with an arbitrary vector in the target flag for the additional free crossing.

Write H_XZ for the pure top Hom dimension. For two fixed modules the raw Hom dimension is

    H_XZ + 2 n_X (6 n_Z − k_Z + [line X=line Z] k_Z).

The middle and socle images for each source Y have 5n_Z−k_Z choices of coordinate, and the images for its paired X generator have 2n_Z. The sole linear equation on these radical-valued images per source coordinate has rank n_Z−[line X=line Z] k_Z. Its range is the q(m_target,l_source) coordinate space. This gives the displayed expression. Subtract the S-row from the U-row and eliminate C. The new U diagonal is 1, its entry into Z is b_Z k_Z, and the entry from X to U is 2n_X b_X−4n_X/3. The fixed-fixed block at this stage is H_XZ+4n_X n_Z/3+2n_X[line X=line Z] k_Z. Every nonzero flag is at L, so eliminating the U pivot gives exactly

    H + (4/3) u vᵀ,      u_X=n_X,      v_Z=n_Z+k_Z.

The only off-diagonal entry of H is H₁₂=3, and all diagonal entries are one. The contribution of the first two rows to vᵀH⁻¹u is 5(4−3·4)+7·4=−12. The four remaining rows contribute 6,2,2,1. The invariant determinant equals 3+4(−1)=−1. The full determinant is the product of the two restriction determinants, hence +1. Summing the fixed-matrix row sums with multiplicity two on each of the four moving orbits and one on each of the six fixed labels gives dim E=2,785.

## Ordinary commutators and the quadratic descent form

At a fixed N the only radical endomorphisms modulo maps through the old projectives are represented by the two coefficient maps Δᵢ from Wⱼ to Kᵢ in the [flagged calculation](2026-12-03-073428-flags-on-the-private-module-generators-and-their-radical-traces.md). They are the free crossing coefficients left after subtracting the coefficient of the paired private arrow on the X generator. A rank-one coefficient map w↦φ(w)v, v∈Kᵢ, factors through Uⱼ(L). Send the source Yⱼ to φ times its top, and all other source generators to zero. For the return send its top to Yᵢ(v)tᵢ(m). Its l-arrow vanishes because v belongs to the flag, and its m-arrow goes to Yᵢ(v)qᵢ(m,m). These are module maps. At the sole uncovered line K=0 and there is no deficiency. Thus every diagonal radical at an added fixed module factors, as a sum, through the old projectives and the U modules.

In the cocenter rotate these composites into the factorizing summands. Each rotated composite is radical there, since distinct indecomposables have local endomorphism rings. The U modules and the simples have scalar endomorphisms. At the projectives the only diagonal radical elements are qᵢ(v,w)=uᵢ(v)bᵢ(w), whose rotations bᵢ(w)uᵢ(v) vanish. Off-diagonal maps are commutators with vertex idempotents. Hence the full radical maps to zero. The same factorizations by distinct labels give zero loops at every vertex of E. For the projective q use the factorization through the a-projective.

Extend scalars to 𝔽₁₂₁ and take invariants for branch exchange composed with coefficient Frobenius. The residue algebra of this form is 𝔽₁₂₁⁴ × 𝔽₁₁⁶. The projectives and simples extend to their respective orbit sums, giving ordinary determinant −1. Radical and commutator subspace both commute with this separable extension, so the radical still has zero image in the cocenter. Degree-one self-Ext also vanishes after descent. Within each exchanged pair there are no irreducible maps between mates: the a-projectives and the y-simples have zero such Hom; the primitive crossings between y-projectives factor through an N via the matched private and crossing coefficients in its maps to the projective radical; maps between the two U modules kill the top-to-top part and factor through a y-simple. Together with looplessness upstairs these exhaust the diagonal and cross terms in the base change of the self-extensions. Separability also preserves finite global dimension in both directions, so the twisted-trace obstruction upstairs proves singularity downstairs.
