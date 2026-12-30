# Self-orthogonal families at one stability phase

Date: 2026-12-03T15:12:40+09:00
Agent: Codex
Status: proved/agent, without independent audit or owner check

**Theorem (SOP-042).** Over every field of characteristic zero there is a connected finite-dimensional algebra A with 143 simple module types and global dimension at most 34, a primitive integral King weight θ nonzero on every simple, and infinitely many pairwise nonisomorphic indecomposable finite right A-modules X_j such that

    Extⁱ_A(X_j,X_l) = 0    for all i > 0 and all j,l.

All X_j are θ-semistable and have phase 1/2 for a single Bridgeland stability condition on Dᵇ(mod A). They may all be chosen strictly semistable. The same conclusion holds over each field of characteristic p > 0 and positive transcendence degree over 𝔽ₚ with 1,593 simple types and global dimension at most 198. Over every field the excess of a finite self-orthogonal family at one phase can be arbitrarily large as the connected ambient algebra varies.

We use King's convention that θ(X) = 0 and θ(X′) ≥ 0 for every submodule X′ of a semistable module X. Write ℳ_θ for the resulting wide subcategory, including zero. A full exact embedding is *homological* if it induces isomorphisms on all Ext groups. Throughout, modules are right modules and functors between finite-dimensional k-module categories are k-linear. [King, *Moduli of representations of finite dimensional algebras*, Definition 1.1](https://www.math.uni-bielefeld.de/~sek/sem/stability/king.pdf)

## Realizing a module category as a phase

Let R be a nonzero finite-dimensional k-algebra of finite global dimension d. Write n(R) for its number of simple module types. Use the one-point extension of R by its regular right module,

    A = [ k  R ]
        [ 0  R ].

