# How a summand can disappear and return

Date: 2026-12-30T22:22:01+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

## 1. Correction and statement

The auxiliary bound k−1 in [§3 of the presilting note](2026-12-30-220246-the-order-in-a-presilting-component-without-any-finiteness-of-neighbourhoods.md#3-a-bound-on-short-detours)
is false. One must allow **k**. The proof there passes
through k−1 rows to deduce a degree-one vanishing, so it
needs degrees through 1+(k−1) at the last vertex. Sections
1 and 2 of that note are unaffected. We give a stronger
statement specifying some of the arguments of the nonzero
extension groups.

Take any directed path of finite families in the
[hereditary graph](2026-12-30-161238-a-hereditary-category-is-determined-by-its-two-boundaries.md)
of an essentially small idempotent complete extriangulated
category C, Hom-finite over a commutative Artinian ring with
bilinear extensions. Write

    A = A₀ → A₁ → … → Aₖ = B,          F = ⋂ᵢ Aᵢ.

Use the extriangulated substructure in which F is kept
projective and injective. Explicitly retain the conflations
lifting every map from F to the last term and extending every
map from the first term to F. This is a substructure by
intersection of the two relative structures in the [exchange
rule](2026-12-30-210808-one-exchange-as-a-relative-syzygy.md#2-fix-n1-summands).
Write Eⁱ for its positive extensions. The statements in §2
work **also for the original positive extensions** and
indeed for any extriangulated substructure containing the
witnessing rows. No injectivity of comparison on higher
extensions is assumed.

**Return test.** For every indecomposable r in A ∩ B absent
somewhere in the interior, there are nonvanishings

    Eⁱ(r,B) ≠ 0,              Eʲ(A,r) ≠ 0,

with i,j between 1 and k inclusive. More precisely, if
r first disappears at Aₛ and is last absent at Aₜ then
i ≤ k−s+1 and j ≤ t+1.

**Two bounds on all objects of the path.** In the retained
structure every Aᵢ is contained in

    Sub(F ∪ (A ∖ B))  ∩  Q(F ∪ (B ∖ A)).                          (1)

Here and below take differences on indecomposable types and
then close under sums and summands. Sub and Q refer to the
sources of inflations into, and targets of deflations from,
finite sums. In particular for a directed cycle every object
on it inflates into and is a deflation target of sums of
members of F. The maps may have zero terms in the
extriangulated case.

For a single exchange A = R ∪ {x} → B = R ∪ {y} any
path with a third vertex and neither endpoint in its interior
must lose some r in R. Otherwise every step keeps R, so the
first nonidentity step has to be the given exchange by
uniqueness. For such a detour the return test gives nonzero
self-extensions in degrees 1 through k at both ends, and (1)
uses just F and x on the left and F and y on the right.

## 2. Following the identity of r

All the witnessing rows for the path belong to the retained
structure by the two arrow tests. Choose a row

    u → v → r,                 u,v in Aₛ,

for the first disappearance. It is nonsplit since r does not
belong to Aₛ. Thus E¹(r,Aₛ) ≠ 0. For each subsequent arrow
V → W the rows w₁ → w₀ → z at z in V give the exact segment

    Eᵈ(r,w₀) → Eᵈ(r,z) → Eᵈ⁺¹(r,w₁)

by the [positive extension sequences used in §1](2026-12-30-220246-the-order-in-a-presilting-component-without-any-finiteness-of-neighbourhoods.md#1-a-sufficient-condition-on-one-vertex).
So any nonzero group at V forces a nonzero group at W,
in the same degree or one higher. There are k−s more arrows.
This gives the first bound. Take opposites and use the last
absence to get the second.

For sharpness use the product of modules over the radical-square-zero
oriented k-cycle for k ≥ 2 and the category of modules on
1 → 2, over an arbitrary field. In the first factor take all
indecomposable projectives and one simple Sᵢ. There is an
exchange replacing Sᵢ by Sᵢ₊₁, using the [length-two projective
row](2026-12-30-210808-one-exchange-as-a-relative-syzygy.md#3-three-small-examples-over-any-field).
In the second factor take the injectives I or the projectives P.
There is a single exchange I → P. Take A and B with identical
first family and with I and P respectively as second family.
There is a direct exchange. Also move the first simple once
around its cycle, performing I → P together with the last step.
This gives exactly k nonidentity arrows with neither endpoint
in the interior, by the componentwise test for products.

The projectives in the first factor are injective too, and
successive syzygies of Sᵢ are Sᵢ₊₁, Sᵢ₊₂ and so on. Thus
the first positive self-extension degree at each endpoint is
exactly k. Indeed use the projective resolution with radical
differentials and apply Hom(−,Sᵢ). In the second factor there
are no positive self-extensions at either endpoint. This proves
sharpness even for module categories.

## 3. Eliminating the summands that return

Write D = (A ∩ B) ∖ F. In the retained structure we already
have Aᵢ ⊆ Sub A ∩ Q B by composing the first and second rows
along paths. We can omit D from both outer families.

For each r in D compose the successive deflations on the
path to obtain a deflation bᵣ → r with bᵣ in B. This map
factors through each Aᵢ, in particular one missing r. Hence
every component from a member of D is radical. Indeed an
invertible component would force r to be a summand at the
missing stage. In every source replace each member of D by
its chosen deflation, and compose. Continue until all entries
from D vanish by nilpotence of the radical on this finite
family. We can cancel the zero components, giving a deflation
onto r from B ∖ D. Thus Q B = Q(B ∖ D). The dual argument
on inflations gives Sub A = Sub(A ∖ D), proving (1).

In an exact category a nonconstant cycle therefore needs
some permanently fixed summand. The conclusion holds even
if the ambient category has no projectives or injectives.
There is also a finite obstruction test for bypasses of
bounded length in any of the settings above. For a length
bound k, enumerate proper subsets F of R. For every r in
R ∖ F both nonvanishings through degree k and both inclusions
in (1) are necessary for this choice. The number of tests
is finite. Deciding each test in the given category is a
separate question.

## Canonical implications

The corrected upper bound on the first nonzero self-extension
degree is the number of arrows of the detour, and is attained
in exact categories. The two nonvanishings apply at every
returning summand. Every path is bounded on both sides by
the fixed summands and the differences of the endpoints.
