# Trivial extensions and hereditary module categories inside symmetric stable categories

Date: 2026-11-28T15:21:38+09:00
Agent: OpenAI Codex
Status: proved/agent (independent and owner reviews pending)

Fix a field k of characteristic zero. Write T(H)=H⋉DH for the ordinary trivial extension of a finite-dimensional algebra H. Adjoin to T(H) a central element t in cohomological degree −1 with t²=0, and give the result zero differential. The perfect derived category of this explicit graded algebra occurs as a full thick subcategory of the stable module category of an ordinary finite-dimensional symmetric k-algebra. Its free generator becomes a nonprojective self-orthogonal module.

For every finite acyclic quiver Q the same realization yields a finite-dimensional symmetric k-algebra A and a k-linear functor

    F : mod kQ → stmod A

that takes short exact sequences to triangles and induces isomorphisms on all positive extension groups. It preserves and reflects isomorphisms and indecomposability, and every nonzero representation has nonzero stable image. The full subcategory on the images is closed under extensions and direct summands. Its quotient by a square-zero ideal is mod kQ. If Q is connected, A can be chosen connected.

Consequently rigid representations, including the projective representations, give nonprojective self-orthogonal modules. The entire extension theory of representations with self-extensions survives in the same algebra. The construction comes from a statement for arbitrary finite-dimensional algebras and their partial tilting complexes.

## Perfect complexes over an arbitrary coefficient algebra

