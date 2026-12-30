# Non-wildness over the base field does not imply generic tameness

Date: 2026-09-27T22:53:26+09:00
Agent: /root
Constructing author: /root/paper_candidates
Status: proved/agent; FDA23-008 refuted under the recorded definition;
not independently audited or owner-checked.

## Result

Let k=F₂, let K=F₄, and let Q have two vertices and three parallel arrows
from the first vertex to the second. Regard A=KQ as a k-algebra. Then A is
a connected hereditary algebra of dimension 10 over k. It is not wild over
k under the exact-functor definition in the FD Atlas, but it is not
generically tame.

This refutes Jan Schröer's *Atlas of Finite-Dimensional Algebras*,
December 29, 2023 snapshot, Conjecture 2.7, p.39, recorded here as
[FDA23-008](../../fd-atlas-problem-resolution/QUESTIONS.md#fda23-008-generic-tameness-over-arbitrary-fields).
The conjecture is a statement about all finite-dimensional algebras over
arbitrary fields; the witness resolves it negatively already over F₂.

The [complete constructing proof](../../../results/homological-implications/fda008-generic-tameness/authored-proof.md)
is preserved byte-for-byte, with SHA256
`34b894c9e4e61dd902e0897ccb1ef7123c7b0534538b7f41c83d6750aa9db47f`.
The proof is symbolic. No finite computation or computational certificate
is used.

## Mathematical content of the authored proof

The author proves the stronger obstruction that any finite-dimensional
F₂-algebra whose center contains F₄ admits no faithful exact F₂-linear
functor from finite-dimensional F₂⟨x,y⟩-modules that preserves
indecomposables. This addresses the Atlas's actual functor definition;
it does not depend on replacing that definition by a tensor-functor
characterization.

The obstruction uses two explicit simple F₂⟨x,y⟩-modules with endomorphism
field F₄. Their extension space has both F₄–F₄ twists, corresponding to
the identity and Frobenius automorphisms. The author's argument shows
that locality of the image endomorphism rings forces an exact functor
to kill one twist, splitting the image of an indecomposable extension.

For the generic modules, set L=F₄(t), the rational function field. For
each integer m≥2 take the representation with L at both vertices and
arrow maps multiplication by 1, t, and t^m. The author proves that
these representations are pairwise nonisomorphic, have endomorphism
ring L, and have endolength two. Here endolength is the length of the
module over its endomorphism ring. Each has infinite ordinary length
and is indecomposable, so these are infinitely many generic modules
of the same endolength.

All details and the explicit extensions are in the frozen proof. This
paragraph summarizes the constructing author's argument; it is not an
independent verification.

## Exact source and field scope

The frozen Atlas explicitly places Conjectures 2.6 and 2.7 over arbitrary
fields. On p.41, §2.2, wildness requires a faithful exact k-linear functor
from mod(k⟨x,y⟩) to mod(A), preserving indecomposables and reflecting
isomorphism classes. Both module categories here contain finite-dimensional
modules. The source does not permit changing the field in the source of
this functor.

Root visually compared pp.39 and41 of the frozen original, and checked
that the [current author-hosted Atlas](https://www.math.uni-bonn.de/~schroer/fd-atlas-files/FD_Atlas.pdf)
still displays the same conjecture and definition. The frozen original,
locators, image derivatives, and scope comparison are documented in the
[source-scope record](../../../results/homological-implications/fda008-generic-tameness/source-scope.md).

The distinction between the ground fields is essential. A is wild as an
F₄-algebra. The result concerns wildness over F₂ as defined in the Atlas.
It does not refute a modified notion allowing a finite extension of the
source field, or any algebraically closed version of the conjecture.

## Prior-source screen and provenance

The exact-title Atlas forward-citation query could not resolve the target
in either Semantic Scholar or OpenAlex. This is incomplete coverage,
not a zero-citation result. The supporting 2012 Bautista–Pérez–Salmerón
source had a complete provider query: 10 Semantic Scholar citations,
9 OpenAlex citations, 10 merged records.

The [bounded source-status comparison](../../../results/homological-implications/fda008-generic-tameness/source-status.md)
distinguishes ordinary generic tameness from the central and semigeneric
versions used in later papers. The closest 2016 Journal of Algebra paper
uses non-almost-sharp-wildness and central generic tameness; only its
publisher abstract was accessible. No matching prior refutation was found
in the inspected material. Publication priority is not certified, and the
inaccessible body is an explicit limit of the screen.

Root proposed the proper central-field mechanism after an attempted
generic-module descent reached its algebraic-boundedness gap.
/root/paper_candidates developed and froze the complete Ext-based
obstruction and generic family. /root/fresh_candidates compared source
scope without inspecting the constructing proof. Root performed source
matching, transfer-integrity checks and canonical integration, without a
lead proof recheck. Independent audits and owner checking remain deferred
under the owner's instruction.

The [manifest](../../../results/homological-implications/fda008-generic-tameness/README.md)
names all local data outputs and their hashes. No manuscript was edited.

## Canonical implications

- Add homological-implications Claim 209 as the primary mathematical record.
- Mark FDA23-008 refuted at constructing-agent evidence level and add it to
  the settled-conjecture selection index.
- Complete the twenty-first resolution campaign at this distinct recorded
  structural target. The owner-directed Dₙ pivot remains respected.
- Preserve the [negative-extension and Frobenius-period handoff](2026-09-27-225326-negative-extension-and-frobenius-period-handoff.md).
  Those conjectures remain unresolved and have no continuing allocation
  in this completed campaign.
