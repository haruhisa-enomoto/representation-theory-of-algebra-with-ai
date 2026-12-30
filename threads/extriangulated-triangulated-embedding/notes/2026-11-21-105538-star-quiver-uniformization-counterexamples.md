# Star-quiver counterexamples from functions modulo finite support

Date: 2026-11-21T10:55:38+09:00
Agent: Codex (`/root`)
Evidence: `proved/agent` for the categorical results. Independent audit and owner checking are outstanding.

Let k be a field. On the countable grid ℕ × ℕ prescribe the value 1 on each horizontal row and the value 0 on each graph of a function ℕ → ℕ. Any two prescriptions agree away from a finite part of their intersection. No function on the grid can satisfy all the prescriptions up to finitely many errors on each prescribed set. Such a function would take the value 1 somewhere on every row, and a graph through one such point per row would consist entirely of ones.

This gives an essentially small k-linear Krull–Schmidt extriangulated category with enough injectives and no fully faithful extriangulated functor into any triangulated category. Each first extension space and each indecomposable endomorphism algebra is finite-dimensional, all higher Yoneda extensions vanish, and every morphism space has at most countable dimension. Every countable family of objects lies in a full extension-closed subcategory with an algebraic triangulated realization. We give the construction and prove its realization criterion.

## The star quiver and its extra object

Take a set T and a set-indexed family of subsets Tᵢ with functions pᵢ:Tᵢ → k. Assume that for each pair i,j the functions differ at only finitely many points of Tᵢ ∩ Tⱼ. A uniformization is a function p:T → k that differs from pᵢ at finitely many points of Tᵢ for every i. This is the usual eventual-agreement condition. For its classical ladder-system form see Eklof and Mekler, *Almost Free Modules*, §II.4, printed p. 41, PDF p. 64 in the [Benson copy]([local literature archive: e/eklof-mekler/almost-free-modules.pdf]).

Start with the abelian category B of finite total-dimensional representations over k of the outward star. Its center is y. It has one distinguished leaf a and a leaf for each i, with one arrow from y to each leaf. Write a representation as a space U at y, spaces Vₛ at the leaves, and maps dₛ:U → Vₛ. Only finitely many Vₛ are nonzero. Add one object X. Its endomorphism ring is k, and every map from B to X is zero. We define the maps from X to B.

Put Mₐ = k and let Mᵢ be the space of finitely supported k-valued functions on Tᵢ. For a finite set F of ordinary leaves let D_F consist of tuples (c,(wᵢ)ᵢ∈F) with c ∈ k and wᵢ ∈ Mᵢ for which the functions c pᵢ + wᵢ agree on their overlaps. Write wₐ = c. For a representation V with ordinary support contained in F put

    H(V) = (⊕ₛ Mₛ ⊗ Vₛ) / span{ (wₛ ⊗ dₛu)ₛ : (c,w) ∈ D_F, u ∈ U },

where s ranges over a and F. Define Hom(X,V) = H(V). Postcomposition acts by the maps on the leaves.

For F ⊆ F′ the restriction D_F′ → D_F is onto. To add one new leaf j, prescribe wⱼ = c(pᵢ − pⱼ) + wᵢ wherever Tⱼ meets an old Tᵢ, and set wⱼ to zero elsewhere. The old overlap equalities make this choice consistent. The finite-disagreement assumption, finite support of each wᵢ and finiteness of F give finite support for wⱼ. Consequently H is independent of the supporting finite set. On a common finite set its formula respects all morphisms and their compositions.

Take as objects the sums Xᵐ ⊕ V. Use the extension groups of B, with projection onto the B-component on morphisms. A class is realized by its usual short exact sequence of representations, summed with the split sequence on the X-components. Denote this category with its specified extensions by C.

## Why these data are extriangulated

For finite F, use a graded k-linear category, with zero differential, on X, Y and Aₛ (s ∈ F ∪ {a}). All endomorphisms are scalars of degree zero. Its other nonzero groups are

    Hom⁻¹(X,Y) = D_F,     Hom¹(Y,Aₛ) = k δₛ,     Hom⁰(X,Aₛ) = Mₛ.

