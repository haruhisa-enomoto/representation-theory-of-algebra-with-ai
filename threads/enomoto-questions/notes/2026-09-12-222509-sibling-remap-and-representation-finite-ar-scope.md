# Remapping the question list after the subcat migration

Date: 2026-09-12T22:25:24+09:00
Agent: /root

Status: repository concordance and correction; inherited evidence retains its recorded status

**Further correction after proof-level OP audit:** ENO-016–017 were already
settled by the general valued factor-ladder theorem, and ENO-012–015 are now
proved from its Hom data. The present count is 27/30. See the
[finite-AR audit](../../op-invariance/notes/2026-09-12-224139-finite-ar-reconstruction-and-enomoto-question-audit.md); this supersedes the
blanket unresolved finite-AR status in the earlier remapping.

## Scope correction

The owner clarified that ENO-011–018 concern representation-finite algebras.
The initial migration instead counted answers to the unrestricted questions
in the attachment. Every counterexample in the imported AR package uses
representation-infinite algebras: wild Kronecker components for Q11–12 and
Q16–18, a product containing a wild Kronecker factor for Q13–14, and
Kronecker-based one-point constructions for Q15. None refutes the intended
representation-finite statement. The unrestricted theorem remains
proved/agent, separately from the intended questions.

The present catalog explicitly assumes representation finiteness in these
eight questions. It retains the ordinary valued translation graph with
projective/injective marks as the working input; it does not silently add
morphism spaces, mesh relations or dimension labels. No complete answer in
this input scope has been matched in this remapping. This is a repository
status, not a claim that all eight questions are open in the literature.
The representation-directed quotient/submodule theorem below is useful
positive coverage within finite type; it is not a theorem for all finite type.

The corrected count is **21 complete answers and 36 items without a complete
answer at the intended scope**, comprising 7 negative and 14 affirmative or
constructive answers. Previously reported 29/28 counts used the broader
attachment scope. Open-ended classification prompts with substantive answers
are explicitly distinguished below from wholly untreated questions.

## Concordance with migrated primary records

The comparison uses the canonical material imported by commit `7c61a48be`
from the subcat sibling. It reads present claims, relevant scope restrictions
and selected supporting notes; it does not repeat every proof audit or finite
computation from the migrated programs. Entries retain agent, literature and
finite-computation provenance. In particular, an imported source locator is
not a new source audit by this remapping.

