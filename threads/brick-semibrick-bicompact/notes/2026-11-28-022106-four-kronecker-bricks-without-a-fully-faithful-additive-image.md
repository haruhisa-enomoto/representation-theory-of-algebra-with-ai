# Four Kronecker bricks without a fully faithful additive image

Date: 2026-11-28T02:21:06+09:00
Agent: OpenAI Codex, lead
Status: proved/agent, pending independent audit and owner check.

Over an algebraically closed field k take the quiver 1→2 with a loop x at 2 and sole relation x⁴=0. Write A for its algebra and R=k[x]/(x⁴). The two-arrow Kronecker preprojectives embed fully in mod A. The full additive category on the two Kronecker vertex simples and any two distinct regular simples does not. In particular there is no fully faithful k-linear additive functor from the whole Kronecker module category, with no exactness condition on the functor.

The proof identifies every semibrick of A containing at least two isoclasses. Such a semibrick is either the pair of ordinary simples or a subset of one infinite semibrick. That infinite semibrick consists of the modules

    T_λ = (span(1,x+λx³) ⊂ R),   λ∈k,       Z = (k·1 ⊂ R/(x²)).

Here a pair V⊂W specifies a vector space at vertex 1 included in the R-module at vertex 2. The T_λ are pairwise Hom-orthogonal bricks of the same dimension vector, so A is E-infinite. The [preprojective characterization](2026-11-28-010748-endo-noetherian-sums-of-bricks-and-the-kronecker-preprojectives.md) gives the positive embedding. The [original example](2026-11-27-151309-orthogonal-extensions-at-a-truncated-polynomial-vertex.md) excluded a fully faithful exact functor on the whole Kronecker category by first extensions. The obstruction here uses only morphism spaces.

## Mixed bricks of balanced dimension

Write S₁,S₂ for the ordinary A-simples. Every brick meeting both vertices has an injective arrow V→W, since its kernel otherwise splits off at vertex 1. It receives a map from S₂ and surjects onto S₁. It has no nonzero map to S₂, since composition with an inclusion of S₂ would give a noninvertible nonzero endomorphism. It receives no nonzero map from S₁, by injectivity of the arrow. The only bricks supported at one vertex are S₁,S₂.

For a mixed brick write v=dim V and hᵢ for the number of Jordan blocks of W of length at least i, 1≤i≤4. The [mixed Hom calculation](2026-11-27-151309-orthogonal-extensions-at-a-truncated-polynomial-vertex.md#the-calculation-of-mixed-hom-and-ext) gives

    q = Σᵢ(hᵢ−v/2)² = v² + dim End_R(W) − v dim W ≤ 1.

It also proves that two mutually Hom-orthogonal mixed bricks must each satisfy dim W=2v. We classify all bricks satisfying this last equality. For even v=2m the four integers hᵢ−m sum to zero and have squared norm at most one, hence all vanish. Then W=Rᵐ. For odd v=2m+1 all four differences are half-integers, and the only decreasing sequence of squared norm at most one with sum zero is (1/2,1/2,−1/2,−1/2). Thus W=Rᵐ⊕R/(x²).

Put ε=0 in the even case and ε=1 in the odd case. The modules T_λ have scalar endomorphisms and are mutually Hom-orthogonal by the explicit multiplication calculation in the original example. The module Z is a brick. A map Z→T_λ sends 1 into x²R∩span(1,x+λx³)=0. For a map T_λ→Z the multiplier in R/(x²) must lie in k because of 1, and its product with x must again lie in k. It is therefore zero.

Consider the Grassmannian Gr(v,W) of ordinary k-subspaces and the action of Aut_R(W). For m distinct parameters, the module ⊕ⱼ T_(λⱼ) ⊕ Zᵋ has this shape. Its stabilizer has dimension m+ε, since it is the group of units in its endomorphism algebra k^(m+ε). Varying the ordered parameters and acting by Aut_R(W) produces a constructible set of dimension

    dim End_R(W) + m − (m+ε) = dim End_R(W) − ε.

Indeed Krull–Schmidt determines the unordered parameters, leaving only finitely many parameter tuples for any point of the image and a coset of the stabilizer for each. This dimension equals v(dim W−v), since the displayed q equals ε on these shapes. The Grassmannian is irreducible, so the image is dense. Endomorphism dimension is upper semicontinuous on it by the stabilizer equations. Every module of this shape therefore has endomorphism dimension at least m+ε. A brick is possible only for (m,ε)=(1,0) or (0,1).

In the first case a brick plane in R contains a unit, since otherwise multiplication by x³ would preserve it and give a nonscalar endomorphism. Normalize such a unit to 1. The plane is span(1,z) with z∈xR. If z∈x²R then z²=0, so multiplication by z preserves the plane. In the brick case we can thus normalize z=x+p x²+q′x³. Dividing the plane by the unit 1+pz gives a plane containing 1 with second generator z/(1+pz)=x+(q′−p²)x³. This is T_(q′−p²) in every characteristic. In the second case a line in R/(x²) is a brick only when it contains a unit, giving Z. This proves the classification of balanced bricks. Since each of them lies in the displayed infinite semibrick and no mixed brick is orthogonal to an ordinary simple, it proves the asserted classification of all nonsingleton semibricks.

## The four objects

In the Kronecker category let P be the sink simple, I the source simple, and C,D two distinct regular simples. The pairs {P,I} and {C,D} are each Hom-orthogonal. For T=C,D both Hom(P,T) and Hom(T,I) have dimension one. A fully faithful additive functor would preserve all four isoclasses as distinct bricks and preserve these Hom dimensions.

If both image pairs lie in the displayed infinite semibrick, all their cross Hom spaces vanish. If the image of {C,D} is the ordinary pair, the image of P would have to map nontrivially to both ordinary simples. It must be mixed by distinctness, and a mixed brick has no map to S₂. The remaining possibility has {P,I} mapping to the ordinary pair and {C,D} into the infinite semibrick. The positive Hom from P to each mixed brick forces P to map to S₂ and I to S₁. But Hom(T_λ,S₁) has dimension two for every λ, whereas Hom(Z,S₁) has dimension one. The required two distinct regular images cannot exist. These alternatives exhaust the nonsingleton semibricks of A.

Keeping only one regular simple and the two endpoints would lose this obstruction. The pair of ordinary A-simples and the representation k→k with identity arrow and x acting by zero have exactly that three-object Hom diagram, including the zero composite.

## Canonical implications

The formulation of Démonet using a full additive copy of the preprojectives survives. Replacing its source by the entire Kronecker category is false even for additive embeddings. The four-object obstruction makes this distinction independently of exactness or ambient first extensions.