Composition with δₛ on the left is projection from D_F to Mₛ. Take finite twisted complexes over this dg category. The homotopy category of twisted complexes has its cone triangles by Bondal and Kapranov, *Enhanced triangulated categories*, §1, Proposition 1, printed p. 96, PDF p. 4. [Published paper in Benson]([local literature archive: bi/bondal-kapranov/enhanced-triangulated-categories.pdf])

Represent V by the twisted sum of Y ⊗ U and the Aₛ ⊗ Vₛ with degree-one differential (δₛ ⊗ dₛ)ₛ. Between two such objects the morphism complex consists of vertex maps in degree zero and the spaces of maps U → V′ₛ in degree one. Its differential is (bₛdₛ − d′ₛbᵧ)ₛ up to overall sign. Its kernel gives the ordinary quiver morphisms. Its cokernel gives the ordinary first extensions, since each short exact sequence splits vertexwise and the off-diagonal arrow maps change by this differential upon changing splittings. A cone for any degree-one representative has the corresponding upper triangular arrow matrices as middle term. From X to V the morphism complex has D_F ⊗ U in degree minus one and ⊕ₛ Mₛ ⊗ Vₛ in degree zero. Its differential is the map defining H(V), so the degree-zero maps and extensions agree with the prescription. The groups from V to X vanish. This realizes the finite substar with X as an extension-closed full subcategory of an algebraic triangulated category.

On enlarging F, the old morphisms, extension groups and labelled conflations are unchanged. In particular a short exact sequence between old representations has middle term supported on the old vertices. Every instance of an extriangulated axiom, including any isomorphisms identifying the prescribed realizations, involves only finitely many objects and maps. Its witnesses exist in a common finite substar. This makes C extriangulated.

## Realization is equivalent to uniformization

**Theorem.** The following are equivalent.

1. C admits a fully faithful extriangulated functor into a triangulated category.
2. The family (pᵢ) admits a uniformization.
3. C has a full extension-closed realization with its prescribed extensions in an algebraic triangulated category.

In condition 1 the target can be arbitrary. The additive natural comparison on extensions is only required to send labelled conflations to triangles.

Let Y and Aₛ now denote the simple representations at the indicated vertices. For finite F let P_F be k at the center and at leaves a and F, with identity arrows to those leaves and zero elsewhere. Its canonical short exact sequence is

    Aₐ ⊕ (⊕ᵢ∈F Aᵢ) → P_F → Y.

The components of its extension class are the single-arrow classes δₐ and δᵢ. The map from X to this inflation has kernel D_F in k ⊕ (⊕ᵢ∈F Mᵢ), directly by the definition of H. When F is empty it kills the generator u of Hom(X,Aₐ) = k.

Suppose condition 1 holds, and identify the objects with their images. Write ∂ for the natural comparison to connecting maps. Exactness in the triangle for the empty set gives v:X[1] → Y with ∂(δₐ)v = u[1]. Full faithfulness identifies ∂(δᵢ)v with the shift of a finitely supported wᵢ ∈ Mᵢ. By naturality for the projections of the leaf sum, the composite of v with the boundary for P_F has coordinates (1,(wᵢ)ᵢ∈F). Its composite with the shifted inflation is zero. Hence this tuple lies in D_F for every F. The functions pᵢ + wᵢ therefore agree on overlaps and glue to a single function on the union of the Tᵢ, which can be extended by zero to T. This proves condition 2.

Conversely let p uniformize the family. Take D to be all tuples as above indexed by all ordinary leaves, using the full product of the Mᵢ between leaves and finite support within each Tᵢ. For any (c,w) ∈ D_F the functions c pᵢ + wᵢ on the finite family glue to a function there which differs from c p in only finitely many points. Use that function on their union and c p elsewhere. Its differences with every c pⱼ have finite support, so it defines a lift to D. Now use the same dg category as at a finite stage, with all leaves and with D in degree minus one. Each representation has finite support, and surjectivity D → D_F gives exactly the same H(V). The computations of morphisms, extensions and cones thus give condition 3. This implies condition 1.

