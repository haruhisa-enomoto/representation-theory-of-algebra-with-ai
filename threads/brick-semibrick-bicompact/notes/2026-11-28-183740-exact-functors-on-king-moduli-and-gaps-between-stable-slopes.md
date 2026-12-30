# Exact functors on King moduli and gaps between stable slopes

Date: 2026-11-28T18:37:40+09:00
Agent: Codex
Status: proved/agent

Work with reduced varieties over ℂ and finite modules over basic finite-dimensional algebras. Use the sign in which submodules of a semistable of weight zero have nonpositive weight.

## The map on the locus where the image is semistable

Let Φ:mod B→mod A be an exact ℂ-linear functor, α a dimension vector for B, β=Φ₍*₎α, and θ an integral weight on A with θ(β)=0. Write θ′=θ∘Φ₍*₎. In the King moduli space X=M_B(α,θ′) there is an open set X₀ consisting of the S-equivalence classes whose images under Φ are θ-semistable. This property is constant on each source S-equivalence class, and taking images gives an affine morphism X₀→M_A(β,θ). If every θ′-semistable representation of vector α has semistable image, the morphism on X is finite.

Indeed Φ is tensor with the A–B bimodule Φ(B), projective as a right B-module. This follows from a finite free presentation of each module, right exactness, and exactness of the resulting tensor functor. Choose projective decompositions of the right B-modules at its A-vertices. The spaces of the image representation are then fixed direct sums of B-vertex spaces. Its arrow matrices depend polynomially on the input, since homomorphisms between right projectives are given by elements of B. This gives a map on representation varieties equivariant for the block homomorphism of base-change groups. Its pullback sends target semi-invariants of degree n and weight θ to source semi-invariants of degree n and weight θ′: the determinant character transforms by the same multiplicity matrix as the dimension vector.

The nonvanishing of at least one positive-degree pullback section defines X₀ and is equivalent to semistability of the image. The sections give the morphism on this open by King's Proj construction. The inverse image of each standard affine open D₊(f) is the standard affine open D₊(Φ*f), including when empty. Affineness follows. If X₀=X it is also proper, hence finite. [King, §§2, 4–5](https://www.math.uni-bielefeld.de/~sek/sem/stability/king.pdf).

For an integral projective subvariety V⊂X meeting X₀, let h be the dimension of the closure of its image from V∩X₀. If all of V passes, h=dim V. If some points fail, every irreducible component of V∖X₀ has codimension at most h+1 in V. Indeed choose a sufficiently divisible very ample target degree and h+1 hyperplanes with empty common intersection on the image closure. Their pullback sections cut out exactly V∖X₀ as a set, giving the bound by the principal ideal theorem. When the image of V∩X₀ is a point, this is the zero set of a single nonzero section of an ample line bundle on V. In particular a positive-dimensional V then meets the failure locus in an effective ample divisor. This applies to every such V for E-finite A.

For the family 0→U→Zξ→D→0, a covered integral weight with θ(D)=−θ(U)=δ>0 gives an explicit equation for that divisor when some nonzero class passes. Take a two-term presilting P of class θ and put Hⁱ(X)=Hom(P,X[i]) in the derived category. A module of weight zero is semistable exactly when both H⁰ and H¹ vanish. Since a middle passes, H⁰(U)=H¹(D)=0 and dim H⁰(D)=dim H¹(U)=δ. The long exact sequence for any class shows that its middle passes exactly when

    det(H⁰(D) → H¹(U),  h ↦ ξh) ≠ 0.

