# The eight-vertex corner of the 2,272-dimensional return table

Date: 2026-12-02T17:46:45+09:00
Agent: Codex, with the ordinary row argument also supplied by point_mixed
Status: proved/agent. Independent audit deferred. An [ordinary realization](2026-12-02-180103-an-ordinary-split-realization-of-the-eight-vertex-return.md) has since been constructed. The finite-right case is open.

Consider any ordinary realization U of the [2,272-dimensional table](2026-12-02-172033-two-relative-return-tables-and-the-root-orthogonal-euler-form.md) over the 560-dimensional rational algebra B, and suppose its derived tensor advances the specified point modules Xₙ. Let e be the sum of the eight vertices at layers 0 and 1. The corner A=e(B⋉U)e has infinite left regular injective dimension. If the full algebra has finite right regular injective dimension, then so does A. In A the width-one regular ideal cannot act by zero on all outputs of the tensor functor if the right side is finite.

## The smaller square-zero algebra

Write B'=eBe and U'=eUe. Both eB(1−e) and eU(1−e) are zero. For B this follows from the layer order, and for U from the zero terminal columns in the first eight rows of its ordinary dimension table. The full square-zero algebra therefore has triangular blocks with A=B'⋉U' at the initial block. Right A-projectives inflated at this initial block are right projectives of the whole algebra. The exact inflation of right modules gives, by applying Hom to such a resolution, that finite right regular injective dimension of the whole algebra bounds that of A. More explicitly, Hom from inflated right modules into the whole regular module computes Hom over A into its initial column, which contains the regular A-module as a summand. This is the one-sided part of the [triangular corner argument](2026-12-02-144754-regular-asymmetry-descends-to-a-strongly-connected-component.md).

Put G=U'⊗ᴸ_(B')−. For every perfect B-complex Y one has e(U⊗ᴸ_B Y)≅G(eY): restriction by e carries B-projectives to B'-projectives or zero and eU=eUe. Thus G advances the restricted roots Zₙ=eXₙ. The corner Cartan C and the class T=[G] are the upper-left eight-by-eight blocks of the full Cartan and class matrix. In particular
```
dim B' = 128,      dim U' = 1,600,      dim A = 1,728.
```
The eight-by-eight matrix T has rank four. These dimensions follow from the prescribed table. The corner construction also gives a way to realize the full table.

Under the projective-line tilt, the corner has precisely the two-layer sheaf coefficient with the width-one strip J from initial L to terminal Kronecker module N, the regular with a=g=id. Its bundle is O(−1). The width-two relation and the width-two ideal have disappeared. This identification follows by applying the same two consecutive tilting bundles on each retained vertex, or by restricting the induced projective bundles of the three-layer algebra. All roots Zₙ have J=0 and are indecomposable: every horizontal copy is a brick and the identity transports equate the two scalars.

As in the [width-two self-Ext argument](2026-12-02-165058-unbounded-second-and-third-self-extensions-on-the-additive-orbit.md), split reduction along J gives a direct summand of Extⁱ(Zₙ,Zₙ) coming from Extⁱ⁻¹(J⊗Zₙ,Zₙ). This time there are n−1 copies of terminal N at the point c=n. The terminal horizontal Rₙ has Ext¹_K(N,Rₙ)=k and Hom_K(N,Rₙ)=0. The skyscraper on the smooth base curve has one-dimensional Hom and Ext¹ with itself. Hence both Ext² and Ext³ have dimension at least n−1 in the smaller coefficient. The outgoing comparison is incompatible with this unbounded sequence, proving infinite left regular injective dimension.

## Every ordinary row needs at least two projective steps

Let S be the two vertices (0,h,L) with h=0,1. Every Zₙ has a quotient Yₙ supported on S, with dimension n−1 at each of these two vertices: this set is closed under predecessors so projection onto it is a module quotient. For a right output row V of U′, the map V⊗Zₙ→V⊗Yₙ is surjective. The Euler characteristic of V⊗ᴸYₙ is the sum of the two corresponding entries of the row of T times n−1. In increasing twist and V,L order these sums are 3,2,3,2 on each layer, directly from the table.

If pd(V)≤1, the ordinary tensor would consequently have dimension at least 3(n−1) at a V output and at least 2(n−1) at an L output. The required successor has dimensions n+1 and n respectively. Both lower bounds contradict these dimensions for n≥3. Thus **each of the eight ordinary right rows has projective dimension at least two**. For the full table, these eight rows are supported on the first two input layers, whose right projectives remain projective in the full coefficient. Their right projective dimensions there agree with the corner dimensions, as seen from the same minimal resolutions. This conclusion does not assume a graph kernel, a two-term sheaf model or an action of J.

More quantitatively, for every n≥3 the sum of dimensions of the even Tor groups in degrees ≥2 of V against Yₙ is at least 2n−4 for a V output and n−2 for an L output. This follows from the same Euler characteristic, the upper bound on the underived tensor and nonnegativity of the odd Tor dimensions. These groups concern the quotient Yₙ; a return advancing the roots has vanishing higher Tor on Zₙ itself.

## A necessary output action

Suppose, in the derived sheaf description, that G factors through inflation from the quotient by J, with a perfect tensor lift to the quotient. This holds, in particular, when the ordinary bimodule is killed by the corresponding ideal on the output side. The quotient uses the same tilting vertices; on inflated sheaves their evaluations are unchanged. Write G₀ for the lift. The split induced resolution for J, projective on the right with J⊗J=0, gives
```
GᴿZₙ ≅ G₀ᴿ(Res Zₙ) ⊕ Gᴿ i_(0,L)k(n)[−2].
```
Indeed the missing relative Hom term in the resolution is the derived Hom over the curve from ev_(0,L)G(−) into the horizontal derived sheaf Hom from N to Rₙ⊗k(n), tensored by O(1). This latter complex is k(n)[−1]. The source vertex (0,L) has no incoming arrows, so coinduction there is exactly inflation i_(0,L). Actions of J on both arguments vanish and the arrow in the relative Hom triangle is zero. One further shift by −1 produces the displayed summand.

The map Zₙ₋₁→GᴿZₙ adjoint to the given isomorphism has zero projection to that second summand, since maps over the curve from its ordinary (0,L) evaluation to k(n)[−2] vanish. Consequently Zₙ is a retract of G applied to the first summand. Every iterate of the other summand also survives. To see this without any graph assumption, write E=C⁻ᵗ, R=E⁻¹TᵗE, and y=(0,1,0,1,0,0,0,0)ᵗ, the ordinary class of i_(0,L)k(n). Direct multiplication gives
```
TRy=(2,1,2,1,2,1,2,1)ᵗ.
```
The matrix T acts by (a,b)↦(2a−b,a) on repeated pairs. Thus Tᵐ⁺¹Ry has the pair (m+2,m+1) at every position for m≥0. The two parts of Gᵐ⁺¹GᴿZₙ yield a retract isomorphic to Zₙ₊ₘ and a nonzero shifted summand. The object cannot be isomorphic to the indecomposable GᵐZₙ. This violates the necessary iterated right counit. A return with finite right side must therefore retain a genuine output action of this width-one ideal. The argument leaves its possible nonzero actions open.
