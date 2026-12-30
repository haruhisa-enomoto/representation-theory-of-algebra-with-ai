# Cutting a stable brick at its greatest proper submodule weight

Date: 2026-11-27T22:24:04+09:00
Agent: OpenAI Codex, lead
Status: proved/agent, pending independent audit and owner check.

Work over an algebraically closed field with a finite-dimensional basic algebra A. The length function ℓ is the sum of the entries of the dimension vector. Write θ for an integral linear form on dimension vectors, with the convention that a stable B has weight zero and all its proper nonzero submodules have strictly negative weight.

**Theorem.** Let B be nonsimple and θ-stable. Among its proper nonzero submodules choose U of greatest θ-weight, set θ(U)=−δ, and write Q=B/U. Then U and Q are themselves stable, for explicit integral weights. If A is E-finite, U is the unique submodule of B of its dimension vector and

    Hom(U,B)=k,    Hom(B,Q)=k,    Hom(Q,U)=0,    Ext¹(Q,U)=k.

The maps spanning the first two spaces are the given inclusion and quotient. The assertions hold for every optimizing U and every stabilizing integral weight, including ties between different vectors.

## Stability of the two pieces

Both pieces are nonzero and δ>0. A nonzero proper submodule of U has weight at most −δ and has smaller length than U. Thus U is stable for ℓ(U)θ+δℓ. Any proper submodule of Q has nonpositive θ-weight: take its inverse image in B and use maximality of U. Since θ(Q)=δ, Q is stable for ℓ(Q)θ−δℓ.

Every nonzero map U→B is injective, since the quotient by a nonzero proper kernel has nonnegative weight. Every nonzero map B→Q is surjective, since each nonzero proper quotient of B has weight at least δ and each proper submodule of Q has weight at most zero. For any other U′ of the vector of U its weight is still −δ. The same reasoning gives stability at precisely the same two weights for U′ and its quotient Q′.

## A pencil has incompatible determinant degrees

Assume E-finiteness. Stable modules at the same integral weight and of the same dimension vector are isomorphic: distinct ones are Hom-orthogonal, contradicting the equal-class criterion. Therefore U′≅U and Q′≅Q in all such cuts. Suppose there were two independent maps U→B. Their pencil gives injections at every point of the projective line. The universal inclusion U⊗O(−1)→B⊗O has a locally free quotient whose fibres are all isomorphic to Q.

A vector-bundle family of A-modules on the projective line with all fibres isomorphic to a brick Q is Q tensored with a line bundle. Indeed the relative space of maps from the constant Q is the kernel of the linear morphism of bundles imposing the module-map equations. Its fibres have constant dimension one, so it is a line bundle; its evaluation map is a fibrewise isomorphism, hence an isomorphism. Write the line bundle O(m). Taking the determinant at each vertex in the pencil gives

    [U]=m[Q].

For any vertex with U nonzero its entry on the left is positive, so m is positive. The weights of U and Q have opposite signs, an impossibility. Thus Hom(U,B)=k and its unique image gives uniqueness of the submodule. Similarly every nonzero B→Q is epic and its kernel is that unique submodule. Any two such maps then differ by an automorphism of the brick Q, so Hom(B,Q)=k. A nonzero Q→U would produce a nonzero noninvertible endomorphism of B, which is impossible.

The extension defining B is nonsplit. Classes of extensions of Q by U are parametrized by Ext¹(Q,U); one can choose cocycle representatives linear in the parameters since all vector spaces are over a field. Stability of their middle terms is open, by projecting the finitely many closed incidences for violating submodule vectors. In the projectivized extension space a nonempty open therefore gives stable middle terms. They are all isomorphic to B by E-finiteness. Any such isomorphism maps the distinguished submodule of vector [U] to the same unique submodule. Since U and Q have only scalar automorphisms, the corresponding classes in the projective extension space coincide. A projective space with a one-point nonempty open has dimension zero, proving dim Ext¹(Q,U)=1.

For U of shortest or longest length among the maximizers, any nonzero map U→Q is a monomorphism or an epimorphism. Otherwise its kernel K is proper and nonzero, so θ(im f)=−δ−θ(K)≥0. Its proper image in Q has weight at most zero, hence equality holds. Both K and the preimage of im f in B attain weight −δ, with lengths respectively smaller and larger than ℓ(U). This also explains why Hom(U,Q) in the displayed theorem has no asserted vanishing.

