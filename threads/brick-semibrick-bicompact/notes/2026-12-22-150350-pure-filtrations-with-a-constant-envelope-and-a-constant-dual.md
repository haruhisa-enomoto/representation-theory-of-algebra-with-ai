# Pure filtrations with a constant envelope and a constant dual

Date: 2026-12-22T15:03:50+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let μ be an infinite cardinal. Take the nonzero modules X_j
of dimension μ in the [universal construction](2026-12-22-150144-universal-module-categories-and-maximum-semibricks-in-one-minimal-definable-category.md)
at an infinite label of an E-finite algebra A over any field.
Use PE for the pure-injective envelope and D for k-duality.

## Results

Take any nonempty continuous transfinite filtration with
successor quotients X_j and all successor steps pure. Up to
μ factors may be used, in any order and with repetitions.
The resulting object is in the same minimal definable category
ℳ, has dimension μ and has the **same** pure-injective envelope
and the **same** ordinary dual, up to isomorphism, as any X_j.

When the chosen X_j are bricks let Σ denote their semibrick.
The objects **finitely** filtered this way form a full abelian
length category in ordinary modules. Its kernels and cokernels
are the ordinary ones, every short exact sequence is pure and
every pure extension between objects is included. Its simples
are exactly Σ. Its wide closure in ordinary modules is the
ordinary finite filtration category on Σ. Taking the maximum
semibrick gives |k|^μ simples, with first-extension spaces
of k-dimension |k|^μ at each ordered pair in **both** length
categories. Every nonzero object of the pure length category
has the same superdecomposable envelope and the same dual.

We do not require heredity in arbitrary cardinality or claim
that the ordinary wide closure remains in ℳ.

## An envelope bound

In any Grothendieck category suppose Z is continuously
filtered by factors T_α for α<β. Its injective envelope is
a summand of the injective envelope of ⊕_{α<β} T_α.

Indeed use an injective envelope H of the sum. At stage γ
keep an injective subobject H_γ containing the partial sum
up to γ (indices <γ) essentially and disjoint from the
remaining sum. Start with zero. At a successor, enlarge to
an injective envelope of H_γ⊕T_γ inside H, disjoint from
the new remaining sum. This is possible by first adjoining
the remaining sum as an extra summand and extending the
embedding by injectivity of H. It stays monic by essentiality.
At a limit do the same with the union of the earlier H_γ.
The partial sum is essential in that union, and disjointness
from the remaining sum holds, by exactness of directed unions.

Now embed the filtration compatibly into the H_γ. At a
successor extend the previous embedding into H_γ, then
use the quotient map into T_γ as second coordinate. At a
limit take the union. This proves the bound.

The same bound holds for pure-injective envelopes along
continuous pure filtrations. In the present setting use the
[identification with injectives](2026-12-22-081210-one-envelope-for-all-coherent-tests-of-the-least-definable-category.md#pure-injectives)
in Ind(pp(ℳ)ᵒᵖ), using evaluation on coherent tests. The
identification takes pure-injective envelopes to injective
envelopes, by full faithfulness and minimality. Pure steps
give exact sequences since they are exact on every test.
Filtered colimits and direct sums agree by evaluation.
All the modules lie in ℳ since it is closed under pure
extensions and filtered colimits.

## Constancy

Any nonempty sum of at most μ of the factors has the same
envelope H as a single factor. Indeed the subspace construction
preserves sums and the dimension of the ambient L-space remains
μ. Thus the envelope of the filtered object is a summand
of H and contains a summand isomorphic to H by the first
factor. They are isomorphic. For injectives the absorption
argument is the same as in the [matrix algebra proof](2026-12-22-145932-the-center-of-the-simple-corner-and-two-sources-of-pure-submodules.md),
where an injective containing itself plus a summand P absorbs
P by taking the envelope of a countable direct sum of copies
of P inside it and shifting.

Likewise the dual of each X_j is a product of μ copies of
a fixed module. This follows from the pure exact sequence
of the subspace construction because the ambient space and
each nonzero named subspace have dimension μ for the chosen
systems. Along a continuous pure filtration the dual is the
product of the duals of all factors. Choose splittings of
the restriction maps at successors and take inverse limits
at limits. This proves the assertion on duals. The dimension
claim follows from the vector space filtration.

## Length categories

For the finite filtration assertions apply the
[restricted Hom argument](2026-12-22-004054-the-quiver-of-pure-extensions-of-an-infinite-semibrick.md#passing-to-the-functor-category).
The embedding into functors on finite modules by restricted
Hom is full, and extensions in the functor category correspond
exactly to pure extensions between these objects. The image
is therefore closed under extensions. This part of the proof
uses neither the countability assumption on the factors nor
the assumption on scalar endomorphisms there. Finite
filtrations by a semibrick in any abelian category give a
wide length category, as recalled in the same argument.
Evaluating at A gives the claimed ordinary kernels and
cokernels. Applying the ordinary version directly gives
the wide closure, and the extension dimensions now follow
from the simultaneous construction.