| Questions | Primary record | What it adds and what remains |
|---|---|---|
| ENO-011–018 | [AR audit](2026-09-12-213900-ar-quiver-reconstruction-audit.md) | Unrestricted counterexamples only; no complete representation-finite answer matched. |
| ENO-016–017 | [op-invariance:14](../../op-invariance/CLAIMS.md#14-representation-directed-graded-op) | For basic representation-directed algebras over an algebraically closed field, the module-labelled AR-word model describes quotient/submodule-closed families by greedy supports. This supplies positive family-level input; passing from an unlabelled valued graph to these coordinates is not asserted here. |
| ENO-022, 029, 050–051 | [relative-program](../../relative-program/LEDGER.md), [td-interpolation](../../td-interpolation/LEDGER.md) | Finite exact deflation/inflation geometries, defect-support exact-structure cubes, relative torsion interpolation and scoped cover results. These address the exact-category direction but do not establish an unrestricted exact-category τ-tilting theory or replace the higher n-exact theorem. |
| ENO-033–034 | [wide-sperner](../../wide-sperner/LEDGER.md), claims 1, 4–5, 9–10, 34–35 | Exact rank symmetry/unimodality, Boolean-core fibers, family proofs and separately scoped finite certificates. Endpoint Hall is an equivalent formulation of the strong-Sperner target, not a solution. The standing campaign concerns representation-finite algebras; the webpage question is wider. |
| ENO-035–036 | [wide-sperner](../../wide-sperner/CLAIMS.md), claims 1 and 23–26 | Wide-rank and degree structure in the stated finite scopes. This does not settle the requested τ-infinite or left-finite structure in general. |
| ENO-038 | [image-closed](../../image-closed/LEDGER.md), [type-A program](../../type-a-pretorsion-combinatorics/LEDGER.md) | Related interval/Coxeter models classify image-closed categories; they are not a full wide-category surface model for arbitrary gentle algebras. |
| ENO-039–041 | ce-ke-t-structures:45–46,135,140 | For representation-finite A, downward ICE degree is at least the full Ext-progenerator summand count; equality is characterized by irredundancy of the zero intersection of lower neighbors. The claim also gives principal-interval topology and more general conditional scope. CE covers and ICE covers must be distinguished. General algebra-class classification in Q41 remains open. |
| ENO-004, 045–047 | ce-ke-t-structures:10,33–34 | Functorially finite CE categories have finite full Ext-progenerators and Ext-injective cogenerators; dual KE results apply over the opposite algebra. These are extra-closure subcases, not the arbitrary extension-closed question. The Auslander thread still owns the general finiteness/equality problems. |
| ENO-048 | [image-closed:60–63](../../image-closed/CLAIMS.md#60-theorem-en-extremal-normalization-and-compatible-normal--conormal-classification), CE/KE | Substantial answers already exist: compact image-closed categories via extremal modules or normal/conormal pairs, all such categories in finite type, and CE/KE relative-torsion and finite-module classifications. This open-ended prompt is addressed, not exhausted. |
| ENO-049 | [image-closed:35](../../image-closed/CLAIMS.md#35-theorem-roof-closure-cube) | The existing Enomoto–Sakai source match identifies IE categories as T∩F for an independent torsion/torsion-free pair, without heredity. This is general categorical coverage; it must not be conflated with interval hearts or a unique module parametrization. No complete stronger nonhereditary classification is claimed here. |
| ENO-052–053 | [grothendieck-monoid-cancellation:4](../../grothendieck-monoid-cancellation/CLAIMS.md#4-representation-finite-hereditary-extension-closed-subcategories-are-dimension-vector-monoids) | Already proved/agent for every representation-finite hereditary finite-dimensional algebra over every field, including nonsplit species, and every extension/summand-closed subcategory. It subsumes the mail's Dynkin dimension-monoid theorem. The mail's finite root/binomial presentation remains an additional description in its audit note. |
| ENO-052–054, related extensions | [grothendieck-monoid-cancellation](../../grothendieck-monoid-cancellation/CLAIMS.md), claims 1, 5–11 | Earlier exact reducedness source, Nakayama freeness, arbitrary-field representation-finite radical-square-zero theorem, finite cancellation criteria and explicitly bounded computations. General representation-finite torsion(-free) cancellation remains open. |

The other items retain the earlier exact mappings to homological, brick and
Auslander records. No additional complete answer is inferred merely because
an adjacent migrated program exists. In particular Q41 remains unresolved;
the earlier conversational phrase “Q39–43” should have excluded Q41.

## Claim ownership and evidence preservation

The Enomoto catalog now cites the primary hereditary-monoid and reducedness
claims instead of duplicating them. The radical-square-zero Nakayama theorem
also already appears as wide-sperner:10; its precise all-field path/cycle proof
from the mail is linked from that primary record. The remaining Enomoto
claims are renumbered consecutively. Historical audit notes retain their
original statements, with an explicit scope-correction pointer on the initial
migration and AR audit.

The mail's absent small-Nakayama and E₆ verification files remain absent from
its evidence package. Different migrated Boolean certificates do not certify
those exact assertions. The wide-Sperner ledger's excluded dataset and
withdrawn routes are not admitted as supporting evidence.

## Canonical implications

- Correct the AR questions and statuses, counts and thread index together.
- Add the migrated primary records to the question-by-question status map.
- Consolidate duplicate claims without deleting their proof notes.
- Preserve all existing campaign scopes, priorities, exclusions and park states.

No new algebra computation, data output, proof campaign or manuscript edit
was performed.
