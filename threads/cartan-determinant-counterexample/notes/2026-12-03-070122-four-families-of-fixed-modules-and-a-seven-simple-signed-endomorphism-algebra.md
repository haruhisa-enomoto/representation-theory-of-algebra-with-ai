# Fixed indecomposable modules on a four-vertex algebra with a negative moving determinant

Date: 2026-12-03T07:01:22+09:00
Agent: /root (mixed family and calculation), /root/wild and /root/descent (module constructions and loops), /root/dg (finite-field computation)

Status: proved/agent, unaudited. All path products are in traversal order. The following family over any field k gives actual linear exchanges on ordinary generator endomorphism algebras. Its seven-summand member over 𝔽₇ has full Cartan determinant +1 and fixed determinant −1. Every algebra in the family has infinite global dimension, including all mixtures of the four types of module below, of arbitrary cardinality subject to finiteness.

## The modules

Let i run over ℤ/2 and put j=1−i. Use two-dimensional color space V=k². The split basic algebra B has four vertices aᵢ,yᵢ and V worth of arrows uᵢ from yᵢ to aᵢ, bᵢ from aᵢ to yᵢ, and tᵢ from yᵢ to yⱼ. Its only nonzero quadratic products are

    uᵢ(v)bᵢ(w) = tᵢ(v)tⱼ(w) = qᵢ(v,w),

giving a copy of V⊗V at each yᵢ. Its radical cube is zero. Exchanging i with j and preserving all colors is a strict involution. On the projective-label sums and differences the Cartan blocks are respectively [[1,2],[2,7]] and [[1,2],[2,3]]. In particular B has determinant −3. Use Hom dimensions with source rows; for the opposite convention the full determinant and all orbit determinants agree.

Choose an ordered basis (l,m) for each chosen line kl⊂V, with l spanning the line. A parameter η consists of the chosen line and a nonzero scalar λ, with λ and −λ identified. For s=1,2 define right modules Mₛ(η), Nₛ(η). Both have one generator Yᵢ at each yᵢ; N additionally has generators Xᵢ at aᵢ. Impose for i=0,1

    Yⱼ tⱼ(l) − Xᵢ bᵢ(l) = λYᵢ qᵢ(m,m).

Omit the X-term for M. For s=1 also impose Yᵢ qᵢ(m,l)=0. These are all defining relations. Right multiples also kill the whole row Yᵢ qᵢ(l,V). In the socle coming from quadratic words on Yᵢ, the two remaining classes are therefore qᵢ(m,l),qᵢ(m,m) for s=2, and only the second for s=1. The modules have dimension vectors (2,2+s) per aᵢ,yᵢ for Mₛ and (3,4+s) for Nₛ. Their exchange interchanges the top generators with the same name. It acts strictly on B and on the endomorphism algebra E of the sum of all four projectives and any selection of these fixed indecomposables. The difference-space Cartan determinant of E is always −1. Repeated isomorphism classes can be removed by Morita equivalence.

## Hom dimensions

For a source and target parameter, let b=1 if their color lines coincide and zero otherwise. Let e=1 if their lines coincide and their scalars agree up to sign, and zero otherwise. The Hom dimensions are

| Source / target | M₁ | M₂ | N₁ | N₂ |
| --- | ---: | ---: | ---: | ---: |
| M₁ | 2+2b+e | 4 | 6+2b | 8 |
| M₂ | 2+2b+e | 4+e | 6+2b | 8 |
| N₁ | 6+2b+e | 8 | 10+2b+e | 12 |
| N₂ | 6+2b+e | 8+e | 10+2b+e | 12+e |

Here are details of the count. A map is given by its images on the top generators. A radical-valued choice for a Yᵢ has 1+s coordinates in Mₛ (one freely surviving middle arrow and s quadratic classes), or 3+s in Nₛ (two private middle arrows and one further crossing, and the quadratic classes). A radical-valued Xᵢ, when required, always has two choices of coordinate at aᵢ. For radical-valued images the only constraint per branch is the degree-two image of the linear part of the source relation. Its rank is one if the target has s=2 or the lines differ, zero otherwise: in the target it is spanned by q(m_target,l_source), since all remaining quadratic products have first argument modulo the target line. The free crossing in the target realizes this rank. All quadratic source relations hold on radical-valued images.