Every countable subfamily admits a uniformization. Enumerate its members and at each point use the prescription of the first member containing it. On each member the possible errors lie in a union of finitely many finite disagreement sets. The subcategory with X and the representations supported on that substar is full and extension-closed and has a realization by the theorem. Every countable family of objects is contained in such a subcategory.

## Two elementary counterexamples

**The countable grid.** Use T = ℕ × ℕ, one leaf for each horizontal row with constant prescription 1, and one leaf for the graph of each function ℕ → ℕ with constant prescription 0. Two graphs prescribe the same value wherever they meet, and a row meets a graph just once. If p uniformized the rows, choose, in each row n, the least m with p(n,m) = 1. On the graph of this function p is identically 1 and cannot agree eventually with 0. This proves nonembedding over every field. The point set is countable, while the set of graph leaves is uncountable.

**Graph orientations.** Let T be the edges of any simple graph and Tᵢ the edges incident to vertex i. At the ends of each edge prescribe 0 and 1 in either order. The two incident sets of different vertices meet in at most one edge. A uniformization exists exactly when the graph admits an orientation with finite outdegree at each vertex. Indeed a k-valued uniformization can be made binary by replacing values outside {0,1} by 0. Each edge then has exactly one endpoint whose prescription it violates. Direct it from that endpoint. Conversely use the value prescribed by the head of each oriented edge. For the complete graph on an uncountable vertex set this is impossible. Choose countably many distinct vertices and then one more vertex outside them and all their finite sets of outgoing neighbors. The new vertex must point towards every chosen vertex.

The last counting argument is the two-point case of the Kuratowski–Sierpiński free-set theorem. For a putative orientation put f(i) equal to the finite set of outgoing neighbors of i. A free pair is a pair of vertices outside each other's assigned sets, impossible for a complete oriented graph. Erdős, Hajnal, Máté and Rado, *Combinatorial Set Theory: Partition Relations for Cardinals*, Theorem 46.1, printed p. 285 (PDF p. 281) gives this for α = 0 and arity 1 on ℵ₁. Restricting the map to a subset of size ℵ₁ covers larger vertex sets. The theorem there is credited to Kuratowski and Sierpiński. [Benson copy]([local literature archive: e/erdos-hajnal-mate-rado/combinatorial-set-theory.pdf])

## Finiteness and injectives

B is hereditary and Hom-finite. Every first extension between representations is computed inside a finite star, so is finite-dimensional. In C the extension groups factor through the projection to B. In particular every higher Yoneda extension vanishes. Explicitly, for a short exact sequence A → M → B₀ of representations and every Z, the map Ext¹(Z,M) → Ext¹(Z,B₀) is onto by heredity on the finite supporting star. The X-components contribute zero on extensions. Thus the Yoneda product with the class ending in B₀ vanishes by pulling it back along M → B₀. Every two-fold product has this form.

There are enough injectives. The representation k at y alone is injective. For each leaf s the representation k → k on its arrow alone is injective as well: maps into it give the dual of the space at s. Every representation embeds into the sum of the latter objects tensored with its nonzero leaf spaces and the center injective tensored with U, via the identity on each leaf and the maps (id, (dₛ)ₛ) at the center. This is an inflation in C, and X is itself injective.

Every object is a direct sum of copies of X and a finite-dimensional representation. The indecomposables are X and the indecomposables of B, with finite-dimensional local endomorphism algebras. The diagonal idempotents on the two parts split. For a lower triangular idempotent with diagonal p,q and lower entry n the shear with entry np − qn conjugates diag(p,q) to it. Thus all idempotents split and C is Krull–Schmidt. If every Tᵢ is countable, the quotient defining H(V) has at most countable dimension, hence so does every Hom. For an infinite Tᵢ the space Hom(X,Aᵢ) = Mᵢ is infinite-dimensional. These are explicit cross morphism spaces where Hom-finiteness fails in the countable-grid example.

## Canonical implications

The countable-grid example strengthens the finiteness properties attainable in an essentially small counterexample: every first extension space and indecomposable endomorphism algebra is finite-dimensional and every Hom has at most countable dimension. The polynomial construction retains its distinct three-simple-object and coefficient-ring results. The uniformization criterion gives a separate family with an ordinary hereditary abelian category of quiver representations as its full extension-closed part. The Hom-finite question remains open.
