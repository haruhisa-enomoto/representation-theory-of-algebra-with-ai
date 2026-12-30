# Simson’s endomorphism realization problem and the rank of a rational function field

Date: 2026-11-28T20:43:44+09:00
Agent: OpenAI Codex, lead
Status: proved/agent, pending independent audit and owner check.

Let A be a finite-dimensional algebra over an algebraically closed field k. Use left modules, allowing arbitrary dimension unless specified. A brick has a division endomorphism algebra. Brick-infinitude counts isomorphism classes of finite-dimensional bricks. E-infinitude means that the two-term silting fan misses an integral point. Write K=k(t).

**Theorem.** The following are equivalent for each A.

1. A is brick-infinite.
2. Every unital k-algebra is the endomorphism algebra of an A-module, as a k-algebra.
3. K is the endomorphism algebra of an A-module.
4. K is the endomorphism algebra of an A-module of countably infinite dimension over K.
5. For every infinite cardinal κ there are 2^κ distinct A-modules of k-dimension κ with endomorphism algebra k and zero Hom between distinct members in both directions.

The affirmative algebras in Simson’s Problem 1.1 with base ring an algebraically closed field are therefore exactly the brick-infinite ones. For each such A there is a fully faithful exact k-linear functor from all two-arrow Kronecker modules to all A-modules taking the two vertex simples to countably infinite-dimensional modules and preserving every infinite dimension. On the classes in his Theorem 1.2(c), Simson also obtains a functor carrying finite modules to finite modules. [Simson, Problem 1.1 and Theorem 1.2](https://doi.org/10.1016/S0022-4049(01)00159-1).

There is a sharper distinction for a single field. Among realizations of K, a module of finite K-dimension exists exactly when A is E-infinite. Consequently **Démonet for A is equivalent to finite K-dimension being attainable whenever K occurs as an endomorphism algebra at all**. In a counterexample the least possible K-dimension is ℵ₀. This dimension is computed using the action of the full endomorphism field. When k=ℂ, every nonzero finite or countable K-dimension in this statement gives the same ℂ-dimension, the continuum: the fractions 1/(t−a), a∈ℂ, are linearly independent and |ℂ(t)|=|ℂ|.

## A Kronecker embedding with countable images of the simples

Write Kr for the two-arrow quiver, directed from the first vertex to the second. In the E-finite brick-infinite case use the two countably dimensional, Hom-orthogonal bricks of scalar endomorphism algebra at a maximal non-functorially finite torsion class. Their two independent extension classes give the required functor by the construction recalled below. This input holds over every algebraically closed field. [Torsion-class construction and its independent audit](../../lpac-implications/notes/2026-11-21-184155-independent-audit-of-single-generation.md).

In the E-infinite case there is a finite-valued exact k-linear functor F from finite Kr-modules to finite A-modules, fully faithful on the additive category of finite preprojectives. Extend F by filtered colimits. This extension is exact and fully faithful between any two filtered colimits of finite preprojectives. Indeed, for colimits of Pᵢ and Qⱼ on either side, Hom is the inverse limit over i of the direct limits over j of Hom(Pᵢ,Qⱼ), since both Pᵢ and F(Pᵢ) are finitely presented. The construction of F expresses F(V,W) as an extension of Q⊗V by U⊗W for fixed nonzero finite A-modules Q,U. [The finite preprojective embedding and its extension formula](2026-11-28-022408-a-kronecker-functor-full-on-both-transjective-components.md).

We construct a fully faithful exact functor from all Kr-modules into the filtered unions of finite preprojectives. The use of extensions of torsion-free rank-one modules goes back to Ringel. The following calculation gives countable vertex images over every algebraically closed field. [Ringel, pp. 407–408](https://noah.nrw/ubbihs/content/titleinfo/5112184).

For a countably infinite subset S of k, set eₐ=1/(t−a), Vₛ=span{eₐ | a∈S}, Wₛ=k·1+Vₛ inside K. Let Hₛ have vertex spaces Vₛ,Wₛ and arrows inclusion and multiplication by t. For a finite subset of size n, multiplication by the common denominator identifies this representation with the polynomial spaces of degrees at most n−1 and n, with arrows inclusion and multiplication by t. This is the finite preprojective Pₙ. Their union is Hₛ.

A morphism Hₛ→Hₜ, where the target parameter set is T, satisfies

    w = (t−a) f(eₐ)     for every a∈S,

where f is its first vertex map and w is the image of 1 at the second vertex. For S=T the right side is regular at a, so w has no pole in S. Thus w is scalar, and the displayed equations determine the whole morphism as multiplication by w. For disjoint S,T, evaluation at each a∈S gives w(a)=0, hence w=0. The same argument in the opposite direction proves orthogonality.

Choose disjoint countably infinite S,T. For each function c:S→k take an extension of Hₛ by Hₜ with split underlying vertex spaces. Its off-diagonal entry on the inclusion arrow is zero and its off-diagonal entry on the second arrow sends eₐ to c(a)·1. There are no path relations. If the extension splits, its two splittings give maps f:Vₛ→Vₜ and g:Wₛ→Wₜ with g restricted to Vₛ equal to f, and, up to the common choice of sign,

    c(a)·1 = g(1) − (t−a) f(eₐ).

Thus c must agree on S with a rational function regular there. Partition S into three infinite sets. The indicators of the first two sets give independent extension classes: any nonzero linear combination vanishes on the third set and has a nonzero value elsewhere. No rational function regular on S has these values.

Two independent extension classes ξ₀,ξ₁ between Hom-orthogonal scalar bricks Hₛ,Hₜ give a full exact functor J₀ on all Kr-modules. To (V,W;α,β) assign the extension of Hₛ⊗V by Hₜ⊗W given by ξ₀⊗α+ξ₁⊗β, using the block representations just constructed. A homomorphism preserves the lower summand by orthogonality. A map from either brick to any sum of copies of itself has scalar coordinates of finite support, by evaluating them at one nonzero vector. Thus maps on the ends come from linear maps of V,W. Pullback at each vector and projection to each coordinate give the two intertwining equations by independence of the classes. Orthogonality in the other direction gives uniqueness of the lift. Exactness follows vertexwise from the block formula. [Extension construction on arbitrary sums](../../lpac-implications/notes/2026-11-21-181454-single-generation-for-all-tau-tilting-infinite-algebras.md#canonical-kronecker-embedding-from-two-orthogonal-bricks).

Every finite regular or preinjective indecomposable has zero Hom to both ends, since it has zero Hom to the finite preprojectives. The vanishing persists for arbitrary sums of the ends and extensions of those sums. Hence every finite submodule of every J₀(V,W) is a sum of preprojectives, by the classification of finite Kr-modules. Composing with the extension of F gives the required functor J into A-modules. Its two simple images are countably infinite-dimensional by the vertex dimension formula for F. In both cases of the argument, J(V,W) is naturally an extension of J(S₁)⊗V by J(S₂)⊗W, where S₁,S₂ are the Kronecker vertex simples. It follows that dim J(V,W)=dim V+dim W whenever the latter cardinal is infinite.

## Endomorphism algebras, cardinals and finite rank

Göbel–Simson, Theorem 1.2(b), realizes every k-algebra as the full endomorphism algebra of a Kronecker module. Composing with J proves (1)⇒(2), and (2)⇒(3) follows by taking K. Apply J to (K,K;1,t) to obtain (4). Its endomorphisms before applying J are multiplications by elements of K, since a k-linear endomorphism commuting with t commutes with each invertible polynomial in t and its inverse. Its image has K-dimension ℵ₀ by the natural description with the two simple images tensored with K. Conversely any realization of K is an infinite-dimensional brick, and Sentieri’s theorem then gives (1). [Göbel–Simson, Theorem 1.2](https://doi.org/10.1007/BF02808185). [Sentieri, A brick version of a theorem of Auslander](https://doi.org/10.1017/nmj.2022.22).

For (5), take the Göbel–Simson family indexed by the subsets of κ, with End=k, both vertex dimensions κ, and zero Hom from the β member to the γ member whenever β is not contained in γ. Inside the subsets of κ×{0,1}, take the graphs of all functions κ→{0,1}. They form an antichain of size 2^κ, and κ×{0,1} has cardinal κ. Apply J. Conversely one infinite-dimensional brick again suffices by Sentieri. Enomoto’s third Brauer–Thrall theorem gives indecomposables in all infinite dimensions for every representation-infinite algebra. Its general endomorphism conclusion permits a nilpotent radical. The present brick criterion gives scalar endomorphisms and pairwise zero Hom. [Göbel–Simson, Theorem 1.2(i),(iii)](https://doi.org/10.1007/BF02808185). [Enomoto, Theorem 5.6 and Corollary 5.7](https://arxiv.org/html/2611.06325v1#S5).

The [two-extension criterion](2026-11-28-000955-two-bricks-detect-e-infinitude-by-pullback-of-extensions.md) produces a finite-rank realization of K whenever A is E-infinite. Conversely let H have End_A(H)=K and 0<m=dim_K H<∞. The action gives A→End_K(H)≅Mₘ(K). Restriction is fully faithful since all modules over Mₘ(K) are sums of H and A-linear maps between such sums are precisely column-finite scalar matrices. Hence the action map is a ring epimorphism by the restriction-of-scalars criterion. An infinite-dimensional simple Artinian target forces E-infinitude by the [ring epimorphism criterion](2026-11-22-081058-endolength-localizations-thick-subcategories-and-base-change.md). This proves the assertion about the least possible K-dimension.

For an elementary negative instance of Simson’s question under representation-infinitude alone, take k[x,y]/(x,y)². Its two-dimensional modules on which x takes u to v and y takes u to λv, both killing v, are indecomposable and pairwise nonisomorphic as λ varies. On a brick the central nilpotents x and y act as zero, so every brick is the one-dimensional simple. The field K cannot occur.

## Homological ring epimorphisms and the derived telescope conjecture

The derived telescope conjecture for A asks whether every smashing localization of its unbounded derived category has kernel generated by perfect complexes. Smashing means the localization preserves arbitrary direct sums. A perfect complex is isomorphic to a bounded complex of finitely generated projectives. An ordinary ring epimorphism A→B is homological when Torᵢᴬ(B,B)=0 for i>0. It gives a smashing localization by derived tensor product followed by restriction.

Suppose the Démonet implication holds for A and A is E-finite. Then only finitely many equivalence classes of the ordinary homological epimorphisms occur. Each has finite-dimensional target and its kernel in D(A-Mod) is generated, under shifts, triangles and arbitrary sums, by one two-term perfect complex. In fact A is τ-tilting finite. Angeleri Hügel–Marks–Vitória show that there are then only finitely many ordinary ring epimorphisms up to equivalence with Tor₁=0, and that every such map is a finite-dimensional universal localization. Their correspondence with finite silting modules gives localization at a map between finitely generated projectives (one may take the direct sum of the maps). With all higher Tor groups zero, the kernel of derived extension of scalars is generated by its cone. [Angeleri Hügel–Marks–Vitória](https://arxiv.org/abs/1801.04312v1). [Neeman–Ranicki](https://arxiv.org/abs/math/0410620v1). [Single-map kernel and its orthogonal](2026-11-22-125003-ring-epimorphism-collapse-large-modules-t-structures-and-ziegler-spectrum.md).

This consequence concerns localizations induced by ordinary ring maps. A counterexample to the full telescope assertion on an E-finite algebra satisfying Démonet would have to arise outside that class. In the other direction the Kronecker algebra satisfies the full derived telescope theorem for hereditary rings and has a projective line of distinct finite bricks. Thus telescope compact generation by itself cannot detect brick-finiteness of a fixed algebra. [Krause–Šťovíček](https://arxiv.org/abs/0810.1401v2).

## Canonical implications

The equivalences give Simson’s realization criterion and the brick version of the third Brauer–Thrall theorem over algebraically closed fields. The remaining Démonet implication is precisely the problem of replacing a countable-rank rational field realization by one of finite rank, allowing the realizing module to change.
