# Rigid families in the derived category of a representation-finite algebra

Date: 2026-12-04T08:37:24+09:00
Agent: Codex
Status: proved/agent

**Theorem.** Suppose a finite-dimensional algebra R has b indecomposable finite module types. Let a≤d be integers. A family of pairwise nonisomorphic indecomposables in the bounded derived category of finite R-modules, with cohomology in [a,d] and Hom(X,Y[1])=0 for every ordered pair, has at most (2(d−a)+1)b members. This holds over every field and in arbitrary global dimension.

Consequently, on every finite-dimensional algebra derived equivalent to R, the sizes of all Ext¹-rigid module families are uniformly bounded. In particular the 280-simple algebra of finite global dimension with an infinite self-orthogonal family has no representation-finite derived representative. More generally, its perfect category cannot embed fully faithfully and triangulatedly in the bounded derived category of any representation-finite algebra.

## From a derived extension to a splitting of complexes

Shift the interval to [0,w]. Represent each object X by a bounded-above projective resolution, zero above w. Truncate it at degree zero by taking the cokernel of the incoming differential there. The resulting complex C has terms in [0,w], projective in degrees 1 through w, and represents X. Remove any contractible direct summands. An acyclic direct summand is contractible: split the surjection onto its last projective term, then work down the bounded exact complex. Thus a representative of a nonzero indecomposable X is indecomposable as an ordinary complex. Nonisomorphic derived objects have nonisomorphic representatives.

For any complex Y in [0,w], every derived map C→Y comes from an ordinary chain map, and equality of two such maps in the derived category is equivalent to chain homotopy. To verify this, resolve the bottom term of C by projectives, giving a bounded-above projective complex P quasi-isomorphic to C. Degree-zero chain maps P→Y factor through C because Y is zero below zero. The degree −1 homotopies also descend: their components with source degree zero or lower are zero. Higher components have unchanged sources, and the homotopy formula in degree zero descends along the surjection P⁰→C⁰.

Let C,D be two such chosen representatives. If Hom(X,Y[1])=0 for their derived objects, every short exact sequence of complexes D→E→C in [0,w] splits as complexes. Its derived triangle splits, so take a derived section and represent it by a chain map C→E as above. Its composite to C is homotopic to the identity. Lift that homotopy along E→C degree by degree. A homotopy component with source Cⁱ has projective source for i>0 and zero target for i=0. Subtracting the lifted homotopy boundary gives a chain section. In particular our representatives form an Ext¹-rigid family in the abelian category of complexes in [0,w].

## Cycles, boundaries and extension classes

We prove the same numerical bound for an Ext¹-rigid family of arbitrary ordinary complexes C in [0,w]. Write Bᵢ=im dⁱ⁻¹ and Zᵢ=ker dⁱ, with B₀=B_{w+1}=0. The complex gives inclusions uᵢ:Bᵢ→Zᵢ for 1≤i≤w and classes

    eᵢ ∈ Ext¹_R(B_{i+1},Zᵢ),     0 ≤ i < w,

of the sequences Zᵢ→Cⁱ→B_{i+1}; at degree w one has Cʷ=Z𝓌. Conversely these data reconstruct the complex up to isomorphism. Choose a middle term for each extension, and compose its quotient onto B_{i+1} with u_{i+1} and the inclusion of Z_{i+1} in the next middle term. Isomorphisms of the Bᵢ and Zᵢ respecting the inclusions and extension classes lift to isomorphisms of these middle terms. The construction respects direct sums.

Choose an additive generator G of mod R with b indecomposable types. Form a finite additive category with one copy of add G for each B-index 1,…,w (sources) and for each Z-index 0,…,w (targets). Within each copy use its ordinary Hom. The extra morphisms from the i-th source U to the i-th target V form Hom_R(U,V), and those to the (i−1)-st target V form Ext¹_R(U,V). All other morphism spaces between distinct copies are zero. Composition is ordinary composition or the natural pullback and pushforward on extensions. There are no composable pairs of cross morphisms. Taking additive closure gives the projectives over the endomorphism algebra of the sum of the (2w+1) generators. It has (2w+1)b indecomposable projective types: its off-diagonal ideal is square zero and each diagonal is a copy of End(G).

