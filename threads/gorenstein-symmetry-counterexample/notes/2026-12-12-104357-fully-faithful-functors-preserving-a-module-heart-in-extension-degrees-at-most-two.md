# A fully faithful functor preserving a module heart in extension degrees at most two

Date: 2026-12-12T10:43:57+09:00
Agent: Codex
Status: proved/agent. Independent audit deferred. Owner check pending.

Let C be a k-linear triangulated category with a bounded t-structure whose heart H is the category of finite modules over a finite-dimensional k-algebra. Assume the morphism spaces between simples in all shifts are finite-dimensional. Write

    [X,Y]ᵖ = Hom_C(X,Y[p])

for X,Y in H. Suppose [X,Y]ᵖ=0 for p>2. Checking this on simples suffices, by the composition filtrations. Let F be a fully faithful k-linear triangulated endofunctor carrying H into H.

**Theorem.** F is an equivalence. There is no condition on the number or order of the simples, the field or the rank of the simple multiplicity matrix.

It suffices instead that the module heart have ordinary global dimension at most two. In this version the morphisms in C may occur above degree two. More precisely, on the module category of a finite-dimensional algebra of global dimension at most two, let F be k-linear exact and fully faithful, inducing isomorphisms on first extensions. If for each pair of simples Sᵢ,Sⱼ the dimensions of ordinary Ext²(FᵐSᵢ,FᵐSⱼ) stay bounded as m increases, then F is an equivalence. This abelian version gives the asserted second triangulated criterion since ordinary Ext² in a heart injects into the degree-two maps, as recalled below.

These statements supersede the [five-label bound and nonsingular case](2026-12-12-103034-fully-faithful-functors-preserving-a-directed-heart-with-at-most-five-simples.md). A directed length heart with finitely many scalar simples and finite first extensions as in that bound is a finite-dimensional module category, by the successive projective constructions there.

## Expansion and restriction to labels

We use the [simple multiplicity argument](2026-12-08-163813-simple-multiplicities-in-a-fully-faithful-functor-on-a-connective-chart.md). Denote by T the nonnegative integral matrix whose j-th column records composition multiplicities of FSⱼ. Thus Fᵐ has matrix Tᵐ by exactness. If there is no component of spectral radius greater than one in the graph with Tᵢⱼ arrows j→i, then F is an equivalence. Here are details also for the abelian case.

The essential image on the heart is closed under extensions by surjectivity on first extensions. It is closed under kernels and cokernels of maps within it by exactness and fullness. In particular knowing a middle term and one end of a short exact sequence in the image also gives the other end. Each cyclic strongly connected component of spectral radius at most one is an unbranched cycle of multiplicity one. Otherwise two distinct first returns at a label could be concatenated in either order, yielding exponentially many walks of equal lengths. Process the components starting with sinks. Once the strictly downstream simples are in the image of their own subcategory, a transient singleton cannot occur. Its simple would map into that same subcategory, contrary to full faithfulness. For a cycle the new images each have a single new composition factor, permuting the cycle. Remove the other factors from a composition series using kernels and cokernels. This recovers every simple on the cycle in the image from the processed labels. All objects of the heart then follow by extensions. In the triangulated case boundedness gives all of C.

For a contradiction take one expanding component and all labels reachable from it. Restrict to the Serre subcategory on these labels. It is a module category over a vertex quotient, with enough finite projectives. In the triangulated case it is the heart of the full subcategory supported on these labels, by bounded truncations. In the abelian case retain ordinary Ext over the original algebra throughout. First extensions are unchanged because this Serre subcategory is extension closed. In both cases F preserves the chosen heart. Use T henceforth for its restricted matrix. Every row of Tᵐ is nonzero, and every row sum is unbounded as m varies. Indeed on the expanding component this follows by applying its powers to a strictly positive Perron vector. Any fixed path from there to another label gives the assertion for that label too.

## The Euler form

Use [X,Y]ᵖ as above in the triangulated case and ordinary Extᵖ over the ambient algebra in the abelian case. Set Eᵢⱼ equal to the alternating sum of their dimensions on Sᵢ,Sⱼ. These forms are additive on short exact sequences and only use degrees zero, one and two. For column multiplicity vectors x,y the form is xᵗ E y. We have

    Tᵗ E T = E.                                                    (1)

In the triangulated case this is immediate. In the abelian case F induces injections on second extensions. Indeed a splice of two first extensions at Z beginning with 0→Y→U→Z→0 dies precisely when the extension of X by Z lifts to one by U. Such a lift after F gives a lift before F by the isomorphisms on first extensions. The same argument, using the triangle of the first sequence, proves the comparison injection from ordinary second extensions in a heart to degree-two maps.