For maps inducing a nonzero map on the top, compare first the surviving linear terms of the relations. Different color lines force all top scalars to vanish. A map M→N has zero top even for the same line, because t(l) still has a nonzero linear part in N. For the other three source/target shapes with the same line, the scalars at the X generators, when both exist, are determined by those at the opposite Y. An X mapping to M has only radical-valued choices. The remaining relations on the two Y top scalars βᵢ are λ_target βⱼ=λ_source βᵢ, by comparing q(m,m): changing a lift of any generator changes only the q(m,l) coordinate. Going from s=1 to s=2 also forces βᵢ=0 by the extra quadratic source relation. In every other allowed case the displayed scalar equations contribute e. They have a diagonal solution on generators when consistent (setting X-images zero when the target is M). This gives the table in every characteristic. In an endomorphism ring the induced scalar on all tops is common; the kernel maps into the radical and is nilpotent. Thus the modules are split indecomposable. The top, dimensions, and same-line scalar test distinguish them up to the stated sign equivalence.

For a source projective the Hom dimensions are the target vertex dimensions. In the other direction they are (2,4) from Mₛ and (2,6) from Nₛ per (aᵢ,yᵢ). Indeed every map to a projective has image in its radical. The radical of the aᵢ-projective is two simple copies at yᵢ. That of the yᵢ-projective is two copies of Tᵢ, with one top at each of aᵢ,yⱼ and the two b- and t-arrows from these tops giving the same basis of its two-dimensional radical at yᵢ. Maps into Tᵢ can send Yᵢ freely to these two socle coordinates. An additional top map is possible from N, with the same scalar on the Xᵢ and Yⱼ tops, and is impossible from M by its t(l) relation. This also proves that in the N construction every primitive tᵢ(v) between projectives factors through a fixed summand, using the maps to Tⱼ and its inclusions in the projective.

## The loop at M₁ and what can remove it

If M₁(η) occurs and N₁(η) does not, there are two independent loops at M₁(η) in the ordinary Gabriel quiver. In this module set hᵢ(Yᵢ)=Yⱼtⱼ(m) and kill the other generator. These choices respect the relations, since q(m,l) is zero. Their images on the top are independent modulo the radical square of the module. All radical self-maps induce zero on top, so every product of two of them sends the module into its radical square. The same holds for factorizations through any unmatching parameter, since maps between the modules in question induce zero on tops in both directions. Through an old projective the only possible images in the a-projective are its b-arrows, which on returning multiply an element already in the radical. Images in the y-projective land in its socle by the Tᵢ computation. Both cases land in the radical square on return.

