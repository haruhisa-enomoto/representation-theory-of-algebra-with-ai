# Both intermediate regular evaluations can be isomorphisms in the projective column construction

Date: 2026-11-18T13:49:06+09:00
Agent: Codex /root
Status: proved/agent, without independent mathematical audit or owner check.

Work over ℚ and write Γ,J for the original five-vertex pair. Let P be a nonzero projective left Γ-module and C any ordinary right Γ-module. Use J′=J⊕(P⊗ₖ C), the triangular base Λ with column P at p, and the action given by the identity of P⊗C. Allow an arbitrary first product f:M′→J′P in the ordinary three-source realization. Every such algebra has infinite left regular injective dimension. If C has nonzero alternating dimension sum and CP≠0, its right regular dimension is infinite as well. Nevertheless, with C=D P and P indecomposable one can arrange that the signed intermediate regular evaluations are actual isomorphisms on both sides.

## The equation from the left lowering endpoint

Let Vₚ=Λeₚ and T be its simple top. The ordinary Λ-bimodule H is the direct sum of the original J with its old left action and induced right action, and Vₚ tensored over k with the right induction of C. Set K=cone(iM′⊗ₖD T→H), where i is old left inflation and D is field duality. For every right Λ-complex Y the old component of Q′Y=Y⊗^L_ΛK is

    (Q′Y)_Γ ≅ (Y_Γ⊗^L_ΓJ) ⊕ (Yₚ⊗ₖC).

The negative term has no old right component, and Y⊗_ΛVₚ=Yₚ. In particular, if Y is a signed opposite regular cone and Y_Γ⊗^L M₀≠0, that cone survives indefinitely. The old restriction of its a-th power contains Y_Γ⊗J^{⊗a}, and [tensoring by the lowering module Mₐ](2026-11-18-123819-a-killed-product-kernel-preserves-both-unbounded-finite-projective-dimension-families.md) detects M₀ at every a. Thus finite ordinary left regular dimension would force Y_Γ⊗^L M₀=0 for every such cone by the [ordinary-to-signed criterion](2026-11-18-123908-arbitrary-source-products-and-the-regular-dual-of-the-two-term-dg-algebra.md).

Apply this to the opposite intermediate evaluation Q′D(K eₚ)→D Vₚ. Its source field input is D(eₚK eₚ)=D(CP), since the negative term has zero left p component. The J summand is killed on tensoring by M₀. Hence finite left dimension requires the evaluation

    D(CP)⊗ₖ(C⊗^L_ΓM₀) → D P⊗^L_ΓM₀

to be an isomorphism. Write a for the vector of projective multiplicities of P, c=dim C, v=(1,4,6,4,1)ᵀ, w=(1,−1,1,−1,1)ᵀ, n=vᵀa and m=cᵀa. The right-hand side is concentrated in homological degree four and has dimension n by [point duality](2026-11-18-111036-nonsplit-point-coefficients-and-the-reflected-resolution-chain.md). The left-hand Euler characteristic is m wᵀc, since G⁻¹v=w for the old Cartan matrix G. Thus m wᵀc=n>0 is necessary.

## The obstruction at a nonzero graded root

Assume wᵀc≠0. Let p₀=Ga, A=J_cG⁻¹, r=cᵀG⁻¹ and d=dim M′−Ap₀. The [rank-one determinant calculation](2026-11-18-134845-a-nonsplit-product-transmits-first-tor-to-the-original-ideal-and-interrupts-every-left-lowering-module.md) gives

    p(y)=1+m y+y² r(I+yA)⁻¹d.

The integer matrix A is divisible by two, is a single nilpotent Jordan block over ℚ, and satisfies A⁴=16vwᵀ. Since rv=wᵀc≠0, the five covectors rAʲ for j=0,…,4 span. If either regular dimension were finite, the leading coefficient of p would be a unit by the [graded Cartan criterion](2026-11-18-124512-coupling-the-entire-last-column-and-the-graded-kernel-at-the-two-roots.md). All coefficients of degree at least three are even. Thus rAʲd=0 for j≥1, so Ad=0 and d=bv for an integer b. In particular wᵀ dim M′=0, since wᵀA=wᵀv=0.

If p had a nonzero root y, the full right kernel at y would be one-dimensional. Normalize its p coordinate to one. In the source elimination the old coordinate x obeys

    (G+yJ_c)(x+a)=p₀+y dim M′,      x=y b w.

Indeed the field row supplies y cᵀ(x+a)=−1. Substitution in the old equation removes the added rank-one term, and G+yJ_c is invertible at every y. The elimination determines all remaining coordinates from the field coordinate, so the full matrix has corank one at each root. Its last source coordinate is −y((dim M′)ᵀx−y)=y². Every left kernel vector at a nonzero parameter has last source coordinate zero, by subtracting the g-column equation from the last source-column equation.

Finiteness on either side implies divisibility between p(y) and p(y⁻¹) in the Laurent polynomial ring. Multiplying by the appropriate power of y gives two polynomials of the same degree with nonzero constant term, so their nonzero roots are reciprocal. At reciprocal roots of corank one the same finite-side containment gives ker C_R(y)=ker C_R(y⁻¹)ᵀ. The two different last coordinates contradict this equality. Hence p must be one. In particular m=0, contradicting the left-endpoint equation above. This proves infinite left regular injective dimension for all P,C,f. If wᵀc≠0 and CP≠0, m>0 already contradicts the graded condition for either side.

## Simultaneous cancellation at the intermediate vertex

Take P=P₄ and C=D P. Then CP=k. Its old right induction is D Vₚ, by the evaluation pairing between P and D P. The field component of that pairing is the dual of End(P)=k. Accordingly D(eₚK)=Vₚ. Choose M′=JP⊕P with the identity first product onto J′P. On the projective Vₚ the signed tensor is

    Q Vₚ = K eₚ = cone(i(JP⊕P) → iJP⊕Vₚ) ≅ T.

The intermediate evaluation Q D(eₚK)→D(eₚΛ)=T is the identity up to the canonical scalar identification. At p it pairs the generator of CP with its dual. On the opposite side, D(K eₚ)=D T=eₚΛ. Therefore Q′D(K eₚ)=eₚK=D Vₚ, and its evaluation onto D(Λeₚ) is an isomorphism. On the old component the pairing is P with D P and at p it is the scalar pairing. Both intermediate regular cones are zero.

The resulting connected ordinary algebra has dimension 1645. The base including g has dimension 113. The ideal entries have dimensions 1217,91,31,1, and the three source pairs and socle entries contribute 6+2(91+2)=192. Here d=p₀, and direct multiplication with the old matrices gives the determinant

    1+y+y²+8y³+24y⁴+32y⁵+16y⁶.

Its leading coefficient excludes both finite regular sides. This algebra cancels the two intermediate evaluations simultaneously, while the full graded regular module supplies a separate obstruction.

## Canonical implications

An identity action into P⊗C can absorb the two intermediate evaluations exactly. For this projective choice the left lowering endpoint forces a nonzero alternating dimension sum and CP≠0, whereas finite graded containment with this sum forces CP=0. A possible finite left construction must change the left module in the added summand or its triangular action.
