# Adjoining a section to a terminal arrow

Date: 2026-12-05T21:58:43+09:00
Agent: Codex (lead)
Status: proved/agent, without independent audit or owner check

Let D be a split basic finite-dimensional algebra with a terminal full subquiver q→x consisting of one arrow d, with no arrows leaving these two vertices. Assume there are no other arrows or relations internal to this subquiver. Write D′ for the algebra obtained by adjoining a section s:x→q with ds=1_x. Then D′ is finite-dimensional and has the same number of simple types. Its modules are D-modules with a chosen linear section of d. For any such M,N there is an exact sequence

    0 → Hom_D′(M,N) → Hom_D(M,N)
      → Hom_k(M(x),ker d_N) → Ext¹_D′(M,N) → Ext¹_D(M,N) → 0.

The middle map is f↦f(q)s_M−s_N f(x). In every degree i≥2, restriction gives an isomorphism Extⁱ_D′(M,N)→Extⁱ_D(M,N).

## The comparison

Let H be the path algebra of the terminal arrow, B the algebra on the complement and C the H–B bimodule of paths from the complement into the terminal block. Thus D is triangular. Replacing H by H′=H⟨s⟩/(ds=1_x) and C by H′⊗_H C gives D′ by the defining universal property. An H′-representation is specified by the two vector spaces ker d and the space at x, using the decomposition at q supplied by s. Thus H′ is semisimple, Morita equivalent to k×k. It is finite-dimensional: words in d,s reduce to identities, d,s,sd. Its right restriction to H is projective because right multiplication by d on the x-component is split injective; an injective arrow in a representation of the opposite single-arrow quiver is a sum of projectives. All assertions about finiteness and simple counts follow.

For two triangular diagrams (U,V,f),(U′,V′,f′) the derived Hom complex is the fiber of the difference map from RHom_B(U,U′)⊕RHom_H(V,V′) to RHom_H(C⊗ᴸ_B U,V′), obtained by the usual triangle of induced source and target diagrams. This follows also by resolving the two diagonal entries and applying Hom to the natural map from the induced source to the given diagram. The two comparisons for D′ and D have identical source-block and crossing terms, by flatness on the right over H and derived adjunction. The remaining terms are ordinary Hom complexes in degree zero: H′ is semisimple and the restricted H-target is a split epimorphism, hence a sum of the two indecomposable injective H-representations. The relative cone is Hom_H(M_H,N_H)/Hom_H′(M_H,N_H). This quotient is naturally Hom_k(M(x),ker d_N) under the same formula as above. Indeed the only component an H-linear map need not preserve is that from the chosen copy of M(x) in M(q) to ker d_N, and this component is arbitrary on the two-site subquiver. The fiber sequence gives the stated comparison.

## A test that forces the first extension to survive

Suppose an old indecomposable M has End_D(M) modulo its radical equal to k. Put W=M(x), K=ker d_M. Suppose there is an End_D(M)-invariant subspace Q′ of M(q) with W′=d_M(Q′)≠0 and V′=K/(K∩Q′)≠0. For every possible choice of section, Ext¹_D′(M,M) is nonzero.

The map Hom_k(W,K)→Hom_k(W′,V′) is onto. Restricted to W′, the chosen section has values in Q′+K, and its reduction modulo Q′ defines a map b:W′→V′. The image of an old endomorphism f in the indicated quotient is f_V′ b−b f_W′. Choose a nonzero vector in the socle of the End_D(M)-module W′ and a nonzero functional on V′ killing the radical times V′. The radical kills that vector and is killed by that functional, while the scalar parts of f on the two spaces coincide. Evaluating a variation on this vector and applying the functional gives a nonzero functional on Hom_k(W′,V′) killing all these commutators. The exact sequence embeds their cokernel into the first self-extension.

## The collapsed disk

Use the complex [collapsed disk algebra](2026-12-05-152830-a-fourth-extension-in-the-resolution-disks-of-the-infinite-family.md) at R=4 and its infinite family Lₙ. Take q=(second colored R,0) and x=(second colored R,1). All D′-modules have surjective d after restriction, so have injective dimension at most three over D by the [last vertical factor](2026-12-05-164951-simultaneous-projective-and-injective-dimension-three-in-the-disk-family.md). The comparison implies gl.dim D′≤3. Each Lₙ lifts, stays indecomposable, and has all second and higher extensions to every Lₘ zero. Its old third extension into the height-zero simple at a terminal pᵣ site survives: this simple has zero spaces at q and x, and therefore lifts. Consequently gl.dim D′=3 and every lifted Lₙ has projective dimension exactly three. Nonisomorphism follows by restriction.

For the first-extension test take Q′ to be the image of the second-vertex base transition from colored numeric level 1 in height zero to q. At that earlier colored level a closed degree-one crossing cᵣ on a first-vertex initial vector gives a nonzero word in height one. It is a boundary there: the semi-free resolution has cohomology only in degree zero at every horizontal site. Base extension is injective on the underlying word basis and commutes with the differential, so W′≠0. At q use instead a second-vertex initial vector multiplied by a diagonal word x₁ᴿ of full cost R, padded to the colored site. The differential is zero on the initial vector and the diagonal x₁. This basis vector is outside Q′, whose base-filled words from numeric level 1 have original-letter cost at most 1. Hence V′≠0. The End-invariance follows from naturality of the base transition. These descriptions use the [free generators and word basis](2026-12-04-020743-infinite-self-orthogonal-families-of-projective-dimension-three.md); scalar residue follows from finite-dimensional indecomposability over ℂ. Thus every section has a nonzero first self-extension.

The same disk has no flat deformation to global dimension three over a complete discrete valuation ring. The two extreme simples of its final convex rectangle have a nonzero fourth extension and zero third extension. In the tensor product of the single horizontal arrow with the four-site radical-square-zero vertical line, the two distinct horizontal endpoints contribute only in degree one and the extreme vertical pair only in degree three. Convexity identifies all these Ext groups with those in the disk. Each endpoint has no positive self-extensions since the algebra is directed. Applying the [flat deformation estimate](2026-12-05-155756-fourth-extensions-through-flat-deformations-of-the-six-and-eight-simple-algebras.md) gives a nonzero fourth extension on every generic fiber, and the projective lifting bound gives global dimension at most four.

## Canonical implications

The section construction changes the known dimension-four family into an infinite list of ordinary indecomposables of projective dimension three on one algebra of global dimension exactly three. Its only possible positive extensions are in degree one, and its first self-extensions are always nonzero.
