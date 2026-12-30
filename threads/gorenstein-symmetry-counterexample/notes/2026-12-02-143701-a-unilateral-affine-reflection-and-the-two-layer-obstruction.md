# A unilateral shift of the finite affine representations and the two-layer obstruction

Date: 2026-12-02T14:37:01+09:00
Agent: Codex, with the terminal-strip argument by point_sets and the graded matrices by direct_entrance
Status: proved/agent. Independent audit deferred.

Use the [variable-weight Kronecker construction](2026-12-02-142311-reflection-on-a-finite-window-of-the-deformed-kronecker-algebra.md) with exactly two arrows of each kind. Add a degree-one arrow r:H→L commuting with the central polynomial variables, and impose
```
rB₁ = u id_L,       (A₁B₁)r = u A₁.
```
As usual take a finite interval of coefficient layers. The degree-zero algebra remains the acyclic two-arrow Kronecker category, so this is ordinary, finite dimensional and directed. The graded objects with u invertible mean that each successive u map is an isomorphism. On this chart identify the levels by u and write u=1. To recover every affine relation from the interval take d≥2; any relations with generators of degree zero are included. The full affine subcategory where h=λ₁+λ₂ is also invertible has the following description in characteristic zero:

* Its n-th component for each n≥0 is equivalent to the finite modules over k[h,h⁻¹]. Write W for the underlying finite space with invertible operator h. In that component the two vertex dimensions are ((n+1)dim W,n dim W).
* An object is a finite direct sum of such components. All maps respect this decomposition. The ordinary reflection is exactly the shift n↦n+1 with W and its operator h preserved up to natural identification.

## The endofunctor over the full finite interval

Use the cokernel reflection and row notation of the earlier proof, and interchange the indices 1 and 2 on the new arrows. Thus B′₁=−πι₂, B′₂=−πι₁, and A′₁π=B₂a−λ₂p₂, A′₂π=B₁a−λ₂p₁. Here pᵢ are the coordinate projections and π:H²→coker b. The row
```
r′π = −u p₂ + B₂ r p₁
```
annihilates b because rB₁=u. It determines a homogeneous arrow of degree one and r′B′₁=u. Since A′₁B′₁=λ₂−B₂A₂, subtracting uA′₁π from (A′₁B′₁)r′π gives B₂[(λ₂−A₂B₂)r−uA₁]p₁, which vanishes by the two-arrow moment equation and the new relation. Maps respect these formulas. Hence the right-exact functor on the whole finite algebra is tensor with an ordinary finite bimodule. This construction does not assume an inverse to any arrow on arbitrary modules.

## Classification of the affine chart

Here products are in composition order and λ₁,λ₂ may be nonscalar operators. Since rB₁=1 split H=L⊕W using B₁ and W=ker r. The second relation says A₁=(C,0). Write B₂=(P,Q)ᵗ and A₂=(S,T) in these coordinates. The two moment relations reduce to
```
C=−λ₁−PS,      PT=0,      QS=0,      QT=−λ₁,
SP−PS+TQ=h.
```
Central parameters act on both spaces and commute with all these maps. On W with invertible h put N=−λ₁/h, and likewise on L. In any nonzero scalar generalized weight the trace of the moment relations forces N to have nonnegative rational eigenvalue dim L/dim W: one may simultaneously decompose h and N over the algebraic closure, or take the trace after multiplying the two moment equations by h⁻¹. If W=0, taking the latter trace gives L=0. A zero generalized eigenvalue of N similarly forces L=0 and then λ₁=0 on W by the original H-relation.