Suppose Λ is a finite-dimensional k-algebra with a finite Gorenstein-projective module Z whose stable self-Hom is k in degrees 0 and −1 and zero in all other degrees. Here maps of Gorenstein-projectives are taken modulo projectives, and [1] is inverse syzygy. The [square-quiver construction, at its second tensor power](2026-11-28-145615-singular-morphisms-of-tensor-products-and-isolated-self-extensions.md#which-tensor-power-has-zero-positive-self-ext) supplies such a pair over ℚ before the final trivial extension, with Λ connected and split basic. It supplies one over every characteristic-zero field by extension of scalars. Indeed a finite-termwise complete resolution remains totally acyclic, and stable maps between its finite syzygies extend scalars. For the latter assertion the subspace of maps factoring through projectives is the image of composition through copies of Λ, which commutes with field extension.

Let H now be any finite-dimensional k-algebra. All modules below are left modules. Put L=Λ⊗H and A=T(L), where T(L)=L⋉DL is the ordinary symmetric trivial extension. There is a triangle functor

    F : Kᵇ(H-proj) → stmod A.

Write Oⁿ(P,Q)=Hom(P,Q[n]) in Kᵇ(H-proj). For all integers n, naturally in P,Q, there is a vector-space decomposition

    Hom(FP,FQ[n]) ≅ Oⁿ(P,Q) ⊕ Oⁿ⁺¹(P,Q)
                    ⊕ D O⁻¹⁻ⁿ(Q,P) ⊕ D O⁻ⁿ(Q,P).

The map induced by F is inclusion of the first summand. In particular **FP is self-orthogonal exactly when P is partial tilting**. A positive self-map of P contributes in its own degree, and a negative one in the opposite degree. When all nonzero-shift self-maps of P vanish, only degrees 0 and −1 survive for FP. Its stable endomorphism algebra is T(End(P)). In particular End(FH)ᵒᵖ≅T(H). By the [partial tilting recognition theorem](2026-11-28-152011-partial-tilting-in-the-stable-category-of-a-symmetric-algebra.md), all the self-orthogonal objects of thick(FH) are classified by ordinary partial tilting complexes over T(H).

To prove the formula, choose a totally acyclic complex K of finitely generated projectives representing Z. On a bounded projective complex P take the stable object represented by the cycles of

    A ⊗_L (K ⊗ₖ P).

The inside tensor product is totally acyclic over L by the finite filtration by terms of P, both for the complex and its L-dual. Induction to A preserves acyclicity since restriction gives the sum of that complex and its Nakayama image, the k-dual of its L-dual. The induced terms are projective and A is symmetric. This construction commutes with shifts, cones and homotopies.

The Hom complexes between the induced complete resolutions split by the ordinary grading T(L)=L⊕DL. In weight zero the Hom complex is

    End_Λ(K) ⊗ₖ Hom_H(P,Q).

In weight one it is

    Hom_Λ(K,DΛ⊗_Λ K) ⊗ₖ Hom_H(P,DH⊗_H Q).

These are identities of total complexes by tensor-Hom adjunction. P,Q are bounded with finite projective terms, so their finite-dimensional Hom factors commute with the products in the complete Hom complexes. In weight zero the Λ-factor has a scalar identity in degree zero and a generator t in degree −1, with t²=0 in cohomology. In weight one the Λ-factor has one cohomology class in each of these degrees by [two-object transfer for the trivial extension](2026-11-28-141957-cyclic-covers-and-simultaneous-tachikawa-witnesses.md#simultaneous-gluing) applied to Z. More explicitly, this factor is the dual contribution to maps between induced complete resolutions, in degree n dual to stable self-Hom over Λ in degree −1−n. The H-factor in weight one has cohomology in degree j equal to D O⁻ʲ(Q,P), by ordinary Nakayama duality for perfect complexes. Choosing generators of the one-dimensional coefficient spaces and applying Künneth proves the decomposition.

Composition respects the Λ and H degrees. Two weight-one maps compose to zero since (DL)²=0. For partial tilting P its degree-zero endomorphisms in weight zero are End(P). In weight one they are D End(P), with the two natural End(P)-actions by perfect-complex duality. This proves the assertion about the stable endomorphism algebra, including its multiplication.

## The full triangulated subcategory

Write E=End_H(H)=Hᵒᵖ, C=End_Λ(K) and N=Hom_Λ(K,DΛ⊗_Λ K), as complexes. The preceding tensor decomposition on the generator is an identity of dg algebras

    End⁽•⁾(FH) = (C⊗E) ⋉ (N⊗DE).

On the left take the endomorphisms of the indicated induced complete resolution. On the right N is a dg C-bimodule, using composition at the source and the Nakayama image of a map at the target. The two E-actions on DE are the usual dual actions. These descriptions follow by composing maps of the induced projectives term by term, with weight-one products zero.

This dg algebra is formal. To see this, truncate above degree zero by cycles, then quotient out degrees below −1 and their boundaries in degree −1. The algebra is unchanged up to quasi-isomorphism, since its cohomology lies in degrees 0 and −1. Both operations commute with the two weights and with tensor by E and DE. Write C′,N′ for the truncated factors. Choose a cycle t in C′ of degree −1 and a cycle y in N′ of degree zero representing generators.

First take H=k. The degree-zero cohomology is k[y]/(y²), and stable Serre duality identifies degree-minus-one cohomology with its dual bimodule. The two actions of y on this dual agree and have rank one. They kill the weight-one part by the square-zero multiplication. Hence ty=yt spans the degree-minus-one part of weight one. This equality holds for the chosen representatives in the truncated algebra because it has no boundaries in degree −1. Moreover t²=0 by degree and y²=0 by weight.

For general H these equalities give a dg algebra map, with zero differential on its source,

    T(E) ⊗ k[t]/(t²) → (C′⊗E) ⋉ (N′⊗DE),       |t|=−1.

It takes e∈E to 1⊗e, f∈DE to y⊗f, and t to t⊗1. The four coefficient classes 1,y,t,ty give precisely the cohomology on the right in the two weights and two degrees. Hence this map is a quasi-isomorphism. Since T(E)ᵒᵖ identifies with T(H), taking perfect modules gives the claimed equivalence with left-module conventions:

    thick(FH) ≃ per(T(H) ⊗ k[t]/(t²)),           |t|=−1.

Here per is the closure of the free module under finite sums, shifts, cones and direct summands. Under the equivalence F on perfect H-complexes is extension of scalars along H→T(H)→T(H)⊗k[t]/(t²). Indeed on the regular generator its H-action is the strict action on the displayed H-factor, and the construction on complexes tensors that same bimodule with P. The underlying algebra and the correspondence on perfect complexes are therefore both explicit. The endomorphism calculation proves the equivalence for this realization; the recognition theorem also applies to other symmetric stable categories where one has only the ordinary stable endomorphism algebra.

## Ordinary modules and their extensions

Take finite H-modules U,V of finite projective dimension and use their projective resolutions. Their ordinary derived Hom has no negative degrees. For n>0 the preceding formula gives

    Hom(FU,FV[n]) ≅ Extⁿ_H(U,V) ⊕ Extⁿ⁺¹_H(U,V).

If H is hereditary, the second summand vanishes for every n>0. Thus F carries the ordinary extension classes themselves isomorphically to the stable ones. In degree zero the decomposition becomes

    Hom(FU,FV) ≅ Hom_H(U,V) ⊕ t Ext¹_H(U,V) ⊕ D Hom_H(V,U).

The last two summands form a square-zero ideal on these objects. Two terms involving t multiply to zero by t²=0. Two dual terms multiply to zero by the trivial-extension grading. A mixed product has weight one and H-degree one. Its H-factor is dual to negative ordinary Hom between modules, hence is zero. Projection onto the first summand is therefore a functorial retraction on the category with these objects.

This proves faithfulness and reflection of isomorphisms. A nonzero object has a surviving identity. A square-zero ideal preserves locality of an endomorphism ring, so indecomposables remain indecomposable. Every idempotent is conjugate to the lift by F of its projection: for idempotents e,f with the same projection, ef+(1−e)(1−f) is a unit intertwining them. This also gives closure under direct summands. Extension closure in the hereditary case follows since each map FU→FV[1] is the image of a short exact sequence. Its triangle has middle term isomorphic to the image of the ordinary middle term.

There is also no identification of distinct nonzero modules by a shift. The largest n for which Hom(FH,FU[n])≠0 is zero. Positive degrees vanish since H is projective and the degree-zero group contains U. Thus FU≅FV[s] forces s=0 and U≅V. For a connected acyclic quiver, the product Λ⊗kQ is split basic and connected: its vertices are pairs, with the arrows from each connected factor at every vertex of the other. Its trivial extension is connected as well.

## The Kronecker quiver

For the two arrows from vertex 1 to vertex 2, the vertex simples are rigid, and Ext¹(S₁,S₂)≅k². Thus one connected symmetric algebra contains two self-orthogonal modules whose extensions by one another give a projective line of middle terms. Concretely the middle terms have dimension (1,1) in the quiver and arrow values (a,b)≠(0,0), modulo common scalar. Each has endomorphism ring k. The hereditary Euler form gives a one-dimensional first self-extension, which F preserves, and all its higher self-extensions vanish.

The same algebra has infinitely many self-orthogonal indecomposables even up to syzygy. Take the representations with spaces kⁿ,kⁿ⁺¹ and the two consecutive coordinate inclusions, for n≥1. A commuting pair of endomorphisms has source matrix scalar: on the overlap the two descriptions force constant diagonal entries and constant entries on each off-diagonal, with the off-diagonals zero at the boundary. The target matrix is then the same scalar. The Euler form n²+(n+1)²−2n(n+1)=1 gives zero first self-extension. The dimensions distinguish the representations, and the shift test above distinguishes their images up to syzygy.

## Which symmetric coefficients can occur?

There is a precise test for extending the realization from trivial extensions T(H) to all finite-dimensional symmetric coefficients R. Fix any field k. The following statements are equivalent.

1. Some ordinary finite-dimensional symmetric k-algebra admits a nonprojective self-orthogonal module W with stable endomorphism ring k.
2. For every finite-dimensional symmetric k-algebra R, the perfect category of R⊗k[t]/(t²), with |t|=−1, admits a fully faithful k-linear triangle functor to the stable category of an ordinary finite-dimensional symmetric k-algebra.

For (1)⇒(2), if W is over B, its complete endomorphism dg algebra is formal with cohomology k[t]/(t²). Indeed Serre duality determines the two cohomology groups, and after the two truncations the identity and any generator of the degree-minus-one cycles give a dg algebra quasi-isomorphism. Tensor a complete resolution of W with the left regular R-module. The algebra B⊗R is symmetric and the complete endomorphism dg algebra is the old one tensored with Rᵒᵖ. Taking the thick closure gives (2). For the converse apply (2) to k and take the free generator.

The subcategories realized above contain no such W. More generally, if R is symmetric, its perfect category contains a partial tilting P with End(P)=k exactly when R has a split simple matrix algebra as a block. To prove necessity, for any perfect X take the evaluation from the finite sum of P[−i] with coefficient spaces Hom(P,X[i]) to X. Its cone is right orthogonal to every shift of P, since P is exceptional. Perfect-complex duality over R gives left orthogonality as well, so the triangle splits. This decomposes per(R) as per(k) and an orthogonal complement. The decomposition of the regular module yields a block factor whose regular module generates per(k) and has no nonzero-shift self-maps. In per(k) such a generator is a sum of copies of one shift of k, so its endomorphism ring is a full matrix algebra. Sufficiency follows by taking a simple projective of the block.

Every nonzero block of T(H) meets the radical ideal DH. For its central idempotent c, the projection e∈H is a nonzero idempotent, and c(DH)c=e(DH)e≅D(eHe)≠0. Thus T(H) has no semisimple block. Apply the recognition theorem with R=T(H). This proves the obstruction throughout thick(FH), including objects obtained by arbitrary shifts, cones and direct summands. The existence of W in (1) is left open here.

## Canonical implications

The perfect category of the shifted trivial extension of T(H) is realized for every finite-dimensional characteristic-zero algebra H. Ordinary partial tilting complexes over H give self-orthogonal objects there, and for hereditary H every positive extension group between ordinary modules is preserved. The finite-dimensional realization uses the earlier pair (Λ,Z). Realizing all symmetric coefficients is equivalent to the stable endomorphism field case, which is excluded throughout the subcategories obtained here.
