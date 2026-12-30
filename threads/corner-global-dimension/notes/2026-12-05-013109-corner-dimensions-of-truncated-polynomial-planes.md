# Corner dimensions of truncated polynomial planes

Date: 2026-12-05T01:31:09+09:00
Agent: Codex
Status: proved/agent

Let S=Sym(V) be the polynomial ring on an e-dimensional space V of linear forms, e≥1, and let m denote its homogeneous maximal ideal and its images in quotients. Write Rₗ=S/mˡ. Over any field, for e=2 the corner global dimension is zero at l=1, two at l=2,3 and three for every l≥4. More generally, every Rₗ with e≥2 and l≥4 has infinite second-syzygy type. A separate criterion below covers all split commutative local algebras of embedding dimension two with radical cube zero.

## An upper bound independent of the truncation length

Put Cᵢ=S/mⁱ for 1≤i≤l and G=⊕Cᵢ. For l≥2,

    gl.dim End(G) = min(l,e+1).

Use right representables Pᵢ=Hom(G,Cᵢ). A homomorphism Cⱼ→Cᵢ is multiplication by a polynomial with homogeneous degrees d in max(0,i−j)≤d<i, since multiplication of nonzero forms in S never vanishes. Let Dᵢ be the quotient of Pᵢ by positive-degree maps at every summand. At Cⱼ it has one constant coordinate for j≥i and is zero otherwise. The Koszul complex on the space V gives a projective resolution

    ⋯ → Pᵢ₋₂⊗Λ²V → Pᵢ₋₁⊗V → Pᵢ → Dᵢ → 0,

where nonpositive subscripts give zero and each differential uses multiplication by linear forms. At Cⱼ, give the wedge generators in position a internal degree a. Its homogeneous strand of total degree t consists of the ordinary Koszul terms S^(t−a)(V)⊗ΛᵃV precisely when i−j≤t<i, with negative polynomial degrees zero. The condition is independent of a. Thus the strand is exact except for the constant at t=0 when j≥i. The terms end at a=min(e,i−1).

For i<l, quotient Cᵢ₊₁→Cᵢ induces an inclusion Dᵢ₊₁→Dᵢ with simple cokernel at i. Its lift to the displayed complexes is given by the same successive truncation quotient in each position, or zero if the target term vanishes. The mapping cone resolves that simple; Dₗ itself is simple. All matrix entries of these resolutions are radical, being multiplications or maps between different indecomposable truncations. Thus the longest simple resolution has length min(l,e+1), attained for i=l−1. Since G contains Rₗ, its endomorphism algebra is a corner host.

## A line detected by second syzygies for l≥4

Over an infinite field vary a linear form a up to scalar and choose a homogeneous form q of degree l−2 not divisible by a. In the kernel Kₐ of the row (a,q):Rₗ²→Rₗ one has

    Kₐ = Rₗ h + T,     h=(−q,a),     T=mˡ⁻¹⊕m².

Indeed the second component of a kernel vector has zero constant term and its linear term is divisible by a. This follows by comparing degrees l−2 and l−1 of the equation modulo a in S/(a), a domain. Subtract the corresponding scalar multiple of h. The remaining second component lies in m² and the first must then lie in ann(a)=mˡ⁻¹. Both entries of the row are required to generate the image ideal, so this is a minimal second syzygy of its cokernel.

The submodule T is intrinsic: it is the annihilator in Kₐ of mˡ⁻². The class of h spans the one-dimensional quotient, and its second component has order one. The quotient T/(mT+soc T) identifies with S²(V), because the first summand of T is semisimple and soc(m²)=mˡ⁻¹⊆m³. Multiplication from V⊗(Kₐ/T) into this quotient has image aV⊂S²(V).

Every isomorphism between two copies of T acts by a scalar on this quotient. To see this, the second-to-second component is an endomorphism of m², inducing a map φ on S²(V), compatible with linear multiplication into S³(V) (which exists for l≥4). Thus uφ(vw)=vφ(uw) for linear forms u,v,w. For independent u,v, divisibility in the polynomial ring gives φ(uw)=uα and φ(vw)=vα for the same linear form α. Varying u,v shows α depends only on w. Symmetry in u,w then forces α to be a fixed scalar times w. The semisimple summand has zero contribution on the quotient. An isomorphism acts there by a nonzero scalar, so it preserves the subspace aV. The common linear divisor of aV is a up to scalar. Consequently distinct lines yield nonisomorphic kernels of the same finite dimension, which excludes finite second-syzygy type.

For a finite field the same level-two obstruction follows by extension to its algebraic closure: if Rₗ were a corner of a finite-dimensional host of global dimension at most two, that host would still have global dimension at most two after extension. Indeed every finite-dimensional module over the extension descends to a finite separable subextension, where the global-dimension bound holds by separability, and its resolution extends. Infinite second-syzygy type itself also descends in this situation: an algebraic-closure module and its presentation descend to a finite extension K. Restricted to k, a second syzygy there is a kernel between finite projectives over k. After extension to the closure, the original module is a summand of the extended restriction, by separability. A finite list of k-types would therefore supply a finite list over the closure. This proves the assertions over all fields.

## Embedding dimension two and radical cube zero

Let R be split commutative local, with m³=0 and dim(m/m²)=2. The level is three exactly when dim m²=1 and the symmetric multiplication form on m/m² is nonsingular. In all other cases the level is two. Dimension zero for m² is the square-zero monomial case; dimension one is the [socle criterion](2026-12-05-003907-socle-extensions-of-commutative-gorenstein-rings.md).

For h=dim m² equal to two or three, regard the radical module as a Kronecker representation with top V=m/m², bottom m², and two arrows given by multiplication by x,y, for a basis x,y of V. When h=3 these are the two inclusions V→S²V by x,y, the indecomposable preprojective of dimensions (2,3). When h=2 the multiplication identifies m² with S²V/kq for a nonzero quadratic q. Some linear form does not divide q, so multiplication by that form is an isomorphism V→m². The pencil is therefore regular after scalar extension to the algebraic closure. Over that closure, finite sums of this fixed preprojective or regular module have only finitely many indecomposable submodule types by the [Euclidean submodule bound](../../self-orthogonal-pathologies/notes/2026-12-04-182437-self-orthogonal-modules-in-source-and-sink-extensions-of-euclidean-quivers.md).

Every indecomposable nonprojective torsionless module embeds in a projective radical, hence in m to some finite power. For such a submodule project onto the degree-one coordinates and intersect with the degree-two coordinates. The two spaces with their induced linear maps form a Kronecker subrepresentation; choosing a vector-space section of the projection identifies the original R-module with its two-layer module. Thus finite Kronecker submodule type gives finite torsionless type over R. For descent to k, choose models of the finitely many possible summands over a common finite extension. Any decomposition over the closure is defined over a further finite extension. Restriction to k makes the original module a summand of a sum of the finitely many restricted models, so Krull–Schmidt proves finiteness over k as well. The torsionless-finite generator gives a level-two host. A nonsemisimple Artinian local ring cannot be hereditary. This proves the criterion and treats l=3 for the plane.