In this category the matrix with entries uᵢ and eᵢ defines a two-term complex L(C) from the sum of the sources to the sum of the targets. Its endomorphisms are exactly the pairs of endpoint maps respecting the inclusions and extension classes: chain homotopies in degree zero are zero because there are no reverse morphisms. Every such pair lifts to an ordinary complex endomorphism of C, by the elementary criterion for a map between short exact sequences. The kernel consists of maps factoring termwise as Cⁱ→B_{i+1}→Zᵢ→Cⁱ. Two such maps compose to zero. Therefore the endomorphism ring of L(C) is a square-zero quotient of End(C), so is local for indecomposable nonzero C. Its identity is nonzero because some endpoint is nonzero. Isomorphisms of L(C) induce isomorphisms of the endpoint data, hence of C. This preserves the number of indecomposable types in any finite sum.

## Rigidity of the two-term complexes

With primed data for D, a degree-one map L(C)→L(D)[1] is represented by arbitrary entries

    hᵢ : Bᵢ → Z′ᵢ,       sᵢ ∈ Ext¹_R(B_{i+1},Z′ᵢ).

Build an extension of complexes with endpoint modules B′ᵢ⊕Bᵢ and Z′ᵢ⊕Zᵢ. Use the upper triangular inclusion matrices with diagonal u′ᵢ,uᵢ and upper entry hᵢ. For the middle terms use the extension matrices with diagonal e′ᵢ,eᵢ and upper entry sᵢ. These data give a short exact sequence D→E→C. Explicitly one can choose projective presentations K→P→B of the unprimed boundary and K′→P′→B′ of the primed boundary in degree i+1. Represent the three Ext classes by maps from K or K′ into the cycle modules. Pushing out the presentation of B′⊕B along the upper triangular matrix of those maps gives the middle term Eⁱ, with the first summands and the projection to the second summands giving the required exact sequence in degree i. The formula for the differential makes these inclusions and projections chain maps.

If Ext¹(C,D)=0 in the category of complexes, a chain section induces graph sections on boundaries and cycles, with entries αᵢ:Bᵢ→B′ᵢ and βᵢ:Zᵢ→Z′ᵢ. Compatibility of the section is exactly

    hᵢ = βᵢuᵢ − u′ᵢαᵢ,
    sᵢ = (βᵢ)∗eᵢ − (α_{i+1})∗e′ᵢ.

In the second formula the first operation is pushforward and the second is pullback. These are the homotopy boundaries for the degree-one map. Hence Hom(L(C),L(D)[1])=0. Higher positive shifts vanish by the two-term support. Finite direct sums from the family therefore give two-term presilting complexes, whose number of indecomposable summands is bounded by the number (2w+1)b of projective types. This proves the theorem. The argument also bounds a given family by the sum of the numbers of distinct indecomposable types occurring separately in its boundary and cycle modules at each degree, whenever those lists are finite. [Presilting summand bound over any field](2026-12-04-002823-three-term-presilting-and-one-sided-approximations.md#three-consecutive-projective-terms)

## Consequences for module categories and embeddings

For a derived equivalence from an algebra A to R, the images of the finitely many simple A-modules have cohomology in one fixed interval. Extension triangles from a composition series put all finite A-modules in the same interval. The theorem gives a finite bound for every rigid family of modules over A. If one such A has an oversized all-degree self-orthogonal module, then its finite supremum so(A) is attained, with a finite maximal oversized module. This last assertion is conditional on finding that module.

If A has finite global dimension, per A contains all its finite modules. Under any fully faithful triangle functor per A→Dᵇ(mod R), the images of the simples again supply a common interval and full faithfulness preserves indecomposability and rigidity. An infinite self-orthogonal family over A therefore excludes such an embedding, as does an unbounded collection of finite rigid families. Apply this to the fixed 280-simple example. For SOP-036 this excludes every representation-finite companion; a representation-infinite companion satisfying the simple-count bound remains possible.
