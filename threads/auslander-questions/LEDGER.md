# Thread: Maurice Auslander questions and conjectures

Status: active
Active mode: AUS-036 mandate fulfilled. Both finiteness assertions fail over every field.
Last updated: 2027-01-01T09:46:59+09:00 by Codex
Claim catalog: [CLAIMS.md](CLAIMS.md)
Question catalog: [QUESTIONS.md](QUESTIONS.md), AUS-001–AUS-078
Status audit: [STATUS.md](STATUS.md)
Corpus: [CORPUS.md](CORPUS.md), [CORPUS.json](CORPUS.json)
Active state: [Auslander pool campaign](POOL-CAMPAIGN.md); [separate union campaign](../auslander-reiten-smalo-book-problems/UNION-CAMPAIGN.md)
Shared conventions: PROJECT-FOUNDATIONS.md
Enomoto question-list crosswalk: [Enomoto questions](../enomoto-questions/LEDGER.md)

## Preprojectives and minimal Wedderburn projectives

[Claim 93](notes/2026-12-31-220811-classifying-strong-preprojectivity-by-paths-acting-on-tops.md) answers the classification part of
[AUS-051](status/AUS-051.md) by vanishing on module tops along
paths at the successors of projectives. The criterion uses no
preprojective partition as input. Its sequence of finite tests has
no asserted uniform stopping bound. [Claim 94](notes/2026-12-31-220811-a-canonical-ideal-test-for-minimal-wedderburn-projectives.md) answers
[AUS-057](status/AUS-057.md) for arbitrary rings by a canonical
ideal, with a depth test in the commutative Noetherian case.
[Claim 95](notes/2026-12-31-220811-minimal-wedderburn-projectives-in-orders-over-a-complete-local-base.md) gives the order criterion. All three
are proved/agent.

## Tor rigidity