A right A-module is a triple (V,M,f) consisting of a k-vector space V, a right R-module M and a k-linear map f from V to the underlying space of M. Indeed the action of the upper right block on v is r ↦ f(v)r. A morphism is a pair (a,b) with b an R-map and bf = f′a. Exactness is componentwise. One-point extensions and semistability for extensions of path algebras are treated by Dönmez and Reineke. Here R is arbitrary and we use its regular module. [Dönmez–Reineke, §§2 and 5](https://arxiv.org/abs/2207.11139v1)

There are n(R)+1 simple types, namely the old simples (0,S,0) and the new S★ = (k,0,0). The algebra A is connected even if R has several blocks. A central idempotent is diagonal since it commutes with the new vertex idempotent. Its entries λ and c satisfy λr = rc for every r in R. Taking r = 1 forces c = λ1_R, so the only possibilities are zero and one.

The projectives from R are (0,P,0). The new projective (k,R,1 ↦ 1_R) has radical (0,R,0), so S★ has projective dimension one. An old module (0,M,0) has the same projective dimension as M over R. An old projective resolution gives one inequality, and the exact projection (V,N,f) ↦ N sends every A-projective to an R-projective, giving the reverse inequality. Thus gl.dim A = max(1,d).

Define θ(V,M,f) = dim_k M − dim_k V. Its value on S★ is −1 and its value on each old simple is its positive k-dimension. For a weight-zero module the two spaces have equal dimension. If ker f is nonzero, (ker f,0,0) is a submodule of negative weight. If f is bijective, a submodule (V′,M′) satisfies f(V′) ⊆ M′ and has nonnegative weight. It follows that ℳ_θ consists exactly of the triples with f bijective, so the functor

    J(M) = (M as a k-space, M, id)

identifies mod R with the whole of ℳ_θ. The weight-zero subobjects of J(M) are exactly the J(N) for R-submodules N of M. In particular J(M) is stable precisely when M is simple.

The projective resolution of S★ also identifies the weight and its semistable subcategory intrinsically. For L = (V,M,f) it gives the exact sequence

    0 → Hom_A(S★,L) → V → M → Ext¹_A(S★,L) → 0

with middle map f. Thus θ is the negative Euler pairing against S★, and ℳ_θ is its right perpendicular, consisting of the modules with both outer groups zero.

For L = (V,N,f), a morphism L → J(M) is uniquely determined by an R-map b from N to M, since a = bf. Thus J is an exact right adjoint to the exact projection L ↦ N. Applying J to an injective resolution gives, naturally for every i ≥ 0,

    Extⁱ_A(L,J(M)) ≅ Extⁱ_R(N,M).

In particular J preserves all Hom and Ext groups on its image. Equivalently, the inclusion of A in Mat₂(R), sending λ to λ1_R in the top left corner, is a homological ring epimorphism. Under the usual matrix Morita equivalence its restriction functor is J. The adjunction also holds for all modules, giving the restriction criterion for homological epimorphisms. [Geigle–Lenzing, Theorem 4.4](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/geiglenz.pdf)

On the standard heart mod A take the central charge

    Z(V,M,f) = θ(V,M,f) + i(dim_k M + dim_k V).

Every nonzero module has positive imaginary part. The finite-length heart has Harder–Narasimhan filtrations, since chains of strict subobjects and quotients of a fixed object terminate. This defines a stability condition on Dᵇ(mod A), and the discrete image in ℤ+iℤ gives local finiteness. For the support property use the ℓ¹ norm in the simple basis. On a semistable module this norm is at most its k-dimension, hence at most |Z|, and shifts preserve the bound. A weight-zero module lies on the positive imaginary axis, and its subobjects have phase at most 1/2 exactly when they have nonnegative weight. Thus the entire slice of phase 1/2 is ℳ_θ. The old simples have phase 1/4 and S★ has phase 3/4. [Bridgeland, *Stability conditions on triangulated categories*, Propositions 2.4 and 5.3 and the observation after Definition 5.7](https://arxiv.org/abs/math/0212237v3)

## The families

In characteristic zero take R to be the 142-simple connected factor of the 35-level interval algebra. Its modules U₁,U₂,… are pairwise nonisomorphic indecomposables with all positive Ext groups zero between every ordered pair, and gl.dim R ≤ 34. Applying J preserves these properties. Omitting the at most 142 simple R-modules leaves an infinite strictly semistable family. Taking any 144 members already gives a finite oversized family at that phase. In positive characteristic the same argument applied to the 1,592-simple algebra gives the asserted bound and infinite family. Characteristic-zero input · [Positive-characteristic input](2026-12-03-144405-infinite-self-orthogonal-families-in-positive-characteristic.md)

For an arbitrary field choose R₀ of finite global dimension and a basic self-orthogonal module U with r = |U|−n(R₀) ≥ 1. In the product of m copies of R₀ place a copy of U on each factor. The resulting basic module has m|U| summands and all its positive self-extensions vanish. Apply J to this product algebra. The connected ambient algebra has mn(R₀)+1 simples and the excess is mr−1, as large as desired. This uses only a finite family over the original field. [Finite excess over every field](../../boundedness-counterexample/CLAIMS.md#84-finite-pd-boundedness-fails-over-every-field)

## The rank bound and homological wide subcategories

One extra simple is optimal for realizing an entire mod R homologically at a nonzero King weight. In fact, let F from mod R to mod B be any exact homological full embedding of finite module categories with gl.dim B finite. Its map on Grothendieck groups is split injective over ℤ. Write P = F(R_R). Left multiplications on R act by endomorphisms of P, so each Extⁱ_B(P,Y) is a finite right R-module by precomposition. The map

    [Y] ↦ ∑ᵢ (−1)ⁱ [Extⁱ_B(P,Y)]   in K₀(mod R)

is well defined by the long exact sequence and finite global dimension. At Y = F(X) the degree-zero term is X as a right R-module, and the positive terms vanish. This is the asserted left inverse. If θ ≠ 0 and all F(X) have weight zero, their classes span a subgroup of ker θ of rank n(R). Hence n(B) ≥ n(R)+1. This lower bound concerns the realization of the entire module category.

This also gives the finite-target answer to [SOP-031](../QUESTIONS.md#sop-031). For a homological epimorphism of finite-dimensional k-algebras B → R, restriction is such an F. Consequently n(R) ≤ n(B). Also gl.dim R ≤ gl.dim B by preservation of positive Ext, applied to the finite R-modules, including the simples. The global dimension of a finite-dimensional algebra is determined by their projective dimensions.

For the wide-subcategory part take the path algebra of the two-arrow Kronecker quiver, of global dimension one, over any field k. Write its modules as (V ⇉ W) and use the weight dim W − dim V. For every monic irreducible polynomial p over k take

    (L ⇉ L),     L = k[t]/(p),     arrows 1 and multiplication by t.

These representations are stable. A subrepresentation consists of V′ ⊆ W′ ⊆ L with tV′ ⊆ W′. Equality of the two dimensions forces V′ = W′ to be a k[t]-submodule of L, hence zero or L. The first arrow identifies the two components, so an isomorphism between two such representations would identify their k[t]-modules. Different irreducibles therefore give distinct stable objects. There are infinitely many monic irreducibles over every field, since a factor of one plus the product of a nonempty finite list gives another. Thus this semistable category has infinitely many relative simples over a two-simple algebra.

The weight inequalities show directly that the semistable category is wide and extension-closed. The image of a map between semistables is both a quotient of its source and a subobject of its target, forcing its weight to be zero. Submodules of the kernel and inverse images of submodules of the cokernel then give semistability of both. In an extension of semistables, intersecting a submodule with the first term and projecting to the last gives its nonnegative weight.

A wide extension-closed subcategory of a hereditary abelian category is homologically embedded. Its short extensions with prescribed endpoints are exactly the ambient ones. For a two-extension write the intervening image as K and its last short exact sequence as 0 → K → E → X → 0. The first short-extension class in Ext¹(K,Y) lifts to Ext¹(E,Y) in the ambient category because Ext²(X,Y) = 0. The lift has middle term in the subcategory by extension closure. Its pullback represents the original first class there, so the Yoneda product is zero in the subcategory. Higher extensions factor into short ones there. This proves the all-degree assertion for the Kronecker example.