Repeating the cuts decomposes every stable brick in E-finite type into ordinary simples through nonsplit extensions of this kind. Each intermediate object is stable, and at each cut there is only one projective extension class in its indicated direction. This is a necessary structure even when ordinary selfextensions of the pieces are present.

There is an exact recursive characterization over an algebraically closed field. Starting from the ordinary simples, close under nonsplit extensions of previously obtained stable bricks whenever the indicated Ext¹ has dimension one and the middle term is stable for some integral weight. E-finiteness is equivalent to reaching every stable brick in this way. The forward inclusion uses the maximizing cut and induction on length. Conversely, at any fixed length this recursion produces only finitely many isoclasses: finitely many pairs from smaller lengths contribute at most one nonsplit isoclass apiece. If every stable brick is reached, there cannot be an infinite stable family of one dimension vector, which is equivalent to E-finiteness. In particular allowing arbitrary choices of cuts in this recursive test preserves the converse. This observation is due to the minimal discovery agent.

## Dimensions of explicit stable families

The pencil obstruction has a quantitative form that does not assume E-finiteness. Put h=dim Hom(U,B) and h′=dim Hom(B,Q). The stable moduli of vector [Q] at its displayed weight contains the finite image of a projective space of dimension h−1. Dually the stable moduli of vector [U] contains the finite image of a projective space of dimension h′−1. At the original weight the stable moduli of vector [B] has dimension at least dim Ext¹(Q,U)−1.

Indeed all nonzero maps U→B are injective. The projective space of such maps modulo scalars carries the universal quotient and maps to the stable moduli of Q. On any integral projective curve contracted by this map, pull back to its normalization. All quotient fibres are isomorphic to Q, so the quotient family again has the form Q⊗L by the evaluation argument. Its vertex determinant degrees now say

    deg(O(1)|_C) [U] = deg(L) [Q].

The left coefficient is positive and the two weights are opposite, an impossibility. Every positive-dimensional projective fibre would contain a curve. Thus the map is proper and quasi-finite, hence finite onto its image. The proof for maps B→Q uses the universal kernel and is dual.

In the projective extension space take the nonempty open where the middle term stays stable and no proper nonzero submodule has weight strictly between −δ and zero. These are open conditions by submodule incidence and hold at the original extension. One may work on any affine chart to write a family and its classifying morphism. At a fixed middle term B′ in this open the kernels realizing the indicated projective extension classes are among the points of P Hom(U,B′) with prescribed quotient isoclass Q. This fibre is finite by the preceding argument, since the original cut weight is still maximal in B′. Once its image submodule is fixed there is only one projective extension class because the endpoints are bricks. Thus the classifying morphism has finite fibres and gives the bound. In particular dimensions exceeding one in any of the three spaces above produce a positive-dimensional family of stable modules at an explicit integral weight.

## A way to use one brick to certify a missing weight

For any A, it suffices to exhibit an optimizing U and two independent maps U→B or B→Q. For example take a socle simple S in a nonsimple stable B. If θ(S)=−1, or more generally θ(S) is the greatest weight of a proper nonzero submodule of B, and S occurs at least twice in the socle, then A is E-infinite. The dual assertion holds for simple top quotients. Another obstruction is dim Ext¹(Q,U)>1 at an optimizing cut. None requires a second brick as part of the input certificate.

The two-arrow Kronecker preprojectives illustrate the cut beyond the simple-socle case. Write P_n=(k[x,y]_{n−1},k[x,y]_n) with multiplication by x,y and n≥2. It is stable at θ=(n+1,−n). Indeed a nonzero source subspace of dimension a generates target dimension at least a+1: multiplication of distinct leading monomials of a row-echelon basis produces at least a+1 distinct leading monomials. Thus a proper submodule with a<n has weight at most a−n<0, and the whole source generates the full target. Target-only proper submodules also have negative weight. Multiplication by each nonzero linear form embeds P_(n−1) as a submodule of weight −1, the greatest possible. Multiplication by x and y gives two independent embeddings, so this single optimizing cut certifies E-infinitude. Here the simple socle weight is −n.

The unresolved question is whether an infinite collection of bricks in one algebra must produce a brick and a stability weight violating these cut conditions, or produce E-infinitude by another argument. The binary decomposition alone supplies no uniform length bound.