It remains to check M₂ or N₂ at the matching parameter. A map M₁→M₂ sends Y into the quadratic socle: the coefficient of the free middle crossing would yield the nonzero q(m,l) in the relation at the other vertex. In M₁→N₂ that same observation restricts the image to the private b-arrows and the quadratic socle. Any map from N₂ back to M₁ sends X to a radical element, so again the composite has image in the radical square. This proves independence of the hᵢ in the quiver. The two remaining dimensions of the four-dimensional radical of End(M₁) map into the quadratic socle and factor through the old a-projectives (use the product q(m,m)). Thus there are exactly two loops. The split no-loop theorem excludes finite global dimension. [Igusa, Liu and Paquette, A proof of the strong no loop conjecture](https://arxiv.org/abs/1103.5361).

Over 𝔽₇ take M=M₁(ke₁,1), N=N₂(ke₁,2), P=N₂(ke₂,1), choosing the other coordinate vector as m on each line. The Schur complement of the four old projectives in the full Cartan matrix, in order M,N,P, is

    −3    −4    −4
     4/3   1     0
    −2/3   0     1

Thus det E=(−3)(−1/3)=+1 and its fixed determinant is −1. The exchange on E acts on the actual algebra. After scalar extension to 𝔽₄₉, compose the swap with coefficient Frobenius and take invariants. The resulting 199-dimensional algebra over 𝔽₇ has residue algebra 𝔽₄₉² × 𝔽₇³, five simples, ordinary Cartan determinant −1 and infinite global dimension. Indeed the simple and projective bases extend to the same orbit sums on the split side, and separable field extension preserves finite global dimension in both directions. The simple at the fixed M is responsible already before descent. Over 𝔽₇, quotienting E by the ideal generated by the entire local radical at M gives full and fixed determinants −3 and +3. Quotienting by the vertex M gives +13 and −13. Both quotients therefore remain singular. The local ranks and quotient matrices are in the [QPA calculation](../../../results/cartan-determinant-counterexample/mixed-diamond-generator-loops.md).

## All finite selections of the four module types

Assume every selected M₁(η) has its matching N₁(η). In the Cartan matrix replace its M₁-column by the old M₁-column plus both a-projective columns minus the matching N₁-column. The result has a single one on its own row, and a second one precisely on the matching M₂-row if present. All its other entries vanish by the Hom table; on projective rows this is also the sequence with kernel the two a-projectives, quotienting N₁ by the submodules generated by X₀,X₁ to obtain M₁. If the M₂-row occurs, subtract the M₁-row from it. Now remove the unit M₁-column and its row. These operations work independently at all parameters.

Eliminate the four projectives over ℚ by their nonsingular Cartan matrix. For any source module with outgoing projective counts v and any target with vertex dimensions u, each given as a pair at one branch, the amount subtracted from its Hom entry is

    2 v [[1,2],[2,7]]⁻¹ u.

Use row differences in this formula for any rows already subtracted. Arrange the remaining labels with M₂,N₂ first, followed by N₁. The upper-left block of the remaining Schur complement is integral, since the old projective coordinates of M₂ and N₂ are integral: u=(2,4) or (3,6) is a multiple of (1,2). The lower-left block is zero. Indeed on an N₁-row v=(2,6), so the respective corrections there are 8 and 12, exactly the Hom entries to M₂ and N₂. The final determinant is therefore an integer multiple of the determinant of the algebra with only the original projectives and the selected N₁ modules.

Let there be nᵣ≥1 selected parameters on each of k₀ distinct lines. The Schur complement on just those N₁ modules is
$$
 I+2\sum_r {\bf1}_r {\bf1}_r^t-\tfrac23 {\bf1}{\bf1}^t .
$$
Indeed the subtracted term is 32/3 and the Hom counts are 10+2b+e. The vectors in the sum indicate the parameters on the individual lines. Two applications of the matrix determinant lemma give, after multiplying by the old determinant −3,
$$
 D=\left(\prod_r d_r\right)\left(k_0-3-\sum_r 1/d_r\right),\qquad d_r=1+2n_r .
$$
For zero lines this is −3. For one or two lines its absolute value exceeds one, and for three lines it is the sum in absolute value of three positive pairwise products of integers at least three. For k₀≥5 the second factor is at least k₀−3−k₀/3≥1/3. For four lines any common prime divisor of two dᵣ divides D. Otherwise the four numbers are pairwise coprime odd integers at least three, hence distinct. Their reciprocal sum is at most 1/3+1/5+1/7+1/9<1; the product times the difference from one exceeds one (already (1−1/3−1/5−1/7−1/9)·3⁴>1). Thus D is never an integral unit. This excludes finite global dimension in the matched case as well.

All claims here allow arbitrary finite choices of color lines and nonzero scalar parameters with the chosen basis on each line. For any finite collection of split indecomposables fixed up to isomorphism the difference block stays the same. If its generator endomorphism algebra has finite global dimension, either its full determinant or its fixed determinant is −1. In the second case a genuine descent datum exists after Morita equivalence: replace the generator G by G⊕z*G and interchange the two copies using the order-two twisting functor. The resulting strict algebra involution has the same action on the isomorphism classes of indecomposable projectives. Over a separable quadratic rational function field extension (admitting the involution on its variable), combine this strict exchange with the field involution. On extension of scalars the descended simple and projective bases identify with the orbit sums up to the same positive Schur multiplicities. The descended Cartan determinant is thus −1 and its global dimension is finite. This leaves open the use of fixed indecomposables with different presentations. The [projective and syzygy calculations for B](2026-12-03-070122-syzygies-and-fixed-modules-on-the-four-vertex-return-algebra.md) give specific constraints on such modules.

More generally every fixed indecomposable B-module is ungradable for ordinary path length. The vertex bipartition is exchanged by the involution, and both the bipartition and degree parity change across every arrow. Their sum defines a direct-summand decomposition on a graded module. A graded lift of an indecomposable therefore has just one of the two parities. If its underlying module is fixed, an isomorphism to its translate has an invertible homogeneous component: compose each component with the inverse of the ungraded isomorphism and use locality of the endomorphism ring. Applying the involution twice would identify the graded module with a shift by twice the degree of that component, so finite support makes its degree zero. This contradicts the change of bipartition. In particular path-graded indecomposable summands cannot supply a fixed-only resolution of this generator.