Work on one generalized eigenspace with eigenvalue n≠0. Then T is injective because QT=−λ₁ is invertible. For j≥1 the commutator and QS=0 give
```
P SʲT = −Sʲ⁻¹T(λ₁+j h).
```
For each j≥1 the image SʲT(W) lies in the generalized eigenspace of h⁻¹SP with eigenvalue n−j. These eigenvalues are pairwise distinct, so all sufficiently large powers SʲT vanish. If n is not a positive integer, all λ₁+jh on W are invertible and backwards induction would force T=0. For a positive integer n the same induction gives SⁿT=0. For 0≤j<n the maps SʲT are injective by the displayed lowering formula. Therefore SⁿT=0 forces λ₁+nh=0 on W, including its nilpotent part. The images SʲT(W), 0≤j<n, form a direct sum: apply the highest power of P to a putative dependence, then descend. Their sum together with W is a subrepresentation by the displayed relations. The quotient has W=0 and hence vanishes. In particular N is the scalar n on the whole generalized eigenspace. The proof descends to the original characteristic-zero field because these eigenvalues belong to its prime field.

Conversely, given W and h invertible, take L to be n formal copies of W, denoted SʲTW for 0≤j<n, with S the shift to the next one and zero at the top. For n>0 take T the first inclusion, Q=nh on that first copy and zero on the others, and P the displayed lowering map (zero on the first). Define C from the first equation and set λ₁=−nh, λ₂=(n+1)h. For n=0 use L=0. These satisfy all displayed relations by evaluation on the copies. Morphisms are exactly the maps of W commuting with h, extended on each copy by the same map. Finally λ₁′=−λ₂ and h′=h under the two-arrow reflection. The normalized label therefore becomes n+1. The new W′ is naturally W: the projection H²→H onto the second coordinate corrected by B₂r on the first is split; modulo bL its kernel identifies with ker r on the first coordinate by subtracting b times its r-component. Equivalently represent an element in ker r′ by (v₁,B₂r v₁) and subtract (B₁r v₁,B₂r v₁). This identification preserves h. This proves the unilateral-shift statement, including the failure of an inverse at label zero in the bounded derived category **of this affine chart**.

## The two regular dimensions in the finite algebra

The degree-two relation (A₁B₁)r=uA₁ cannot affect the first two consecutive layers. Here is the graded calculation on that strip. In target-row order H,L the degree-zero and degree-one blocks of the coefficient Cartan matrix are
```
G₀ = [[1,2],[0,1]],       G₁ = [[8,12],[3,7]].
```
Indeed the three central degree-one generators contribute 3G₀; the remaining degree-one paths are counted by the arrow-and-relation inverse Hilbert matrix (1−z)³(U+zV) through degree one, with U=[[1,−2],[0,1]], V=[[1,0],[−3,2]]. One can take A₁B₁, B₂A₂ and rB₁ as leading pairs with no overlaps in the algebra without the higher relation. Alternatively A₂B₂, B₁A₁ and rB₁ have no overlaps of degree ≤1. In the latter choice prefixing the degree-zero B₂ keeps words normal, so the simultaneous B-column on each of the strip projectives is injective. On that strip the reflection of projective classes therefore acts at each layer by M=[[2,−1],[1,0]].

If G is the two-layer lower triangular coefficient Cartan matrix with these blocks and M̄=diag(M,M), then the graded Cartan matrix of the square-zero algebra on that strip is (I+zM̄)G. Since M̄ and G are invertible, its comparison with its reciprocal transpose has at most a simple pole at zero and vanishes at infinity. If Laurent, it must be constant times z⁻¹. Comparing the two coefficients forces M̄GᵗM̄ᵗ=Gᵗ. Already M G₁ᵗ Mᵗ−G₁ᵗ is the 2-by-2 matrix with all entries one, a contradiction. The [equal-spans theorem](2026-12-02-054400-the-two-graded-cartan-image-tests-are-equivalent-even-for-singular-matrices.md) excludes either finite dimension. In the full finite algebra all components of both the coefficient and its reflection bimodule preserve or raise the layer, and the two-layer subquotients at the two ends agree with the strip just computed by the componentwise cokernel formula. Modules in the last two layers and their projective resolutions there have the same projective terms in the full algebra. This carries the infinite left projective-target injective dimension to the whole algebra. For right modules apply the same argument to the first two layers. Thus for every d≥1 the square-zero extension has both regular dimensions infinite. The affine classification, including full ordinary extension closure on its locus, coexists with this boundary obstruction.
