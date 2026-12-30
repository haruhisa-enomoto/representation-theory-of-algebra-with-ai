# Large Hom and Ext on one hereditary summand of every closed-fibre witness

Date: 2026-11-18T12:44:23+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

Let H be the path algebra of a finite acyclic quiver over an algebraically closed field K. Adjoin a source whose projective radical is a finite H-module L, obtaining a one-point extension B. A B-module is a source space V, an H-module Y and an H-map L⊗V→Y. Decompose L=⊕L_i into finitely many indecomposable summands, allowing repetitions.

**Theorem.** Suppose a bicompact pair with finite tests M,N over B fails functorial finiteness. Spread the quiver, L_i, B, M,N and the equal-class torsion and torsion-free certificates over a finitely generated integral arithmetic base. For each integer b there is a dense open of this base with the following property. Every geometric finite common orthogonal of M,N on each closed fibre has an indecomposable summand Y₀ in its restriction to H, and a summand L_i, with

    dim Hom_H(L_i,Y₀)>b    and    dim Ext¹_H(L_i,Y₀)>b.

Nonzero finite common orthogonals exist on every such closed fibre. Equivalently the two large ordinary Hom spaces run from L_i to Y₀ and from Y₀ to τL_i. In the [universal one-point test](2026-11-18-122310-one-point-extensions-by-faithful-stable-hereditary-bricks.md), L itself is a single faithful, geometrically stable, wild regular brick, and Y₀ can be required to be wild regular. Thus an arithmetic proof of full Asai only needs, for that test, one closed-fibre witness on arbitrarily small dense opens in which every indecomposable hereditary summand has one of the two ranks bounded by a constant for the model. There is no condition on their multiplicities or combined dimension.

The proof concerns the actual Hom-orthogonal witnesses. Uniform openness of all subspace schemes can fail even for canonical tests, as the [Weyl-matroid example](2026-11-18-124042-vertical-subspace-loci-for-canonical-orthogonal-tests.md) shows.

## Hereditary modules with two bounded ends

Fix b. We construct flat parameter spaces, over a single arithmetic localization independent of all variable dimensions, covering the H-modules Y for which for each i either Hom(L_i,Y) or Ext¹(L_i,Y) has dimension at most b. On these spaces Hom(L,Y) is a vector bundle with its correct fibres.

First fix the finitely many translates τL_i over the base after localization. A projective presentation of L_i over the hereditary algebra is an ordinary resolution of length at most one. Apply the Nakayama functor to its two projectives and take the kernel. Localize at nonzero minors so both the presentation and this kernel commute with base change. Applying Hom to the projective resolution and taking its vector-space dual gives D Ext¹(L_i,Y)=Hom(Y,τL_i), including τL_i=0 for projective L_i.

For a module Y in the stated set, assign each i to a set I where Hom(L_i,Y) has the bound, or to its complement where Hom(Y,τL_i) has the bound. Let T⊆Y be the sum of the images of all maps L_i→Y for i∈I. Let C be the quotient of Y by the common kernel of all its maps to τL_i for i outside I. Using bases of the relevant Hom spaces gives

    dim T ≤ b Σ_(i∈I) dim L_i,       dim C ≤ b Σ_(i∉I) dim τL_i.

The ordinary composite T→Y→C is an H-map u. The bounded triples (T,C,u) of all these dimensions have finite-type parameter spaces. Stratify by the vertex ranks of u and by the dimensions of Hom(L_i,T) for i∈I and Hom(C,τL_i) for i outside I. The rank strata have corresponding Hom bundles. After one arithmetic localization all their finitely many locally closed pieces are flat over the base, by generic flatness; pieces supported away from the generic point are removed in this localization. The triples need only be bounded, with no representation-finiteness assumption on their category.

For a given such triple parametrize H-modules Y with a vertexwise injection T→Y and a vertexwise surjection Y→C inducing u. The dimensions of the middle space can be arbitrarily large. Locally split the bundles into kernel, image and cokernel of u. At each vertex take Y on the direct sum of ker u, im u, a free variable space of the remaining prescribed dimension, and coker u. Use the first two slots for T and project to the second and fourth slots for C. Every linear-algebra diagram T↪Y↠C with composite u has this form after vertex basis choices. For every arrow of H, its action on the T slots and its projection to the C slots are prescribed. The two prescriptions agree on their overlap because u is an H-map. All remaining entries are free, independently at every arrow, since H has no relations. This gives affine bundles locally, with vertex frames if desired.

The lower bounds

    dim Hom(L_i,Y) ≥ dim Hom(L_i,T)       for i∈I,
    dim Hom(Y,τL_i) ≥ dim Hom(C,τL_i)     for i∉I

follow from the injection and surjection. Equality in all of them is open by the hereditary Hom equations. The trace and common-kernel quotient of the prescribed Y give an actual point of this open. For i∈I the desired Hom rank to Y is now constant. For the other i the Ext¹ rank is constant, so the Euler form gives the Hom rank as well. This proves the flat covering assertion in every dimension. The coverings use only finitely many localizations for the bounded triples and fixed modules.

## Applying the two tests on a closed fibre

Suppose a closed-fibre finite common orthogonal has hereditary part equal to a direct sum of indecomposables each satisfying the bounded alternative for every L_i. Choose a covering parameter scheme as above for each summand, with its own choice of I. Take their product over the arithmetic base and form the direct sum. All Hom spaces from L to this sum form a vector bundle with the right geometric fibres. A source space of the required dimension and its attachment L⊗V→Y are therefore parametrized by a vector bundle over this flat product. In it the two ordinary Hom vanishings to and from the fixed tests are open. The point realizing the chosen closed-fibre witness belongs to this open. Its image on the base is open because all these parameter schemes are flat and locally of finite presentation. The image must contain the generic point, giving a finite geometric generic witness. This contradicts bicompactness over K.

In a failure, equal-class torsion and torsion-free certificates exist by Asai's numerical-disjointness theorem. After localization the required Hom vanishings on them and the cross Hom of M,N persist. The finite-field result thus forces a nonzero finite common orthogonal on every closed fibre; otherwise the resulting pair there would be bicompact and functorially finite and could not have those equal classes. These are the [finite-fibre specialization and descent arguments](2026-11-18-113109-specializing-three-layer-algebras-by-their-quadratic-relations.md#a-specialization-criterion). Combining them with the preceding paragraph proves the theorem.

For the universal case take a single regular L. A preprojective Y₀ receives no nonzero map from L, and a preinjective Y₀ has no nonzero map to the regular τL. The fixed regular type and these hereditary separation statements persist on the arithmetic fibres after localization, as in the [hereditary cut argument](2026-11-18-115549-euclidean-cuts-and-wild-regular-coefficients.md#submodule-varieties-of-fixed-hereditary-representations). Thus Y₀ must be regular on the wild component of L. Extension to the algebraic closure and descent along the full one-point test give the fixed-field and every-field applications.
