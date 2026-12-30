# An affine Hall stratum for three bricks

Date: 2026-11-28T14:42:51+09:00
Agent: Codex
Status: proved/agent

Let A be a finite-dimensional algebra over an algebraically closed field. Fix an exact sequence of three finite bricks

    0 → X → Y → Z → 0.

Write H for the reduced variety of submodules of Y isomorphic to X with quotient isomorphic to Z. Set V=Hom(X,Y), W=Hom(Y,Z), and E=Ext¹(Z,X). The classical Hall correspondence describes H using framed exact sequences. Here the scalar automorphisms of all three terms give three projective descriptions at once. [Hubery, Proposition 2.3 and proof](https://www.math.uni-bielefeld.de/~hubery/pdf-files/RHAlg.pdf).

**Theorem.** H is affine for every A. In P(V) × P(W) × P(E) impose the three bilinear equations

    qi = 0,        q*ξ = 0,        i_*ξ = 0.

Here the second operation is pullback and the third is pushout. On this projective incidence variety one trilinear form cuts out H by its nonvanishing. Each of the three projections identifies H with the corresponding stratum of exact sequences with the three prescribed isomorphism types, using projective classes of inclusions, quotient maps or extensions.

If A is E-finite then V, W and E have the same dimension r. In each of the three projective spaces the stratum is the complement of a hypersurface of degree at most 2r−1, allowing empty boundary when r=1. In particular the locus of submodules with brick submodule and brick quotient in a Grassmannian of a brick is a finite disjoint union of smooth rational **affine** varieties. The degree bound is attained for r=3 in Dynkin E₆.

## A scalar that recognizes an exact sequence

The existence of the original sequence gives Hom(Y,X)=Hom(Z,Y)=0. In fact composition with its inclusion or quotient would otherwise give a nonscalar endomorphism of Y. Choose a vector-space-linear system of cocycle representatives cξ for extensions on X⊕Z, with cξ in the upper right block of the A-action. Whenever q*ξ=0 there is a unique A-map lifting q to the middle term of ξ, of the form (t,q) with t:Y→X a vector-space map. Its linear equations in t have right-hand sides cξ(a)q, up to the convention for coboundaries. The coefficient map is fixed and injective by Hom(Y,X)=0. Extend its inverse on its image to a linear map on the whole space of right-hand sides. This gives a bilinear choice t(ξ,q) everywhere, agreeing with the lift on the indicated zero locus.

Fix a linear functional on Endₖ(X) taking value one on the identity. Apply it to t(ξ,q)i and call the resulting trilinear form F. Where qi=0 and q*ξ=0, the lift composed with i lands in X and is A-linear. Thus t(ξ,q)i is multiplication by F. Where also i_*ξ=0, there is an A-map from the middle term of ξ to Y extending i. Its composite with the lift is an endomorphism of Y whose value on i is Fi. Since i is nonzero and Y is a brick the composite is F times the identity. If F≠0 the lift is injective and hence an isomorphism by equality of dimensions. It identifies the sequence of ξ with the displayed i and q up to scalars. Conversely the lifts for a triple giving this sequence are isomorphisms, so F≠0 there.

The fixed-type submodule stratum is locally closed in the Grassmannian by using local frames for the tautological submodule and quotient. On it their relative Hom spaces from X and to Z give lines by constant rank. Locally choose invertible frames on these lines. They define the two projective maps and, by splitting the underlying vector-space bundles locally and taking the upper right action modulo coboundaries, the projective extension class. All three are independent of the frames. In the other direction a point of the nonvanishing locus supplies the submodule im i. The maps are inverse on the reduced varieties. On each of the three projected strata the other two projective points can also be recovered regularly as the kernel lines of the two corresponding bilinear equations. For example, at an inclusion with quotient Z the sequences of Hom and Ext identify the kernels in W and E with its quotient line and extension line. At an extension with middle Y use the same sequences and End(Y)=k. This proves the projection assertions. Finally F is a section of O(1,1,1). The Segre embedding identifies its nonvanishing locus in the projective incidence variety with a closed subvariety of an affine hyperplane chart. This proves affineness, including when the three fixed types live in a wild category.

## Boundary degree in E-finite type

For E-finite A there are only finitely many bricks of each dimension vector. Their orbits are open and closed within the brick locus, since each has the same orbit dimension. In P(V) the monomorphisms with brick quotient form a nonempty irreducible open, so they all have quotient Z. The dual statement holds in P(W); the nonempty open of brick middle terms in P(E) likewise consists of copies of Y. Each of these opens is H. This proves equality of the three dimensions. The first two projections and their tangent correspondence occur in [the two Hom spaces of an exact sequence](2026-11-28-014340-short-exact-sequences-of-bricks-detect-kronecker-embeddings.md); the extension description also refines [the fixed-ends stratum](2026-11-28-024557-extensions-with-fixed-ends-through-a-brick.md).

Suppose r≥2. On P(V), the other two projective coordinates of H are the kernels of matrices with r columns and entries linear in i, each of generic rank r−1. For either choose r−1 independent rows over the function field. Their signed maximal minors, divided by their common polynomial factor, give homogeneous coordinates of degree at most r−1 for the rational map. These coordinates have no simultaneous zero on H. Indeed the kernel line there has a local generator with one unit entry, so the tuple is a regular multiple of that generator. A nonunit multiple vanishing at a point would give a common codimension-one zero, ruled out by removing the common factor. Write these tuples q(i), ξ(i).

The polynomial F(i,q(i),ξ(i)) has degree at most 2r−1. All three bilinear equations hold identically after substitution, since they hold on the dense open H. The polynomial is nonzero at every point of H, and any nonzero value gives well-defined projective coordinates and belongs to H by the scalar test. This cuts out the entire boundary set-theoretically. The argument in P(W) and P(E) uses their two kernel matrices in the same way. At r=1 each projective space is a point. Local constancy of the two brick types on the brick locus of a Grassmannian gives the finite disjoint union assertion.

There is also a dimension bound in the presence of a one-parameter family. Outside strictly wild type the three projective strata for these fixed types have codimension at most one in their respective projective spaces, by the [fixed-ends](2026-11-28-030624-a-single-brick-extension-detects-strict-wildness.md) and [fixed-presentation](2026-11-28-033354-brick-cokernels-and-representation-dimension-three.md) codimension theorems and duality. Since the strata are isomorphic, the spread of the three vector-space dimensions is at most one. Its supremum over exact sequences of three bricks is zero in E-finite type and one in E-infinite type outside strict wildness, by the sequence with Hom dimensions 2 and 1. In strictly wild type the two Hom dimensions alone have unbounded spread by the full embeddings of the many-arrow Kronecker quivers. For an empty collection take the supremum as zero.

## Five lines and the plane quadratic transformation

Orient the arms of lengths 2,2,1 of E₆ toward their common vertex. Let Y have central space k³, with the two long arms given by the flags

    ⟨e₁⟩ ⊂ ⟨e₁,e₂⟩,       ⟨e₃⟩ ⊂ ⟨e₃,e₂⟩,

and the short arm by the line of e₁+e₂+e₃. An endomorphism preserving the two flags preserves the three coordinate lines, including their middle intersection. Preservation of the short arm makes it scalar. Let X be the central simple. Put z₁=e₁, z₂=e₃, z₃=e₁+e₂+e₃. After killing a general central line the two planes map isomorphically to the new central space and the three lines kzⱼ have three distinct images. This gives a single brick Z: a linear automorphism of a plane moves any ordered triple of distinct lines to any other, and their endomorphisms are scalar.

Choose those three lines in the quotient plane as kx, ky, k(x+y). A map Y→Z is determined by its central matrix in the z-basis, of the form

    ( a   0   c )
    ( 0   b   c ).

Its general kernel is [−bc:−ac:ab], the quadratic plane Cremona transformation up to signs. In P(V) the quotient has the required type precisely when the deleted line is outside the two original planes and the three planes spanned by pairs of the zⱼ. These are five distinct projective lines. A degree at least five is necessary to vanish on all five. Since r=3 this gives equality in the bound.

For a proposed counterexample to Démonet, this controls the whole boundary once even one inclusion in the chosen Hom space has brick quotient. The possibility that every quotient under consideration has nonscalar endomorphisms remains.