Thus in the abelian case Dₘ=(Tᵐ)ᵗ E Tᵐ−E is entrywise nonnegative, increasing and bounded. Its entries record the increases of the second extension dimensions. Hence Dₘ₊₁−Dₘ=(Tᵐ)ᵗ D₁ Tᵐ vanishes eventually. As no row of Tᵐ vanishes and D₁ is nonnegative, D₁=0. This proves (1). In both cases the dimensions of [FᵐSᵢ,FᵐSⱼ]² are bounded independently of m.

## Fixed quotients of projectives

Put Zₘ=⊕ⱼ FᵐSⱼ. Let Bₘ be the class of modules with finite filtrations by submodules of finite sums of Zₘ. This class is closed under submodules, extensions and finite sums, and Bₘ₊₁⊂Bₘ since Fᵐ⁺¹Sⱼ is filtered by Fᵐ-images of simples.

Take the projective cover Pᵢ of Sᵢ in the restricted heart. It has a universal quotient in Bₘ. Indeed intersect the kernels of all maps to members of Bₘ. By finite length a finite intersection suffices, so the quotient belongs to Bₘ. These kernels form an increasing chain and stabilize, simultaneously for the finite list of projectives. Write Uᵢ for the fixed quotients for all sufficiently large m. Each Uᵢ is nonzero, since label i occurs in Zₘ. Hence Uᵢ has simple head Sᵢ.

For Y in Bₘ and m sufficiently large,

    Hom(Uᵢ,Y) ≅ Hom(Pᵢ,Y),        [Uᵢ,Y]¹ = 0.

For the vanishing, in any extension of Uᵢ by Y the middle term belongs to Bₘ. Lift Pᵢ→Uᵢ to it, and factor the lift through the universal quotient. This gives a section.

Moreover the dimensions of [Uᵢ,FᵐSⱼ]² are uniformly bounded. If a module X embeds in Zₘᵇ, the map from [Zₘᵇ,FᵐSⱼ]² to [X,FᵐSⱼ]² is onto since the third maps from the cokernel vanish. One can take b at most the length of X, selecting projections that decrease the common kernel until it is zero. Apply this estimate to a Bₘ-filtration of Uᵢ and use subadditivity. The sum of the lengths of the factors is the fixed length of Uᵢ.

Let dᵢ=dim End(Sᵢ) and let row i of U be the multiplicity row of Uᵢ divided by dᵢ. This matrix is nonnegative with positive diagonal. The entries of

    B(m) = (U E − I) Tᵐ

for all large m are the dimensions of [Uᵢ,FᵐSⱼ]² divided by dᵢ. In particular they are nonnegative and uniformly bounded. Since B(m+p)=B(m) Tᵖ, a positive entry would contradict unboundedness of the corresponding row sums. We get

    U E Tᵐ = Tᵐ        for all sufficiently large m.                (2)

## Singular matrices

Let V be the stabilized image of Tᵐ over ℚ. The form E restricts nondegenerately to V. Indeed any v∈V with E v=0 vanishes by (2). Also (1) puts the stabilized kernel of Tᵐ in both radicals of E, and that kernel is complementary to V.

For large m form the matrix

    Aₘ = Tᵐ U (Tᵐ)ᵗ.

By (1) and (2), Aₘ E acts as the identity on V. Indeed write v=Tᵐw with w∈V and use Aₘ E v=Tᵐ U E w. Further, Aₘ vanishes on the ordinary dot-product annihilator Vᵒ of V, since (Tᵐ)ᵗ does. The two spaces E V and Vᵒ are complementary by nondegeneracy on V. These two values therefore specify Aₘ independently of m.

The diagonal entries of Aₘ bound the squares of the entries of Tᵐ up to fixed positive multipliers, since U is nonnegative with positive diagonal. This contradicts expansion and completes the proof.

## Scope for the regular dual problem

On a locally finite connective dg chart with finite-dimensional H⁰, apply the theorem to the finite-total category. A fully faithful action preserving its ordinary heart under either criterion cannot have image local for a further localization with nonzero compact kernel. Indeed the image contains the simples, while a nonzero compact has a nonzero map to a shifted simple via its highest cohomology. This excludes the proposed self-embedding mechanism under these hypotheses. The functor induced by a perfect right DA on perfect complexes in the symmetry conjecture has no general heart-preservation property of this kind.
