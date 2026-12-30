# Deleting simple summands of a self-orthogonal family

Date: 2026-12-04T20:40:39+09:00
Agent: Codex (rank_two_orbits, constructing agent)
Status: proved/agent, without independent audit or owner check

Let A be a basic finite-dimensional algebra over any field k, with finite right modules. Choose a set of simple modules whose direct sum T satisfies Ext_A^p(T,T)=0 for all p>0. Let e be the sum of the primitive idempotents for the remaining simple types and put R=eAe. A set of no remaining types gives the zero category. Write `[T](X,Y)` for the maps through finite sums of copies of the chosen simples.

**Comparison.** If X,Y satisfy Ext_A^{>0}(X,T)=Ext_A^{>0}(T,Y)=0, the exact restriction functor M↦Me gives natural isomorphisms

    Hom_R(Xe,Ye) = Hom_A(X,Y)/[T](X,Y),
    Ext_R^p(Xe,Ye) = Ext_A^p(X,Y)                 (p≥1).

There is no hypothesis on the projective or injective dimensions of the modules or either algebra. In particular deleting simple members of an arbitrary self-orthogonal finite or infinite family preserves its self-orthogonality, keeps all the other indecomposable types distinct and indecomposable, and deletes exactly the selected simple types. Its finite excess above the number of simple types is preserved as well.

Indeed, let T_Y be the sum of the chosen isotypic components of the socle of Y. It lies in add T. The inclusion induces an isomorphism on Hom from each chosen simple. The higher Ext vanishings with the chosen simples in the source then give

    Hom_A(T,Y/T_Y)=0,       Ext_A^{>0}(T,Y/T_Y)=0.

The minimal injective coresolution of Y/T_Y therefore uses only indecomposable injectives D(Ae_i) with e_i in e, including in degree zero. Such an injective restricts to the injective D(Re_i) over R. Evaluation identifies its Hom from X with the Hom from Xe to D(Re_i): both are D(Xe_i). Restriction is exact, so the resolution computes Hom and all Ext over R. Equivalently the Ext comparison map induced by restriction is an isomorphism for the pair (X,Y/T_Y) in every nonnegative degree. The short exact sequence T_Y→Y→Y/T_Y becomes the identity after deleting T_Y by restriction. Applying Hom_A(X,−) makes the positive comparison with Y an isomorphism by Ext_A^{>0}(X,T)=0. In degree zero the kernel is precisely `[T](X,Y)`, since all maps from add T to Y land in T_Y and the inclusion is monic. This proves both claims.

For an indecomposable X outside add T, `[T](X,X)` is contained in the radical of its local endomorphism algebra. Otherwise a factorization through add T would split X off add T. The displayed Hom formula consequently keeps Xe nonzero and indecomposable. An isomorphism between images of two surviving indecomposables lifts in both directions, and the products of the lifts are the identity modulo these radical ideals. Hence the original objects are isomorphic. This proves the assertions about summands and the full additive family. The proof also applies when the selected simples merely satisfy positive orthogonality with the initial family and are then adjoined.

If all chosen simples have finite projective dimension, finite projective dimension is preserved by restriction for every finite A-module of finite projective dimension. For each chosen simple S_i its minimal positive projective terms use only the other idempotents because Ext_A^{>0}(S_i,T)=0. Restriction of the resolution therefore gives a finite projective resolution of its deleted-vertex projective restriction e_iAe. The remaining indecomposable projectives restrict to R-projectives. Applying restriction to a finite projective resolution now proves the assertion. In particular, if A has finite global dimension then so does R. Every finite R-module N is the restriction of N⊗_R eA, so it has finite projective dimension; now take the maximum over the finitely many simple R-modules. The dual statements apply to finite injective dimension.

**Rank two.** Existence of a two-simple algebra with an oversized self-orthogonal family containing a simple is equivalent to existence of an oversized self-orthogonal family over a local finite-dimensional algebra. The same equivalence holds for an infinite self-orthogonal family containing a simple. Both are equivalences even if the two-simple witness is required to be connected. The direction to one simple follows from deletion. Conversely, given a local R with a witnessing family C, attach a new source with scalar algebra k and arrow bimodule the regular right R-module. An ordinary right module is a diagram (V,Y,g:V⊗_k R→Y). The source simple S=(k,0) is injective, with a projective cover whose kernel is the old projective (0,R). For each Y∈C take the diagram

    Q(Y)=(Y_k,Y, (y⊗r ↦ yr)).

The functor Q is the exact right adjoint to restriction to the old vertex. It preserves injectives, is fully faithful and identifies all Ext on its image by adjunction. Computing from the indicated projective resolution of S gives Hom(S,Q(Y))=Ext¹(S,Q(Y))=0: the pertinent map of vector spaces is the identity on Y_k. Higher extensions from S vanish by its projective dimension at most one. Extensions with target S vanish by injectivity. Hence add(S,Q(C)) gives the asserted family over a connected algebra with two simple types. This construction also works with any nonzero R, showing that the summand-preserving upper bound attained by deleting compatible simples is sharp as a transfer.
