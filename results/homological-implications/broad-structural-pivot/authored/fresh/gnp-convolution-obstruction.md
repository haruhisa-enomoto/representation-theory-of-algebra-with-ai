# Derived convolution does not preserve negative delta-exactness

Status: proved/agent, a bounded obstruction to a proposed construction. This
is not a resolution or refutation of Gorsky–Nakaoka–Palu Conjecture 5.41.
Constructing author: `/root/fresh_candidates`; the finite-positive-dimension
example was suggested by `/root`. No independent audit or owner check was
performed.

## Scope

The proposed route is to obtain negative graded composition on a terminal
bivariant delta-extension E of Hom by applying terminality to

    F = E_{≤0} tensor^L_C E_{≤0}.

The required closure assertion is false. There is an algebraic extriangulated
category C of positive global dimension one for which E is genuinely terminal
among full bivariant delta-extensions with the canonical nonnegative part
fixed, but F cannot admit even covariant negative delta-exact connecting
maps. This holds although C is semisimple as an additive category, all the
bimodules concerned are flat, and there are no higher Tor terms.

Here “terminal” means existence and uniqueness of a morphism to E inducing
the identity on its prescribed nonnegative part. This is the intended full
extension setting of the recorded conjecture. No assertion of terminality
among negative-only partial delta-functors is needed or made.

## The category and its extensions

Put k = F₂, U = k, and V = k[1] in Dᵇ(fd k), and let

    C = add(U ⊕ V).

Use the extriangulated structure induced by the derived category. Its
underlying additive category has

    End(U) = End(V) = k,
    Hom(U,V) = Hom(V,U) = 0.

It is equivalent to the category of finite projective modules over k × k.
The only basic nonsplit conflation is

    U → 0 → V  --δ--> U[1],

where δ is the identity of V. Every conflation is isomorphic to a direct
sum of copies of this conflation and split conflations: an extension is a
matrix from the V-summands of its third term to the shifted U-summands of
its first term, and ordinary matrix rank reduction gives this decomposition.
This also verifies extension-closure of C.

The positive extension bimodule has the single nonzero indecomposable entry

    E¹(V,U) = k.

Its tensor square over C is zero, since there is no intermediate simple
object on which two such entries can be composed. Thus all higher positive
Yoneda extensions vanish, and the positive global dimension is exactly one.

Define, for every integer i,

    Eⁱ(X,Y) = Hom_{Dᵇ(fd k)}(X,Y[i]).

This agrees with the canonical nonnegative extension functors. Apart from
the two entries of E⁰, its only nonzero entries are

    E⁻¹(U,V) = k,       E¹(V,U) = k.

Use the connecting maps induced by δ; all their nonzero basic components
are identity maps of k. The triangle and split-conflation decompositions
verify delta-exactness in both variables. They also verify literal mixed
commutativity: the only nonzero mixed square starts with E⁻¹(U,V), passes
through E⁰(U,U) and E⁰(V,V), and ends with E¹(V,U); both composites are the
identity. Working in characteristic two avoids any sign-convention issue.

## Genuine terminality in the full extension setting

Let G be any full bivariant delta-functor whose nonnegative part and its
connecting maps are the prescribed canonical ones. Applying both long
exact sequences to the basic conflation gives isomorphisms

    α: G⁻¹(U,V) → G⁰(U,U) = k,
    β: G⁻¹(U,V) → G⁰(V,V) = k.

The mixed connecting square has α and β as its first edges. Its second
edges are the canonical identity maps

    G⁰(U,U) → G¹(V,U),
    G⁰(V,V) → G¹(V,U).

Consequently α = β. Define φ:G→E to be the identity in nonnegative degrees,
to be α at degree −1 and the pair (U,V), and zero at every other negative
indecomposable entry. Extend by additivity.

This is natural, since all maps in C are matrices over k on the two
independent simple summands. It commutes with the two connecting maps into
degree zero by the construction and α = β. All other required connecting
squares commute as well. Indeed, for the basic conflation a covariant
connector has target Gⁱ⁺¹(X,U), while a contravariant connector has target
Gⁱ⁺¹(V,Y). Neither can land at the sole nonzero negative target entry
E⁻¹(U,V). The remaining squares have zero target on both relevant sides.
Split conflations add only split exact sequences and zero connectors, and
the direct-sum decomposition handles every conflation.

Any morphism G→E fixed in nonnegative degrees must have its sole potentially
nonzero negative component equal to α, by compatibility with the covariant
connector. Hence φ is unique, proving genuine terminality.

## The convolution obstruction

Regard E_{≤0} as a complex of C-bimodules with zero differential. All modules
over the additive category C are equivalent to modules over the semisimple
ring k × k; in particular, derived tensor and ordinary tensor agree here.
The differential is zero, and the grading is the usual sum grading. The
identity bimodule is E⁰ = Hom_C, so

    F⁰  = E⁰ tensor_C E⁰ = Hom_C,
    F⁻¹ = (E⁻¹ tensor_C E⁰) ⊕ (E⁰ tensor_C E⁻¹)
         = E⁻¹ ⊕ E⁻¹.

In particular,

    F⁻¹(U,V) = k²,       F⁰(U,U) = k.

If F were a covariant negative partial delta-functor extending Hom, the
basic conflation, with first variable U, would require an exact segment

    F⁻¹(U,0) → F⁻¹(U,V) → F⁰(U,U) → F⁰(U,0),

or equivalently

    0 → k² → k → 0.

This is impossible. Thus no choice of connecting maps makes this
convolution negative delta-exact. No nonzero differential between its two
terms can repair this example either: there are no bimodule maps from the
off-diagonal bimodule E⁻¹ to the diagonal identity bimodule E⁰.
More generally, the bimodule category is equivalent to modules over
(k × k)ᵒᵖ tensor_k (k × k) = k⁴, which is semisimple. Every complex of
bimodules splits in its derived category into its graded cohomology.
Consequently every complex realization with the prescribed nonpositive
cohomology gives the same doubled degree −1 group after derived
convolution; changing such a realization does not remove the obstruction.

## Consequence and limits

Terminality cannot be applied to this convolution: the proposed source is
outside its domain of universality. The failure already occurs for a
terminal example with positive global dimension one, before any question
about coherent lifts or higher Tor terms arises.

This does not show that E lacks graded composition. The displayed E has
composition inherited from the derived category. It only rules out the
suggested general argument that raw nonpositive bimodule convolution is
again delta-exact and hence receives a multiplication by terminality.
It does not rule out a different convolution in a richer category of
coherent delta-objects or another direct construction of multiplication.
GNP Conjecture 5.41 remains open in this strand.

## Recorded source interface

The target is pre-existing ninth-campaign pool entry 34, arXiv:2103.12482v1.
The local source is
`references/items/arxiv/2103.12482v1/source/Extensions_in_extriangulated_categories-arXiv.tex`.
Relevant locators are `DefPosGlDim`, `ExNTerm`, `ConjBivariant`, and
`ConjNegGlobDim` (the two conjectures occur at lines 3372–3381).
The fixed-nonnegative-part universal setting is taken literally from
`ConjBivariant`.

The published Definition 4.1 adds literal commuting mixed connectors;
this current-source input was supplied by `/root`, with the diagram saved
as `../root/gnp-published-mixed-square.png`. The corresponding published
source is DOI 10.1007/s00209-026-04051-2. The argument above uses that
condition explicitly and does not use a uniqueness omission as a loophole.

The proof is symbolic. No numerical experiment, QPA operation, data output,
or computational certificate is involved. Only this scratch note was
created; no canonical file or manuscript was edited.