[Lichtenbaum's theorem](notes/2026-12-31-222002-lichtenbaum-on-regular-local-tor-rigidity.md) settles AUS-065 and the regular
local part of AUS-066 for all finite modules. [Claim 97](notes/2026-12-31-222002-tor-rigidity-via-first-extensions-and-stable-hom.md)
gives a first-extension test in the general Noetherian local case,
without a uniform finite bound on the test modules.

## Catalog review

The [review of all 78 entries](notes/2026-12-30-200629-field-scope-and-approximation-criteria-in-the-auslander-catalog.md) records the field restrictions and source matches. The [status table](STATUS.md) links to each dossier. [AUS-030](status/AUS-030.md) has a tilting criterion over every Artin algebra by Huard–Smith. For [AUS-048](status/AUS-048.md), a grading on one side or radical fourth power zero suffices under the stated field and linearity hypotheses. General stable counting remains open.

## Relative counts

[AUS-026](status/AUS-026.md) holds when A and End_A(T) are split over the base field, hence over every algebraically closed field in any characteristic. The relative injectives of the contravariantly finite resolving category ^⊥T are add T, so [resolving-pic:148](../resolving-pic/CLAIMS.md#148-resolving-projectiveinjective-counting-over-split-pairs) gives ν(T)=ν(A) without any bound on injective dimension.

[AUS-028](status/AUS-028.md) has exactly ν(A) Ext-injective types for split pairs, counted on the completion of T. For [AUS-037](status/AUS-037.md) the source conventions include summand closure. [Finiteness of either count](../resolving-pic/notes/2026-12-27-160559-when-relative-projectives-have-a-generator.md) supplies both exact generators. Resolving-pic:154 gives equality when their endomorphism algebras are split, in particular over every algebraically closed field. The Artin case remains open.

## Finite Cohen–Macaulay type

[AUS-060](notes/2026-12-23-152221-the-icm-classification-of-finite-cohen-macaulay-type.md) has necessary and sufficient criteria in every dimension and characteristic by [hexagon:2612.01446v1](https://hexagonmath.org/2612.01446v1), a preprint declaring no human author and partial human understanding. [Claim 90](notes/2026-12-23-152221-finiteness-by-rank-in-the-non-gorenstein-classification.md) weakens the finiteness hypothesis in its non-Gorenstein argument.

## Lattice relations

[AUS-059](status/AUS-059.md) has a [positive answer if the syzygy matrix has no eigenvalue −1](notes/2026-12-23-150101-almost-split-relations-and-the-lengths-of-coherent-functors.md) and [finiteness at each rank in general](notes/2026-12-23-150101-almost-split-relations-force-discreteness-of-lattices.md). The rational relation hypothesis suffices. [Claim 91](notes/2026-12-23-152221-almost-split-relations-over-orders-of-dimension-one-and-two.md) proves finite type for all orders in base dimensions at most two. [Claim 92](notes/2026-12-23-153057-finitely-many-lattices-in-each-rank-after-completed-strict-henselization.md) covers commutative orders over perfect residue fields. Discreteness in Claim 88 holds even after completed strict henselization. The general case in higher dimension remains open.

## Representation dimension for additive categories

[AUS-009](status/AUS-009.md) has a constructive answer. [Claim 85](notes/2026-12-23-143843-representation-dimension-without-an-exact-structure.md) minimizes the two projective dimension bounds for a fully faithful pair of Hom functors. The [many-object version](notes/2026-12-23-143843-representation-dimension-with-many-objects.md) also respects arbitrary direct sums.

## Finite triangular type

[AUS-015](notes/2026-12-23-143231-finite-triangular-type-from-radical-matrices.md) now has a bounded radical-matrix characterization in full Artin scope. It uses the explicit bounds of [BTII Claim 19](../brauer-thrall-ii-simpler-proof/notes/2026-12-23-143231-an-explicit-uniform-bound-in-finite-type-over-an-artinian-base.md). The earlier classification over algebraically closed fields retains its literature credit.

## Graph criteria

[The two finite AR criteria](notes/2026-12-23-122841-ext-semisimplicity-and-partition-lengths-on-the-ar-graph.md) answer AUS-052 and AUS-055 for Artin algebras in their respective scopes. The former compares the minimum heights from simple quotients and subobjects. The latter excludes infinite type and uses singleton deletions on the finite graph to find every failure at C,S. They use both valuations and no standardness assumption.

## Relative translation

[Kleiner’s Theorem 2.3 and Corollary 2.4](notes/2026-12-23-122416-kleiners-construction-of-relative-ar-translation.md) answer AUS-038 in full. Apply an approximation to the ambient translate and keep the unique summand detected by Ext¹ against the given end.

## Paths from projectives

[AUS-049](status/AUS-049.md) follows in full Artin scope from [ARS Claim 14](../auslander-reiten-smalo-book-problems/notes/2026-12-23-121533-endolengths-in-infinitely-many-ar-components.md). No nonzero-composite assumption is required.

## Gorenstein symmetry

[AUS-021](status/AUS-021.md) is refuted over every field by [Gorenstein symmetry, claim 255](../gorenstein-symmetry-counterexample/CLAIMS.md#255-gorenstein-symmetry-fails-over-every-field) (proved/literature).

## Homological counterexamples

Over every field, [one algebra of infinite dominant dimension](notes/2026-12-30-200629-field-scope-and-approximation-criteria-in-the-auslander-catalog.md#one-algebra-of-infinite-dominant-dimension) refutes AUS-018, 019, 023, 033 and 035. The [integral augmentation](status/AUS-020.md) also gives a [fixed simple with unbounded last Ext degree](status/AUS-024.md).
[Representation-at-infinity Claim 137](../representation-at-infinity/CLAIMS.md#137-auslanders-vanishing-condition-on-a-fixed-ring-of-length-nine)
now gives a commutative counterexample over every field on one ring of length nine. These are proved/agent. [AUS-022](status/AUS-022.md) now has proved/literature evidence over every field by taking the opposite of the Gorenstein symmetry example.

The every-field agent examples for [AUS-025](status/AUS-025.md) and [AUS-029](status/AUS-029.md) have finite global dimension. Their separate literature witnesses over ℂ and the [October comparison](notes/2026-10-12-164854-three-catalog-status-and-remaining-questions.md) retain their original scope.

## Paper attribution — 1 October 2026

Recent papers give restricted ARC results for quantum complete intersections and Igusa–Todorov algebras, relevant to AUS-020. The Enomoto–Marczinzik global equivalences do not settle universal ARC.

Statement and version comparisons: [arc](../homological-implications/notes/2026-10-01-230025-recent-paper-attributions.md#arc); [equivalences](../homological-implications/notes/2026-10-01-230025-recent-paper-attributions.md#equivalences). Proofs were not audited in this update.

## Owner direction

Owner direction (2026-11-26, following the check of the AUS-036 settlement and a list of six potential applications across threads, where Application 6 was the reusable word-reversal commutative local `J^3 = 0` embedding), verbatim:

> Application 6 looks interesting! Could you explore that direction?

Interpretation (agent): directed investigation of the word-reversal embedding into commutative split local algebras with `J^3 = 0` and `dim J^2 = 3`—its exact-subcategory, Grothendieck-monoid, `(JHP)`, and Ziegler-spectrum universality, cross-thread reductions and fixed-algebra separations, higher-`Ext` boundaries, and matrix-size thresholds. No new thread or standalone campaign is created.

The [November 26 mandate](AUS-036-CAMPAIGN.md#november-26-mandate) renews the fixed target in its rigid-subcategory form. A proof for all finite-dimensional algebras over one field or a counterexample with both approximation properties resolves it.

The November 8 [Tang-method campaign](TANG-METHOD-CAMPAIGN.md) records
the first mandate completed by the refutation of AUS-006 and
the owner's pause of the renewed mandate on November 8. Its
substantive AUS-014 target remains paused.

On October 12 the owner explicitly requested a positive attack on AUS-036.
This was the directed target within the existing pool; no new
standalone full-resolution campaign is asserted. The general assertion
remains the target, and a conditional criterion does not complete it.
The existing algebraically closed field scope is sufficient for allocation;
the new conditional proof holds over every field. AUS-010's prior results
are retained; its later external refutation changes mathematical status,
not this owner-selected allocation.

On October 5 the owner selected AUS-010, representation dimension of
corners, for the preceding attack within this pool. The partial proofs
below hold over every field; the inequality is now externally refuted.

The owner now restricts this goal to the existing numbered Auslander
pool, AUS-001–AUS-078. Do not create or normalize additional questions
as campaign targets. This supersedes the earlier permission to select
uncatalogued source leads. The algebraically closed field restriction,
exclusion of settled questions, and autonomous pivots within the
existing pool remain in force. The newly extracted projective-quotient
converse was dropped before any catalog entry or durable claim was made.

After AUS-078, the owner requested another Auslander problem.
The renewed goal is unbudgeted and permits autonomous selection
and pivots among unresolved original questions for finite-dimensional
algebras over algebraically closed fields. Previously resolved
originals, including AUS-078, and field-vacuous questions are excluded.

After AUS-077, the owner requested another Auslander problem. The
unbudgeted goal and autonomous selection and pivot authority continue
for finite-dimensional algebras over algebraically closed fields.
All previously resolved originals, including AUS-077, are excluded.
A complete proof or certified counterexample to another eligible
original question is required.

After AUS-076, the owner restricted the new pool goal to substantive
questions about finite-dimensional algebras over an algebraically
closed field. Selection and pivots remain autonomous and unbudgeted.
Questions already settled or vacuous under this restriction are
ineligible. The general Artinian-ring Coxeter lead was dropped.
The autonomous selection subsequently moved from AUS-035 to the
original Green-ring resolution question AUS-077, now resolved at
the stated field scope.

After AUS-075, the owner requested another Auslander question. The
unbudgeted goal with autonomous selection and pivots is fulfilled
by the distinct original existence question AUS-076.

After AUS-074, the owner requested another fresh unbudgeted goal
with autonomous selection and pivots. The new goal is fulfilled by
the distinct original trace-uniqueness question AUS-075.

After the AUS-073 handoff, the owner requested another fresh
unbudgeted goal with autonomous selection and pivots among unresolved
original Auslander questions. This goal is fulfilled by AUS-074.

After the AUS-072 handoff, the owner again requested a fresh
unbudgeted goal and the next Auslander questions. Autonomous
selection and pivots remain authorized, excluding all already
resolved originals. This goal is fulfilled by AUS-073 below.

After the AUS-071 handoff, the owner requested another fresh goal
and the next Auslander questions. The unbudgeted free-choice mandate
continues, excluding all already resolved entries, including AUS-012,
AUS-041, AUS-042 and AUS-071. The new attack answers the distinct
original composition-factor inheritance question, now AUS-072.

After the AUS-012 resolution, the owner requested a fresh goal to attack
the next Auslander questions. The renewed unbudgeted goal is to resolve
another unresolved entry, with autonomous selection and pivots and no fixed
problem. AUS-012 was excluded from the new allocation. The subsequent
construction strengthened the already recorded refutations of AUS-041
and AUS-042; it did not resolve another unresolved original entry.
The [completion correction](notes/2026-09-12-102049-clarify-source-scope-and-correct-pool-completion.md)
preserves that result and withdrew the premature completion claim.
The subsequent AUS-071 counterexample now answers an additional
original source question and fulfills the renewed goal.

On September 12 the owner replaced the fixed AUS-036 goal with an
unbudgeted goal to resolve a problem from the Auslander pool, expressly
allowing autonomous selection and pivots when an attack stalls.
The [pool campaign](POOL-CAMPAIGN.md) records this mandate and its AUS-012
resolution. AUS-036 was then unresolved and was no longer the required target. This session selected and resolved AUS-012 by an agent proof. The separate union session retains its own allocation.

On September 11 the owner selected AUS-036, finiteness of relative
projectives and injectives, for a directed attack after reviewing the
homological + Auslander pool. This investigation does not replace the
separate three-source union session's allocation or resume AUS-047.

The owner then upgraded AUS-036 to a full-resolution goal and expressly
allowed any useful field assumption, including an algebraically closed
field, F₂ or C. There is no token budget. The
[campaign contract](AUS-036-CAMPAIGN.md) records the exact scope: a
positive solution must cover all algebras and subcategories over the
chosen field, or a negative solution must provide a genuine infinite
relative family with all hypotheses proved. Class theorems and
construction obstructions did not complete that fixed-target goal.

The owner requested a pivot away from AUS-047 on September 10 because
it was taking too long. The union has since moved to its current Auslander + ARS + brick-related
selection; the old FDA23-066 attack is no longer current. AUS-047 remains
unresolved, with its partial results retained and no ongoing attack here.
See the [current union state](../auslander-reiten-smalo-book-problems/ACTIVE.md).

On 2026-09-07 the owner requested all Maurice-Auslander-authored and coauthored papers from the Benson collection, a dedicated list of Auslander-related conjectures and problems with their present status, organized like the FD Atlas question catalog, and enlargement of the existing campaign pool. This authorizes the new thread and its source/status work. The pool is now FD Atlas + ARS + homological implications + bricks + Auslander questions. The common mandate and prior exclusions remain in the ARS thread.

## Present state

**[AUS-036](status/AUS-036.md) is refuted over every field.** The [original construction](notes/2026-11-26-050423-infinite-functorially-finite-rigid-tubular-product-family.md) over ℂ and the algebraic numbers extends by [self-orthogonal-pathologies:115](../self-orthogonal-pathologies/notes/2026-12-05-013741-one-and-two-sided-rigid-approximations-over-arbitrary-fields.md) with t=2. The tubular tensor square has dimension 256 outside characteristic two and 625 in characteristic two. Both approximations hold and all internal extensions split, so both relative counts are infinite (proved/agent, no independent audit or owner check).

For Iyama’s finite-type question, the symmetric trivial extension of the tubular tensor square admits an infinite 2-precluster tilting subcategory over ℂ and the algebraic numbers. [Neither algebra admits a 2-cluster tilting subcategory in characteristic zero](../fd-atlas-problem-resolution/notes/2027-01-01-004731-rigid-presentations-and-points-on-kummer-surfaces.md) (fd-atlas-problem-resolution:104, proved/agent). For each prime field a different algebra has actual infinite 2-cluster tilting subcategories and none of finite type over every algebraic extension, including [the rationals](../fd-atlas-problem-resolution/notes/2027-01-01-021652-infinite-two-cluster-tilting-over-every-algebraic-extension-of-the-rationals.md) and [finite fields](../fd-atlas-problem-resolution/notes/2027-01-01-020651-infinite-two-cluster-tilting-over-every-algebraic-extension-of-a-finite-field.md). [No transcendental extension](../fd-atlas-problem-resolution/notes/2027-01-01-021710-a-curve-of-positive-genus-obstructs-rigid-presentations-after-adjoining-one-parameter.md) works for those examples (fd-atlas-problem-resolution:107, proved/agent). [Claim 108 there](../fd-atlas-problem-resolution/notes/2027-01-01-023236-rigid-generation-and-the-number-of-independent-parameters.md) relates approximation sizes to ordinary Oppermann dimension. [Claim 109 there](../fd-atlas-problem-resolution/notes/2027-01-01-024349-infinite-two-cluster-tilting-over-rational-function-fields.md) gives new examples using marked transcendence bases, covering all finitely generated fields together with 107.

[Claim 69](CLAIMS.md#69-representation-dimension-can-exceed-global-dimension-plus-two)
refutes AUS-006: representation dimension need not be at most global
dimension plus two. The radical-quotient endomorphism algebra C_L of
Tang's B_L has gldim C_L≤L and repdim C_L≥2L−1 over every field.
The [proof](notes/2026-11-08-111116-tang-adr-counterexamples-to-the-global-dimension-bound.md)
transfers Tang's projective/injective parameter detector; L=4 gives a
counterexample and the excess is unbounded. This completes the separate
Tang-method mandate, with proved/agent evidence, not independently audited
or owner-checked. Publication priority is uncertified. Tang also proves these inequalities over algebraically closed fields of characteristic two. [Part I audit](../fd-atlas-problem-resolution/notes/2026-12-04-235711-tang-eight-counterexamples.md#i-auslanders-inequality)

The [prescribed-slope construction](notes/2026-11-26-045856-tubular-approximations-at-an-irrational-slope.md) gives a countably infinite functorially finite subcategory of a tubular algebra with separately exceptional indecomposables, and a countably infinite functorially finite subcategory of the three-arrow Kronecker algebra. Over ℂ the [endofinite theorem](notes/2026-11-26-044156-countable-approximation-categories-exclude-every-generic.md) implies that Def R for the counterexample contains no generic module and that its coherent functor category has undefined Krull–Gabriel dimension. Claim 65 shows that a finite list of coherent tests forcing Ext¹(R,−)=0 cannot exist for this R.

Over each field, the full AUS-036 question reduces to commutative split local algebras with radical cube zero and three-dimensional radical square. The radical can be a sum of two square-zero ideals. The tubular counterexample therefore gives a commutative split local counterexample over every field. For split local algebras with radical cube zero, rigidity alone gives finite type if the multiplication map (J/J²)⊗(J/J²)→J² has image or kernel of dimension at most two. This covers all such algebras with at most two generators. A separate two-simple construction retains self-injectivity and Loewy length four. [Commutative reduction](notes/2026-11-26-033857-commutative-local-algebras-retain-rigid-approximation-categories.md) · [Quadratic products](notes/2026-11-26-031955-finiteness-for-radical-square-pencils-over-every-field.md) · [Quadratic relations](notes/2026-11-26-035143-quadratic-relations-bound-rigid-families.md) · [Self-injective reduction](notes/2026-11-26-024934-two-simple-algebras-retain-rigid-approximation-categories.md)

[Claim 81](CLAIMS.md#81-exact-subcategory-universality-the-degree-two-ext-wall-and-matrix-thresholds-for-word-reversal-commutative-local-algebras) establishes the broader categorical scope and boundaries of the word-reversal commutative split local reduction (`J³=0`, `dim J²=3`): although any such `C` is τ-tilting finite (`brick(C)={k}`, `tors=wide=ice=ce=ke={0,mod C}`), has `Findim(C)=0`, and satisfies `ARC(C)` unconditionally by Huneke–Şega–Vraciu, multiplication by `q∈J²` gives an exact retraction `E(Mod Δ)→Mod Δ` with cube-zero kernel ideal `I` of finite-module dimension `(2r+1)(dim M)(dim N)`, `W=E(mod Δ)` is functorially finite and constructible with `Def(W)=E(Mod Δ)` and Ziegler homeomorphism `Zg(Δ)→Zg(Def W)`, and `U↦add E(U)` is a lattice isomorphism `ext(mod Δ)→[0,W]⊆ext(mod C)` preserving approximations, conflations, relative projectives/injectives, progenerators/cogenerators, intrinsic simples, Grothendieck monoids, and `(JHP)`. Thus `AUS-037` (`ENO-047`), `ENO-004`, and the infinite-type counting converse (`|simp|=|P|⇒JHP`) reduce equivalently to such commutative split local algebras, while fixed-algebra subcategory `Proj=Inj` (`ENO-002`) fails inside `mod C` despite `ARC(C)` and `FDC(C)` holding. Conversely, for `b≥5` (automatic for `Δ=M_l(Λ)`, `l≥3`), `dim Ext^k_C(E(M),E(N))` grows exponentially in `k≥2` for all nonzero `M,N`, blocking 2-rigidity and self-orthogonality; `M₂` admits no word-reversal discriminator, `M₃` is the sharp threshold via `ts−s²−t²=0`, and `M₄(R_fp)` embeds `Mod(R_fp)` as a constructible Ziegler-clopen subcategory for any finitely presented two-generated `R_fp` (disjoint from `mod C` for `R_fp=A₁(k)` in characteristic zero). [Proof](notes/2026-11-26-091814-word-reversal-commutative-local-universality-and-degree-two-wall.md)

For two ideals I,J with IJ=0, the finite-type question for a rigid approximation category is detected by the two images X/XI and ann_X J. Over ℂ this covers split local algebras with radical fourth power zero and at most two radical generators. In the commutative reduction a counterexample needs at least three generators modulo each square-zero ideal, hence at least six in total. Uniform approximations also exist on both sides of every rational one-parameter family over uncountable algebraically closed fields. [Quotient and parameter theorems](notes/2026-11-26-043300-uniform-approximations-for-quotients-and-parameter-families.md)

For quadratic bound quiver algebras, fixing the separated arrow representation determines every rigid module. A Dynkin separated quiver suffices for finiteness without approximations over every field. Euclidean components also suffice with both approximations over ℂ. With long relations, a chain of oriented squares with relations only from its source to its sink retains the full AUS-036 problem over each field. [Gluing theorem and complete-path construction](notes/2026-11-26-042219-quadratic-relations-and-separated-arrow-representations.md)

[Claim 72](CLAIMS.md#72-two-approximations-control-rigid-summands-of-extensions) proves AUS-036 over every field when the extension dimension of mod A or the Rouquier dimension of Dᵇ(mod A) is at most one. [Higher rigidity with just one approximation property](../fd-atlas-problem-resolution/notes/2027-01-01-024515-higher-rigidity-and-finite-type-in-bounded-extension-layers.md) gives finiteness over n extension layers for categories with internal Ext zero through degree n−1 (fd-atlas-problem-resolution:110). In a three-layer counterexample from Claim 34 both dimensions must be exactly two. The two almost split maps at almost every rigid indecomposable would give a nonzero second extension factoring through the middle radical layer. [Proof](notes/2026-11-26-021337-rigid-summands-of-two-step-extensions.md)

A counterexample in any field descends, after algebraic extension, to the algebraic closure of a finitely generated field over the prime field. The question over ℂ is equivalent to the question over the countable algebraic closure of ℚ(t₁,t₂,…). [Field theorem](notes/2026-11-26-022134-fields-of-definition-for-rigid-approximation-categories.md)

AUS-036 holds for the Beilinson algebra of the projective plane over every field and for its geometric Morita forms. For the split algebra, approximations at one rational point module and its first two syzygies and cosyzygies suffice. Its rigid families have unbounded finite counts already over ℂ. For higher representation-tame algebras, sparse preprojective and preinjective families face separate approximation obstructions. [Every-field Beilinson theorem](notes/2026-11-26-023047-beilinson-finiteness-over-every-field.md) · [Higher preprojectives](notes/2026-11-26-014330-approximation-obstructions-for-higher-preprojectives.md) · [All fields for full families and the two perpendicular equalities](../fd-atlas-problem-resolution/notes/2027-01-01-025245-higher-representation-tame-algebras-exclude-the-two-perpendicular-equalities.md) (fd-atlas-problem-resolution:112)

The [Tang proof audit](notes/2026-11-08-095246-tang-corner-audit-and-consequences.md) accepts the every-field family with
repdim A_L=L+1 and repdim(eA_Le)=2L−1, refuting the projective and
injective inequalities in AUS-010 ([Claim 66](CLAIMS.md#66-frobenius-algebras-with-corners-of-larger-representation-dimension)).
Its L=3 corner also refutes substantive AUS-005: repdim B₃=5 whereas
repdim(B₃/rad² B₃)=3 ([Claim 68](CLAIMS.md#68-removing-the-last-radical-layer-can-lower-representation-dimension-by-two)).
The main theorem is proved/literature after agent audit; the latter
consequence is proved/agent, not owner-checked.

The preceding [AUS-010 attack](notes/2026-10-05-234129-corners-preserve-oppermann-lower-bounds.md)
remains valid: [Claim 63](CLAIMS.md#63-oppermann-lower-bounds-ascend-from-idempotent-corners)
now gives [Odim(eAe)≤Odim(A)](notes/2027-01-01-022852-detecting-oppermann-lattices-on-the-diagonal.md#rational-families-and-corners) itself, and
[Claim 64](CLAIMS.md#64-torsionless-finiteness-descends-to-idempotent-corners)
gives the torsionless-finite positive case. Combining the lattice
bound with Tang's ordinary-Ext family gives Odim(B_L)=L−1, so the
gap repdim(B_L)−Odim(B_L)−2=L−2 is unbounded
([Claim 67](CLAIMS.md#67-unbounded-gaps-in-the-ordinary-oppermann-lower-bound), proved/agent).
[Claim 98](notes/2027-01-01-022852-detecting-oppermann-lattices-on-the-diagonal.md) tests ordinary Oppermann lattices by a finite module on the diagonal. The simple-only test for a fixed lattice fails even in characteristic zero. Odim is invariant under separable field extension.
The stronger corner lower bound is detected over End(B_L⊕DB_L),
not ordinary Ext over B_L. The same construction strengthens the
already-refuted square-zero quotient question with unbounded gaps.

The [catch-up and evaluation of recommended questions](notes/2026-09-12-203803-existing-attacks-and-evaluation.md)
locates prior work across the pool and owning threads. It distinguishes actual
obstructions from unsuccessful constructions and equivalent-strength reductions.
This report makes no new mathematical claim, changes no allocation or parked
status, and does not complete the renewed goal.

The preceding pool attack's [AUS-014 transfer note](notes/2026-09-12-200350-an-exactness-obstruction-in-the-auslander-triangular-comparison.md)
proves a conditional transfer criterion and records two generator
obstructions at n=4, valid over the algebraic closure of F₂. Neither
the enlarged triangular generator nor its image with the injectives
has endomorphism global dimension at most four. This rules out those
constructions; it does not determine representation dimension or
resolve AUS-014. The next attack needs a different generator or route.
The new outputs are `data/auslander-questions/aus014-transfer/generator-obstructions.json`
and `data/auslander-questions/aus014-transfer/source-citations.json`;
the citation lookup is incomplete.

[The span of nonsurjections](notes/2026-12-30-200629-field-scope-and-approximation-criteria-in-the-auslander-catalog.md#the-scope-of-the-test-for-aus-078) gives an Artin criterion for [AUS-078](status/AUS-078.md) and finite enumeration over finite rings.
[Claim 62](CLAIMS.md#62-a-determinantal-criterion-for-minimal-extension-classes)
answers the distinct general minimal-extension question AUS-078
in effective form for finite-dimensional algebras over algebraically
closed fields. It identifies all classes splitting over every
proper submodule with the linear part of a determinantal ideal's
radical. The [proof](notes/2026-09-12-185521-a-determinantal-criterion-for-minimal-extension-classes.md) also gives a purely linear criterion for multiplicity-free tops;
for simple-top V, existence is equivalent to V being a quotient
of Tr DA. Twelve QPA/Singular checks supplement the general proof.
This is proved/agent, without owner checking or a priority claim.
It completes the preceding pool goal in this effective sense; no
structural classification of all indecomposables is asserted.

[Claim 61](CLAIMS.md#61-a-periodic-projective-resolution-over-the-green-ring)
answers AUS-077 for every algebraically closed field of characteristic
p and finite group with Sylow p-subgroup of order p. The
[proof](notes/2026-09-12-183107-a-periodic-projective-resolution-over-the-green-ring.md)
continues Auslander–Carlson's two maps to an explicit projective
resolution with a two-periodic positive-degree tail. Its terms have
rank one and it is locally minimal wherever the ordinary Grothendieck
ring is nonprojective over the split ring.
This is proved/agent and completes the preceding free-choice goal.
Arbitrary nonsplitting fields, owner checking and publication priority
are not certified. Both citation providers completed the source query.
[AUS-015](status/AUS-015.md) has both the earlier field classification and the Artin criterion above.

[Claim 60](CLAIMS.md#60-relative-projective-exhaustion-and-detection-of-simples)
proves AUS-035 for representation-finite algebras over an algebraically
closed field and reduces the finite-Ext-projective case to detection
of simple modules over End_A(T). The [proof note](notes/2026-09-12-180931-relative-projective-exhaustion-and-simple-detection.md)
records the generalized Nakayama special case and the then-remaining
representation-infinite obstruction. Its positive theorem and detection
criterion remain valid. [AUS-035](status/AUS-035.md) fails in general. The preceding pool goal was completed by AUS-077.

[Claim 59](CLAIMS.md#59-semilocal-rings-with-projective-summands-outside-the-radical) answers AUS-076 affirmatively.
There are connected semilocal rings, finite over their noetherian
centers, whose left ideals outside the radical have nonzero
projective direct summands, although the rings are neither
semiperfect nor left hereditary. Their left global dimension is two.
The [proof](notes/2026-09-12-174725-semilocal-rings-with-projective-summands-outside-the-radical.md) checks the exact original scope in *Comments
on the functor Ext*. Evidence is proved/agent; publication priority
and owner checking remain uncertified. Wiedemann's existing order
decomposition counterexample was excluded during selection.

[Claim 58](CLAIMS.md#58-auslanderrim-trace-uniqueness-and-the-frobenius-condition)
refutes AUS-075: the proposed Auslander–Rim trace need not be unique,
even for a three-dimensional commutative local algebra over a field.
The [proof](notes/2026-09-12-172754-nonunique-auslander-rim-traces-and-the-frobenius-criterion.md) classifies all such traces on free square-zero
extensions and proves that uniqueness for finite-dimensional commutative
algebras is equivalent to the Frobenius condition. Evidence is proved/agent;
publication priority and owner checking remain uncertified. Both source
citation providers completed the DOI query. The *Comments on the functor
Ext* submodule question is excluded by Huang's 2007 counterexample.

[Claim 57](CLAIMS.md#57-traces-of-radical-endomorphisms-without-a-domain-hypothesis)
answers the original AUS-F033 trace question, now AUS-074. For every
commutative noetherian local S₂-ring (S,m) and finite S₂-module M
free in codimension at most one, every S-linear functional on
End_S(M) sends its Jacobson radical into m. The domain hypothesis
can be removed, even for nonreduced S. The [proof](notes/2026-09-12-132623-traces-of-radical-endomorphisms-without-a-domain-hypothesis.md) is
proved/agent and completes the goal requested after AUS-073.
OpenAlex pagination completed; Semantic Scholar failed with HTTP
429. Publication priority and owner checking are uncertified.
Zimmermann's explicit Coxeter-duality settlement excludes that
historical lead from new allocation; see the reading audit.

[Claim 56](CLAIMS.md#56-real-cyclic-quotients-realize-the-valued-end-loop) answers the retained
AUS-F032 diagram question, now AUS-073, affirmatively at every
chain length. The real surface R_n=ℝ[[x,y,z]]/(x²+y²−z^(2n+1))
has precisely the valued AR chain of ranks 1,2,…,2 with first
edge (2,1) and a terminal loop. The [proof](notes/2026-09-12-130621-real-cyclic-quotients-realize-the-valued-end-loop.md)
classifies all reflexives and constructs their almost split maps
from equivariant Koszul complexes. This is proved/agent, using
classical singularities and representation graphs with no novelty
claim. Both source citation providers completed; priority remains
uncertified. It completes the fresh goal requested after AUS-072.
The reading audit also corrects the source title and excludes the
already answered *Stable module theory* Ext² question.

[Claim 55](CLAIMS.md#55-a-proper-kronecker-quotient-can-lose-all-nine-local-properties)
refutes all nine local inheritance assertions in the retained AUS-F037
passage, now AUS-072. Over every algebraically closed field, a Kronecker
preprojective M of dimension (2,3) has a proper regular quotient N of
dimension (2,2). M satisfies all nine properties and N satisfies none,
including absence of cycles of irreducible maps. Both are nonprojective
and noninjective. The [proof](notes/2026-09-12-124439-kronecker-quotients-refute-composition-factor-inheritance.md)
uses classical Kronecker structure and explicit matrices. The actual
quotient covers both support and multiplicity readings of the source.
This is a proved/agent corollary, with no novelty claim, and completes
the fresh goal requested after AUS-071. QPA checks over Q and F₂ are
supplementary; the irreducible-map computation covers F₂. Both citation
providers completed the source query; publication priority remains
uncertified.

[Claim 54](CLAIMS.md#54-indecomposable-proper-quotients-need-not-admit-minimal-extensions-by-the-translate)
refutes the original minimal-extension question from Auslander–Reiten's
*Representation theory IV*, now normalized as AUS-071 from its retained
source lead. Over every field, the nine-dimensional Dynkin D₄ path
algebra has an indecomposable nonprojective C and an indecomposable
proper quotient V for which Ext¹(V,τC) is two-dimensional but contains
no minimal element. Two proper submodules detect every extension class.
The [proof](notes/2026-09-12-104036-a-dynkin-counterexample-to-the-minimal-extension-question.md)
computes τC explicitly and uses the long exact Ext sequence.
This is proved/agent and completes the renewed free-choice goal;
QPA checks over Q and F₂ are supplementary. Both citation providers
completed the DOI query; publication priority and owner checking are
not certified. The broader classification of all minimal-extension
pairs remains unresolved.

[Claim 53](CLAIMS.md#53-arbitrarily-many-nonprojective-modules-starting-no-short-chain-can-share-composition-factors)
refutes AUS-041 and AUS-042 even when both witnesses are nonprojective
and noninjective. Over every field, arbitrarily many nonisomorphic
bricks can share one composition class, start no short chain, and each
have a Hom-length function depending only on composition factors.
The [proof](notes/2026-09-12-100610-nonprojective-modules-outside-short-chain-starts-can-share-composition-factors.md)
constructs the modules and computes their translates as simple projectives.
This refutes the additional nonprojective restrictions considered in our
records; they were not separately posed original questions certified open
in the literature. The result is proved/agent, but its previous use to
declare the renewed pool goal complete has been corrected. QPA checks of the
eight- and twelve-dimensional examples over Q and F₂ are supplementary;
the literature-priority audit remains partial.

[Claim 52](CLAIMS.md#52-triangular-matrices-over-dvr-quotients-have-representation-dimension-at-most-three)
resolves AUS-012: repdim T₂(Z/pⁿZ)=3 for every prime p and n≥4,
proved/agent. More generally the upper bound three holds for
T₂(D/(πⁿ)) over every discrete valuation ring and n≥2. The
[proof](notes/2026-09-12-094436-triangular-matrices-over-prime-power-rings-have-representation-dimension-three.md) combines Holm–Hu’s explicit field generator
with graded truncation and an integral specialization argument.
QPA checks at exponents two, three and four over F₂ are supplementary.
This completes the freely selected problem required by the preceding pool goal;
the citation audit remains explicitly partial and the proof is not
owner-checked.

The positive classes for AUS-036 include elementary radical-square-zero algebras, algebras of representation dimension at most three, and quantum complete intersections. Over every field, a functorially finite rigid family has finite type if the module category has extension dimension at most one or the bounded derived category has dimension at most one. The plane Beilinson algebra also satisfies the finiteness statement over every field. [Representation dimension](notes/2026-09-12-021219-representation-dimension-three-bounds-rigid-families.md) · [Quantum complete intersections](notes/2026-09-12-081134-quantum-complete-intersections-have-no-nonprojective-rigid-modules.md) · [Two-step extensions](notes/2026-11-26-021337-rigid-summands-of-two-step-extensions.md)

Claims 27–51 in the [catalog](CLAIMS.md) retain the relative-family equivalences, one-sided field and coefficient theorems, syzygy and Hopf-algebra results, and reductions to small algebras. The full-resolution witness realizes the infinite radical and nonsplit telescopes of Claims 29 and 38, as well as the self-injective and fixed-global-dimension transfers. AUS-037 asks separately whether two *finite* relative counts must agree.

[Claim 26](CLAIMS.md#26-injective-framing-arrows-give-indecomposable-middles)
proves an independent every-field bound when both framing arrows
are injective, the old socle is only at a,b in degree two, and
old minimal relations have degrees one or two. The middle is
indecomposable except at the known module Z, where it has at most
two summands. The [proof](notes/2026-09-10-192318-injective-framing-arrows-kill-old-kernel-maps.md)
uses the independent evaluation coordinates of the coinduced kernel.
It includes a thirteen-dimensional mixed example where an old map
lands in a noninjective old summand. Cubic relations, framing kernels
and other socle support remain; the global bound and AUS-047 are open.

[Claim 25](CLAIMS.md#25-old-injective-summands-give-a-framing-bound)
now permits nonzero old translate maps landing in direct summands
that are injective in the old category on degrees 0–2. More precisely,
write Y=I⊕Y₀ with I a sum of the shifted old projective radicals
and require Hom_gr B(τ_B Y,Y₀)=0. The [proof](notes/2026-09-10-191219-injective-old-summands-and-translate-maps.md)
uses the framing equations to kill maps from the coinduced old kernel.
It gives one middle except at three controlled modules, over every
field. In particular it controls arbitrary mixed framings of Y₉
with rad P_a and rad P_c, including an example with nonzero old Hom.
Maps reaching Y₀, other socle degrees and other framings remain;
the global bound and AUS-047 are open.

[Claim 24](CLAIMS.md#24-projective-radical-framings-form-a-finite-controlled-class)
controls every framing whose old restriction is a sum of the three
old projective radicals, with arbitrary multiplicities. The
[proof](notes/2026-09-10-183216-projective-radical-framings.md) classifies these into
finitely many indecomposable forms and bounds the remaining form by
its one-dimensional graded Hom space from its translate. The whole
class and its defined nonprojective τ-orbits have α≤2 over
algebraically closed characteristic five. General old radicals with
injective separated-quiver summands remain outside the proof;
the global bound and AUS-047 are still open.

[Claim 23](CLAIMS.md#23-a-radical-condition-bounds-graded-framings)
now controls arbitrary mixed sums of the three old projectives modulo
their socles. More generally it gives the two-middle bound when the
old part is generated in degree zero, supported in degrees 0–2, its
radical has no injective summand on the separated quiver, and the new
space is in degree one. The [proof](notes/2026-09-10-181541-graded-framings-and-the-separated-radical.md)
constructs a universal graded epimorphism τM→R^d for maps back into
this class, where R=I_c/soc I_c and d=dim Hom_gr(M,R). The existing
boundary certificate implies that the outgoing middle of R is
indecomposable, giving the ambient irreducible-map bound needed for
the count. The theorem holds over algebraically closed fields of
characteristic five; d=0 gives one middle over every field. Other
radicals and gradings remain; the global bound and AUS-047 are open.

[Claim 20](CLAIMS.md#20-bipartite-framings-have-indecomposable-middles)
now covers the entire bipartite family with only u,w and the three
arrows out of c nonzero. Every indecomposable other than S_o has an
indecomposable middle over every field; no surjectivity or dimension
restriction remains. In characteristic five its entire nonprojective
τ-orbit has α≤2. The [proof](notes/2026-09-10-172230-all-bipartite-framings-have-indecomposable-middles.md)
identifies the largest quotient of the graded translate on these four
graded vertices as an injective of the hereditary bipartite category.
Modules with other old arrow actions and orbits not meeting a controlled
class remain unresolved. The global bound and AUS-047 are still open.

[Claim 22](CLAIMS.md#22-periodic-modules-detect-a-quadratic-pencil)
now computes the one-step loss of the periodic Ext detector: translation
quotients out cycles coming from the new arrow u. Surjectivity of u
annihilates every detector after one step, including on the entire
free two-operator family. The limiting functions are additive on
regular nonperiodic components, but they may vanish; even a positive
additive function alone allows a D∞ branching mesh. The
[new proof](notes/2026-09-10-164023-framed-cycles-and-additive-translation-limits.md)
records both the structural formula and these limits. No global α
bound or new resolution follows.

Current union work returns to allocation 43, AUS-047. [Claim 21](CLAIMS.md#21-thin-endpoints-and-their-translation-orbits-satisfy-the-two-middle-bound)
controls every thin endpoint and its τ-orbit for the 28-dimensional
candidate in the stated characteristic-five scope. The 27 constant
forms passed exact generation and full replay; Claim 20 already controls
the parameter family. [Claim 17](CLAIMS.md#17-simple-injective-middle-terms-exclude-noncyclic-local-attachments)
now also excludes repeated attachment-top simples at vertices with
nonsimple injectives. Larger proper framings remain; the global α bound
and AUS-047 are unresolved, with no added allocation or resolution.

All 98 PDFs in the 21 identified Maurice-related author directories were copied into the ignored reference workspace, with original files untouched. They comprise 84 distinct authored papers, two books, nine duplicate-work copies, two proceedings contents files and one Hartshorne misfile. Ten files for other Auslanders were excluded. The inventory is complete for those author folders, not a complete bibliography or an exhaustive search of anthology contents.

The current catalog contains 78 entries and individual source/status dossiers. It separates checked resolutions, partial results, established open nodes in the existing pool, open-ended classification requests, and historical questions whose current status is not yet certified. The [reading audit](READING-AUDIT.md) preserves further passages needing definition or diagram transcription and explains the limits of text and citation coverage. The ARS terminal list remains owned by the ARS thread.

Checked broad resolutions include finiteness and large values of representation dimension, quotient counterexamples, uniform triangular-matrix iteration, bounded Ext-vanishing counterexamples, full-rank cotilting counterexamples, composition-factor uniqueness outside short chains, the four-in-the-middle bounds and Brauer purity. [Claim 1](CLAIMS.md) also gives an elementary cardinality classification for Auslander's original representation equivalence, yielding a representation-dimension counterexample over C. It is proved/agent with no publication-novelty claim.

Open cases include [general cotilting rank](status/AUS-026.md) and [finite relative count equality](status/AUS-037.md) in full Artin generality, and [the lattice converse](status/AUS-059.md) beyond the known classes. The [crosswalk](RELATIONS.md) records the related threads.

[Claim 2](CLAIMS.md#2-uniform-relative-finitistic-dimension-is-infinite-for-the-kronecker-algebra) refutes AUS-032's uniform relative finitistic-dimension assertion for the Kronecker algebra over every field. This already follows from Dlab–Ringel (2008), so it is a literature-covered correction rather than a numbered campaign resolution. Homological Claim 35 now retains the universal equivalence of ordinary FDC with finiteness for each individual relative structure; it drops the unsupported uniform equivalence.

[Claim 3](CLAIMS.md#3-arbitrarily-many-nonprojective-tau-rigid-bricks-can-have-identical-composition-factors) refutes AUS-043 over every field: nonprojective tau-rigid bricks of projective dimension one can have identical composition factors. The first witness has algebra dimension seven. A triangular-algebra construction yields arbitrarily many such modules over varying algebras. This is proved/agent, with QPA checks of the smallest witness over Q and F_2. The [literature audit](notes/2026-09-07-114529-tau-rigid-composition-literature-audit.md) identifies Cao's 2025 example as the identical projective seed; the nonprojective step was not located in the checked sources, and publication novelty remains uncertified. The different algebra-wide hypothesis AUS-044 is now refuted by Claim 7 below.

[Claims 4–5](CLAIMS.md) settle AUS-055 by the graph criterion above. The Ext-semisimplicity condition is equivalent to radical endomorphisms killing every indecomposable socle. It forces finite representation type for all Artin algebras by the [Artin proof](../brauer-thrall-ii-simpler-proof/notes/2026-12-16-031309-brauer-thrall-for-artin-algebras.md). A five-dimensional algebra with seven indecomposables shows finite type is insufficient. The [proof](notes/2026-09-07-122015-ext-semisimplicity-and-representation-type.md) gives a finite criterion and an effective membership procedure. The previous partial result in allocation 27 preceded the graph classification.

AUS-067 is already refuted by Zaks (1971), [Example 1 and source audit](notes/2026-09-07-122015-zaks-semiprimary-question-resolution.md). It is excluded from new allocation as a literature-covered question. The earlier import and source-audit corollaries also do not contribute to the resolution counts.

[Claim 6](CLAIMS.md#6-equality-of-adjoint-images-need-not-give-a-right-adjoint-to-their-inclusion) refutes AUS-039: equality of the full essential images G(Im F)=Im G does not make Im F→D admit a right adjoint. The [proof](notes/2026-09-07-125057-adjoint-image-converse-counterexamples.md) gives an example over every field in Hom-finite idempotent-complete additive categories with only two indecomposables in D, and a separate exact Frobenius example with F⊣G⊣F. The source explicitly treats arbitrary categories. This was allocation 28 and resolution 22. Evidence is proved/agent; publication novelty is uncertified.

AUS-053 and AUS-054 were already refuted by Leszczyński–Simson (1979), [final example and diagram audit](notes/2026-09-07-125057-triangular-matrix-questions-already-refuted.md). They are excluded from new allocation and do not contribute to these totals.

[Claim 7](CLAIMS.md#7-global-tau-rigidity-does-not-determine-nonprojective-composition-factors) refutes AUS-044's global composition-factor assertion over every field. The radical-square-zero algebra of the doubled n-vertex line has exactly n² indecomposables, all bricks and tau-rigid, while its two full-interval alternating modules share composition factors and are nonprojective and noninjective for n≥4. The first witness has algebra dimension ten and 16 indecomposables. The [proof](notes/2026-09-07-131025-global-tau-rigidity-does-not-determine-composition-factors.md) establishes every-field and arbitrary-n scope; QPA checks n=4 over Q and F_2, with a complete AR census over F_2. This was allocation 29 and resolution 23. The algebra class is classical, and publication novelty remains uncertified.

AUS-041 and AUS-042 first had [literal projective counterexamples](notes/2026-09-07-131025-projective-defects-in-composition-questions.md) from the known two-cycle seed. Those source corrections added no allocation or resolution. Their nonprojective branches are now refuted by [Claim 53](CLAIMS.md#53-arbitrarily-many-nonprojective-modules-starting-no-short-chain-can-share-composition-factors), including witnesses that are also noninjective.

[Claim 8](CLAIMS.md#8-finite-projective-dimension-does-not-ensure-relative-almost-split-sequences) refutes AUS-034 over every field: an eleven-dimensional algebra has finitistic dimension one, but P^∞ has no right almost split morphism ending at a specified simple of projective dimension one. The [proof](notes/2026-09-07-134608-finite-projective-dimension-without-right-almost-split.md) shows that a proposed finite domain E is defeated by a Jordan chain longer than dim E_1; every test module still has projective dimension one. This separates bounded projective dimensions from relative almost-split existence. QPA checks the explicit family through n=8 over Q and F_2. This is allocation 30 and resolution 24: twelve positive and twelve negative results, at proved/agent. Publication novelty remains uncertified.

[Claim 9](CLAIMS.md#9-bounded-tests-for-the-left-perpendicular-to-projective-dimension-one) answers AUS-031 in algorithmic form. Its [proof](notes/2026-09-07-143119-bounded-tests-for-the-left-perpendicular-to-pd-one.md) bounds a witness Y to failure of Ext¹(X,P¹)=0 by max{a,a(a−1)d}, where a is the base-ring length of A and d that of Ext²_A(X,A). This gives a bounded criterion for every Artin algebra and a finite polynomial membership test over algebraically closed fields, with enumeration over finite fields and finite Artin rings. It is allocation 31 and resolution 25 at the stated algorithmic scope: thirteen positive and twelve negative results. A filtration description and publication novelty are not claimed. No numerical computation is used.

AUS-064 is already refuted by Murthy (1963), [final example and source audit](notes/2026-09-07-143119-murthy-already-refuted-the-highest-tor-depth-formula.md). This literature correction excludes it from new allocation and adds no resolution.

[Claim 10](CLAIMS.md#10-intrinsic-recognition-of-adr-algebras) answers AUS-058 by an intrinsic finite recognition criterion for every Artin algebra, up to Morita equivalence. Hom and Ext¹ select the canonical corner; simple tops, composition lengths and a Loewy-length count then characterize the ADR construction. The [proof](notes/2026-09-07-203918-intrinsic-recognition-of-adr-algebras.md) supplies the criterion and credits canonical recovery to Auslander. This is allocation 32 and resolution 26: fourteen positive and twelve negative results. Publication novelty is uncertified. No numerical computation or manuscript change is used.

AUS-056 is resolved by a [literature-based corollary](notes/2026-09-07-203918-localization-question-and-perfect-rings.md): the rings whose left-module localizing subcategories are all kernels of Hom from a finite module are exactly the right perfect rings. Golan and Dlab supply the classical characterization; the note matches the literal finite-module wording. This correction excludes the question from new allocation and adds no resolution count.

AUS-027 is [already refuted by Happel–Unger (1994)](notes/2026-09-07-214014-happel-unger-settled-cotilting-summand-question.md). Their dual example has a simple projective summand of the regular cotilting module, over an algebra of global dimension two, whose left Ext perpendicular is not contravariantly finite. This source correction excludes the question from new allocation. AUS-028 is separately resolved by Claim 12 below. The union's allocation 33 is Guo's tensor-additivity extension in the homological thread; [classical-conjecture-campaign Claim 2](../classical-conjecture-campaign/CLAIMS.md#2-tensoring-with-torsionless-modules) gives partial progress, with resolution totals unchanged.

[Claim 11](CLAIMS.md#11-two-middle-summands-with-unbounded-representation-dimension) refutes AUS-069, the already recorded question of omitting representation-finiteness from Auslander–Reiten's Theorem 4.6. Exterior algebras on c≥3 generators have α=2, counting projective middle summands, but their projective radicals are indecomposable with c-dimensional tops; their representation dimensions are c+1. The [proof](notes/2026-09-07-222824-exterior-algebras-with-two-middle-summands.md) is a direct corollary of Bergh–Erdmann's AR theorem with an explicit radical argument and Rouquier's dimension formula. This is allocation 34 and resolution 27: fourteen positive and thirteen negative results. Publication novelty is uncertified. AUS-047 remains separate: its [literal summand wording is refuted](notes/2026-09-09-205500-two-middle-question-summand-ambiguity.md), while the substantive indecomposable-summand interpretation remains unresolved. This source correction adds no campaign resolution.

AUS-050 is [already solved by Skowroński–Smalø (1995)](notes/2026-09-07-222824-preprojective-preinjective-question-already-solved.md) for arbitrary Artin algebras. This literature correction adds no allocation or resolution.

[Claim 12](CLAIMS.md#12-finite-ext-injective-cogenerators-in-self-orthogonal-perpendiculars) records the affirmative answer to AUS-028 in full Artin scope. It follows from Enomoto's 2023 Bongartz-completion theorem after duality. The [source match and explicit construction](notes/2026-09-08-073918-finite-ext-injectives-from-bongartz-completion.md) identify the Ext-injectives as add(E⊕T), where E→D(A_A) is a minimal right ^⊥T-approximation; approximation of this single cogenerator already suffices. No finite injective dimension is needed. This is a literature correction, with the union unchanged at 34 allocations and 27 resolutions. AUS-026 and AUS-037 remain open for general Artin algebras. [AUS-035](status/AUS-035.md) fails over every field. The already answered direct-proof question for representation-finite Iwanaga–Gorenstein algebras is also excluded; its answer is retained in homological Claim 23.

[Claim 13](CLAIMS.md#13-uniserial-stable-representables-have-uniserial-first-syzygies) answers AUS-070 affirmatively for every Artin algebra: a uniserial stable representable Hom(−,C) forces the first minimal syzygy ΩC to be uniserial, including when ΩC is projective. The [proof](notes/2026-09-08-152242-uniserial-stable-representables-have-uniserial-syzygies.md) closes the exception in Auslander–Reiten's Proposition 1.3(a)(iii), using their simple-module criterion and ordinary representability of D Ext¹ in projective dimension one. It also gives the dual cosyzygy statement. This is allocation 37 and resolution 29, with 16 positive and 13 negative results. Evidence is proved/agent; publication novelty is uncertified.

[Claim 15](CLAIMS.md#15-successor-closed-preprojectives-need-not-be-strongly-preprojective) refutes AUS-051's converse over C. A 15-dimensional one-point extension of the Kronecker algebra has no irreducible map from its partition-preprojectives to P_∞, but a 23-dimensional member of P_1 is not strongly preprojective. The [complete proof](notes/2026-09-09-223957-successor-closed-preprojectives-need-not-be-strong.md) controls all projective successor sets using a tilting equivalence and the finite-image-support criterion. A [QPA certificate](../../results/auslander-questions/preprojective-boundary-counterexample.md) checks the finite presentation and witness over Q and F_5. Evidence is proved/agent, with publication novelty uncertified. This is allocation 42 and resolution 31 and completed the preceding broad-pool campaign goal; the classification part is now answered by Claim 93. [Claim 14](CLAIMS.md#14-strong-preprojectivity-is-detected-by-incoming-irreducible-maps) remains the general incoming-boundary criterion.

[Claim 16](CLAIMS.md#16-the-two-middle-quotient-assertion-holds-for-self-injective-algebras) proves the substantive AUS-047 implication for every self-injective Artin algebra. The [new allocation](notes/2026-09-09-230210-two-middle-quotient-allocation-and-self-injective-case.md) asks for the full Artin result or a counterexample, requiring U to be a nonzero indecomposable summand of rad P. The earlier decomposable-summand wording defect does not settle this target. This is allocation 43 and remains unresolved. The renewed union goal was instead achieved by [classical-conjecture-campaign Claim 4](../classical-conjecture-campaign/CLAIMS.md#4-serial-delooping-gaps-are-at-most-one), the uniform serial-gap bound; union totals are now 43 allocations and 32 resolutions. The [next reduction and obstruction](notes/2026-09-09-232539-simple-quotient-reduction-and-local-extension-obstruction.md) use ARS XI to reduce the unresolved target to simple quotients and prove Claim 17: noncyclic attachments to split local nonsemisimple bases force at least three middle summands somewhere. Construction work now uses graded bases with several old vertices; finite boundary checks are not a global certificate.

The current [28-dimensional candidate](notes/2026-09-10-014446-three-graded-brick-attachment-and-controlled-framings.md) replaces the earlier 20-dimensional construction as the next object to analyze. Its new projective has a brick radical N and simple quotient with α=2 over every field. The [certificate](../../results/auslander-questions/three-graded-two-middle-candidate.md) checks fifteen sequences covering all projective and injective boundary occurrences over F₅, and certifies absolute indecomposability of their constituents. The proof transports these checks to algebraically closed characteristic five. [Claim 18](CLAIMS.md#18-the-graded-exterior-base-controls-all-old-endpoints) now covers every prime cyclic exterior skew group algebra and bounds all old endpoints. For this candidate the proof also controls coinduced endpoints and classifies all modules whose old restriction is filtered by N, proving the bound for that entire family. Proper nonzero framings outside the controlled classes remain; the global α(A)≤2 assertion and AUS-047 are unresolved. The [earlier candidate](notes/2026-09-09-234340-twenty-dimensional-two-middle-candidate.md) and its eleven-sequence certificate remain valid at their recorded scope. The [wild concealed-canonical obstruction](notes/2026-09-10-014356-wild-concealed-canonical-algebras-fail-the-two-middle-bound.md) excludes that alternative construction class.

The [generated-part and thin-framing analysis](notes/2026-09-10-021414-generated-parts-and-the-exceptional-thin-framing.md) proves that Fac P_o for the 28-dimensional candidate has exactly five indecomposables, so every module has a trace sequence with a generated part from this finite list and an old quotient. Thin modules reduce to constant forms and one family M_λ. Its syzygy is indecomposable with a three-dimensional local endomorphism ring for λ≠−1, and splits as rad P_c⊕S_c at λ=−1, over every field. The exact formulas pass the separate F₅ certificate. [Claim 19](CLAIMS.md#19-proper-framings-have-unbounded-simple-syzygy-multiplicities) now embeds the full two-operator module category as a wide subcategory of the remaining proper framings and constructs absolutely indecomposable modules whose first syzygies contain arbitrarily many copies of S_c. Its matrix formula and five-case certificate rule out a uniform bound on simple syzygy multiplicities for this candidate. The proof also shows that both translates of every nonzero indecomposable in the embedded wide subcategory leave it. The global almost split middle bound is still open.

For the earlier 20-dimensional candidate, the [framing classification and extension boundary](notes/2026-09-10-005536-dual-number-framings-and-their-extension-boundary.md) classify exactly five indecomposable modules whose old part belongs to add N, over every field. Explicit indecomposable iterated self-extensions N_r of N lie outside add N for r≥2, so extension closure does not reduce the remaining global problem to those five forms. This is structural progress only; it adds no almost split bound or resolution.

[Claim 20](CLAIMS.md#20-bipartite-framings-have-indecomposable-middles) now proves that every indecomposable in that full two-operator family has an indecomposable almost split middle term over every field. The [proof](notes/2026-09-10-084150-two-operator-framings-have-indecomposable-middle-terms.md) computes the old part of the graded translate and establishes degree-zero Hom vanishing. This includes the modules with unbounded simple syzygy multiplicities. Proper framings beyond the controlled families remain unresolved; there is no global α bound or new resolution.

## Current opportunities

- The owner-requested [Tang-method target search](notes/2026-11-08-100649-tang-method-target-scout.md)
  led to the completed AUS-006 refutation above. Its proposed tests for
  substantive AUS-014 (also informing AUS-013) and a three-versus-four branch
  of AUS-011 remain unresolved. The
  [hereditary-family obstruction](notes/2026-11-08-120109-hereditary-family-obstruction-to-the-tang-detector.md)
  rules out the five-subspace detector family and its dual over every field;
  it does not bound the representation dimension of Γ_n. The Auslander source's forward-citation
  identity remains uncertified.

- AUS-014 has a [semisimple wording exception](notes/2026-09-10-011724-semisimple-exception-to-the-auslander-triangular-comparison.md): A=k gives values one and two. The nonsemisimple comparison remains unresolved; the exception adds no campaign resolution.

- For any newly selected historical question, complete the focused modern-status audit before calling it apparently open.
- Normalize the remaining source passages listed in READING-AUDIT.md, including the lattice-functor and commutative-algebra questions.
- Correctly identify the 1971 representation-dimension work in forward-citation providers; the first title query mixed different works.
- Reuse existing homological, ARS and brick dossiers for overlapping statements; preserve original definitions and field restrictions.

## Evidence and working records

The AUS-012 resolution adds `data/auslander-questions/triangular-dvr-generator/checks-n4.json`
and `data/auslander-questions/triangular-dvr-generator/audit.json`. The
[computation record](../../results/auslander-questions/triangular-dvr-generator.md)
gives exact finite scope and reproduction commands.

The AUS-036 source audit adds
`data/auslander-questions/relative-projective-finiteness/auslander-smalo-citations.json`.
OpenAlex completed the correct-source lookup; Semantic Scholar returned
HTTP 429. The two-layer theorem and five-dimensional obstruction are
analytic proofs, with no numerical computation.

The [source map](SOURCES.md) gives bibliography and versioned locators. The [proof and source audit](notes/2026-09-07-103448-representation-equivalence-and-source-audit.md) supports Claim 1 and the convention/quantifier checks. The import, preparation, scanning and initial-catalog scripts are in `experiments/auslander-questions/`.

The September 7 attack adds `data/auslander-questions/relative-finitistic/as-ii-citations.json` and `data/auslander-questions/tau-rigid-composition-counterexample.json`. The [computation record](../../results/auslander-questions/tau-rigid-composition-counterexample.md) gives regeneration and verification commands.

The focused tau-rigid literature audit adds `data/auslander-questions/tau-composition-literature/cao-newton-citations.json`; provider rate limits and preprint/journal record fragmentation prevent an exhaustive citation claim.

Produced data: `data/auslander-questions/source-cues.json`, `data/auslander-questions/representation-dimension-forward-citations.json`, and `data/auslander-questions/citations/*.json`. Citation-provider completion is not theorem verification or proof of current openness; known target mismatches and failures are retained explicitly.

The Ext-semisimplicity checkpoint produces `data/auslander-questions/ext-semisimplicity/ar-iii-citations.json`, `data/auslander-questions/ext-semisimplicity/ar-iii-doi-citations.json`, `data/auslander-questions/ext-semisimplicity/finite-type-counterexample.json`, and `data/auslander-questions/semiprimary-dimension/auslander-vi-citations.json`. The [computation record](../../results/auslander-questions/ext-semisimplicity-counterexample.md) documents exact F_2 scope.

The adjoint-image checkpoint adds `data/auslander-questions/adjoint-image/ar-citations.json` and `data/auslander-questions/triangular-pis/ar-citations.json`. The first has a Semantic Scholar rate-limit failure; the second completed both providers but omitted the exact 1979 resolution. The new categorical counterexamples are analytic proofs.

The global tau-rigidity checkpoint adds `data/auslander-questions/global-tau-rigid-composition-counterexample.json`; the [computation record](../../results/auslander-questions/global-tau-rigid-composition-counterexample.md) gives its exact Q and F_2 scope and commands.

The relative almost-split checkpoint adds `data/auslander-questions/finite-pd-without-right-almost-split.json`; the [computation record](../../results/auslander-questions/finite-pd-without-right-almost-split.md) records the exact finite checks and reproduction commands. The original source’s same-day citation report was reused.

The ADR-recognition checkpoint adds `data/auslander-questions/adr-recognition/conde-citations.json`, completing both citation providers and merging their results to 14 works. The criterion itself is proved analytically.

The two-middle-summand checkpoint adds `data/auslander-questions/two-middle-terms/bergh-erdmann-citations.json` and `data/auslander-questions/two-middle-terms/bergh-erdmann-doi-citations.json`. The counterexample is analytic; the data record limited citation coverage.

The finite-Ext-injective audit adds `data/homological-implications/direct-self-orthogonality/enomoto-citations.json`. Both citation providers completed their matched records; their coverage is not claimed exhaustive. The result uses a checked theorem and an analytic construction, with no numerical computation.

The uniserial-syzygy checkpoint adds `data/auslander-questions/uniserial-syzygy/uniserial-functors-citations.json`. OpenAlex returned ten records for the matched source, merged to nine works; Semantic Scholar returned HTTP 404. The proof is analytic.

The AUS-051 checkpoint adds `data/auslander-questions/preprojective-boundary/certificate.json`. Its [computation record](../../results/auslander-questions/preprojective-boundary-counterexample.md) gives exact regeneration and verification commands. The global no-arrow statement is proved analytically.

The AUS-047 candidate checkpoint adds `data/auslander-questions/two-middle-graded-candidate/certificate.json`; its exact finite scope and replay command are in the linked computation record.

The three-graded candidate checkpoint adds `data/auslander-questions/three-graded-two-middle-candidate/certificate.json`; the linked record gives the fifteen-sequence scope, absolute-indecomposability checks and replay command.

The parameter-family checkpoint adds `data/auslander-questions/three-graded-two-middle-candidate/syzygy-family.json`; the linked computation record gives the four-parameter scope and replay command.

The thin-endpoint checkpoint adds `data/auslander-questions/three-graded-two-middle-candidate/thin-forms.json`, covering all 27 constant forms with full replay. The duplicate M_1 diagnostic output was moved to scratch, and its M_2 run was stopped with exit 143; no new durable result depends on either.