This homogeneous determinant has degree δ. For matrices of extension classes the connecting map is the sum of the corresponding tensor products. In particular at a covered weight a projective extension space of positive dimension cannot consist entirely of semistable middles. [The presilting perpendicular and the single determinant test](2026-11-22-122424-doubling-modules-and-toric-quotients-of-module-varieties.md#one-determinant-one-polystable-module).

## Several stable modules at the two ends of a gap

Fix a real slope μ=η/ℓ with ordinary length denominator. Suppose no stable module of length at most N has slope strictly between a and b. Choose distinct μ-stable Uᵢ at a and distinct μ-stable Dⱼ at b>a. Form a bipartite quiver with arrows j→i labelled by any linearly independent classes in Ext¹(Dⱼ,Uᵢ) for each pair. Its representation Z of sink dimensions rᵢ and source dimensions sⱼ gives an extension ΦZ of ⊕Dⱼ⊗Vⱼ by ⊕Uᵢ⊗Wᵢ using the matrices on the corresponding arrows as coefficients. This is an exact functor. Put

    R=Σ rᵢℓ(Uᵢ),       S=Σ sⱼℓ(Dⱼ),       c=(aR+bS)/(R+S).

Suppose 0<R,S≤N. For this dimension vector Φ preserves and reflects semistability and stability for η−cℓ and its pullback. The induced map of semistable moduli is finite. It suffices more generally to exclude stable slopes in (a,c] through length R and in [c,b) through length S.

To prove this, consider Y⊂ΦZ whose Harder–Narasimhan slopes are at least c, with quotient of slopes at most c. The image of the bottom ⊕Uᵢ⊗Wᵢ in this quotient has every slope in [a,c] and length at most R. Indeed it is both a quotient of an object semistable at a and a submodule of the indicated quotient. Thus it is zero or semistable at a. In the abelian category of a-semistables it is a quotient of a semisimple object, so the kernel is ⊕Uᵢ⊗Wᵢ′ for scalar subspaces Wᵢ′. Dually the image of Y in the top has slopes in [c,b], length at most S, and is a direct sum ⊕Dⱼ⊗Vⱼ′ inside the top. Passing to these top subspaces and quotienting by the bottom subspaces splits the class, with unique splitting since Hom(Dⱼ,Uᵢ)=0. Independence within each Ext¹ space says exactly that the Vⱼ′ and Wᵢ′ form a subrepresentation realizing Y.

Apply this to the positive-slope torsion radical relative to c to prove preservation of semistability. Apply it to subobjects of the same slope in a semistable middle to prove preservation of stability. Both properties reflect because Φ is exact and nonzero on each simple. This is the subobject argument for [two opposite bricks](2026-11-28-182519-stability-of-kronecker-extensions-across-a-torsion-cut.md), with the bounded slope gap supplying the hypotheses on sums. For real weights choose a rational weight with the same signs, including zeros, on all subvectors of the fixed output vector. The corresponding relatively open rational face contains such a point. Clearing denominators gives the same two moduli problems in this vector. The first theorem gives finiteness.

**Cycles.** In an E-finite algebra take adjacent distinct stable slopes through length N. Suppose the bipartite extension quiver between their endpoint bricks contains an alternating cycle with m distinct sources and m distinct sinks. Two parallel arrows count as m=1. If the source bricks on the cycle all have length d and its sink bricks all have length u, then

    m max(u,d) > N.

Indeed retain just the arrows of the cycle, and take dimension one at its vertices. The induced weight is a positive multiple of the weight +1 at sources and −1 at sinks. A representation with every arrow nonzero is stable. For a nonempty proper set of sources in a connected cycle, its neighbors strictly outnumber it. Taking all sources forces all sinks, and pure sink subobjects have negative weight. For a double edge the single source already forces the sink. The nonzero-arrow locus modulo base change has dimension one, since the stabilizer consists of the common scalars and the numbers of vertices and arrows agree. If m max(u,d)≤N, the slope-gap theorem maps the projective moduli finitely to A-moduli, contradicting E-finiteness. The same application works with unequal lengths whenever the induced thin representation on the cycle is stable, by the corresponding weighted neighbor inequalities.

## Why unbounded extension dimensions need not approach a useful weight

For the ordinary two-arrow Kronecker quiver take the sink simple U and the preprojective D=Pₙ of dimension (n,n+1), n≥3. Then dim Ext¹(D,U)=n−1, but none of these pairs admits balanced opposite weights, even with weak inequalities on the proper submodules of D.

Indeed present D by the two multiplications by x,y from homogeneous binary forms of degree n−1 to degree n. For a subspace of source dimension h>0 its images span at least h+1 dimensions. In a basis with distinct leading monomials, their exponents and their translates by one have union of size at least h+1. Taking the first n−1 consecutive monomials realizes the proper submodule of vector (n−1,n). A proper submodule with nonzero source must have h≤n−1. Normalize the sink weight to −1 and denote the source weight by t. Then D has positive weight and all proper nonzero submodules have negative weight exactly for

    1+1/n < t < 1+1/(n−1).

The upper endpoint is allowed for the weak submodule condition. The hereditary Euler formula gives dim Ext¹(D,U)=n−1, since Hom(D,U)=0. Consequently the supremum of θ(D)/(−θ(U)) is 1/(n−1), the reciprocal of the extension dimension. At every strict admissible weight the induced (n−1)-arrow quiver has no nonzero semistable representation at all. At positive source and sink dimensions s,r the required ratio r/s would be smaller than 1/(n−1), forcing the arrows to have a nonzero common kernel, a destabilizing source subrepresentation. Thus in this E-infinite algebra the fixed-simple, unbounded-extension sequence still fails the numerical test at every stage. Its two ordinary simples do pass the test.

## Canonical implications

Positive-dimensional subvarieties of a source King moduli space detect E-infinitude as soon as semistability is preserved on the entire subvariety for the pulled-back weight. Across a finite gap in stable slopes this applies to a bipartite extension quiver, even when its endpoints have self-extensions and maps in the reverse direction. The cycle bound restricts the multiplicities and incidence of extensions at both ends of the gap.
