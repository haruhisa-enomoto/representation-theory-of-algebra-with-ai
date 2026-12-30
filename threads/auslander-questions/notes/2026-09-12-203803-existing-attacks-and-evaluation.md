# Existing attacks on the recommended Auslander questions

Date: 2026-09-12T20:38:03+09:00
Agent: /root
Status: repository catch-up and research assessment; no new mathematical claim

This report assumes familiarity with finite-dimensional algebra representation
theory. It concerns the existing numbered pool over algebraically closed
fields. It reviews the owning ledgers, relevant claim statements and selected
proofs; it does not independently certify every inherited proof or establish
an exhaustive current literature status. Unless identified as literature,
the internal theorems discussed below retain their recorded proved/agent status.

The recommendation is to reconsider AUS-036 seriously, retain AUS-025 as a
major existing target, and consider AUS-010 as a distinct direction. The amount
of previous work is not a reason to discard any of them. A proved obstruction
rules out its stated mechanism; failed searches and unsuccessful constructions
have much weaker force. Equivalent-strength reductions can clarify an attack
without making the original problem easier. These evaluations do not change
owner priorities, resume parked threads, or complete the active pool goal.

## Relative categories and summand counts

**AUS-025: boundedness of self-orthogonal modules.** This is the existing
[Boundedness Conjecture campaign](../../boundedness-counterexample/LEDGER.md),
as detailed in the [corrected dossier](../status/AUS-025.md). The finite
injective-dimension clause is dual to the finite projective-dimension clause.
There are substantial positive classes, an equivalent-strength reduction of
finite-pd counterexample existence to oversized presilting complexes, and
extensive completion, phantom-category and tensor investigations. The latter
have not constructed the required algebraic realization and connecting maps.
This remains a high-value target. The previous tensor construction is one
approach, not a necessary form of a counterexample or proof.

**AUS-036: finiteness of relative projectives and injectives.** The
[dossier](../status/AUS-036.md) contains much more than a collection of small
examples. The question is equivalent, over each field, to finite type of every
full additive summand-closed functorially finite rigid subcategory. Here rigid
means that Ext¹ vanishes between every pair of its objects. The
[relative-family theorem](2026-09-12-002624-relative-families-are-functorially-finite.md)
establishes the approximation properties needed for that equivalence.

The [representation-dimension theorem](2026-09-12-021219-representation-dimension-three-bounds-rigid-families.md)
bounds every rigid family when repdim A≤3, without requiring the family to be
functorially finite. A counterexample therefore needs repdim A≥4. Another
[positive theorem](2026-09-12-042202-defined-krull-gabriel-dimension-forces-relative-finiteness.md)
covers defined Krull–Gabriel dimension over uncountable algebraically closed
fields; its field and dimension hypotheses cannot be dropped. Generic-module
arguments leave genuine existence and division-ring issues. The recorded
non-PI rigid generic has no nonzero finite modules in its definable closure,
so it is not an AUS-036 counterexample. The purity reformulation is also not
a proof of the requisite Ext vanishing.

The imported cokernel-extension-closed theorem does not finish the problem:
passing to a wide closure can destroy approximation properties. This excludes
that automatic passage, not every possible use of the imported mathematics.
My evaluation is that AUS-036 remains an especially worthwhile conceptual
target. The first task in a renewed attack should be to audit the rigid
subcategory reduction and then seek a finite-generation argument using both
approximation properties. Such an argument need not pass through a theorem
about all generic modules. Repeating examples in repdim≤3 classes would miss
the remaining problem.

**AUS-026 and AUS-037: general cotilting rank and relative count equality.**
These have substantial overlap with the [Proj=Inj campaign](../../proj-inj/LEDGER.md)
and its [handoff](../../proj-inj/notes/2026-07-21-090041-parked-campaign-handoff.md).
That work includes rank equality under two-sided τ-rigidity and finite
resolution conditions, Wakamatsu duality reversing the rank defect, and
additivity of the defect under compatible triangular gluing. It also proves
that the fixed-algebra Wakamatsu count assertion on a selfinjective algebra
is equivalent to Tachikawa II. Numerical stable Grothendieck-group arguments
alone do not recover the desired count.

These are important structural questions. They are not untouched counting
exercises, but neither is their difficulty settled by those obstructions.
The hypotheses of [AUS-026](../status/AUS-026.md) and
[AUS-037](../status/AUS-037.md) must be matched before transporting statements
from general Wakamatsu modules or abstract exact categories. In particular,
the Tachikawa equivalence above is not automatically an equivalence for each
of these source questions. A new use of approximation or exact-category
structure would be more promising than another count based only on Cartan
arithmetic. The owning Proj=Inj thread remains owner-parked.

**AUS-035: exhaustion by approximations of the regular module.** The
[existing proof](2026-09-12-180931-relative-projective-exhaustion-and-simple-detection.md)
handles representation-finite ambient algebras. With finitely many relative
projectives, it translates their occurrence into detection of simple modules
by Ext over an endomorphism algebra. The original question includes generalized
Nakayama: take the coresolving subcategory to be the injectives, and its
approximation coresolution is the minimal injective resolution of the regular
module. Even that subcategory already has finite type. Consequently AUS-035
is not a lighter substitute for generalized Nakayama. The detection formulation
is useful, but no missing detection theorem has been proved.

## Representation dimension and approximation

**AUS-010: repdim(eAe)≤repdim(A).** The
[dossier](../status/AUS-010.md) has source and partial-result work; I found no
dedicated attack comparable to the boundedness or relative-finiteness campaigns.
Its appeal is the structural role of corners and its precise yes-or-no target,
not an inference that it is easy. A proof must control generator-cogenerators
and exact approximation resolutions under transfer. Ordinary exactness or
projective-dimension comparisons do not supply that control automatically.
This is my preferred distinct direction, subject to updating the exact
literature status before allocating a sustained attack.

**AUS-006: repdim(A)≤gldim(A)+2.** The
[record](../status/AUS-006.md) includes the hereditary case and Xi's theorem
with additional hypotheses. I found no comparable dedicated general attack.
It is conceptually broad and important. A counterexample requires a sufficiently
strong representation-dimension lower bound at finite global dimension; a bad
chosen generator does not supply one. It deserves attention alongside AUS-010,
without a justified claim that either is more likely to yield quickly.

**AUS-013 and AUS-014: representation dimension of Auslander algebras and
comparison with triangular matrix algebras.** These are a natural, focused
pair. The [recent AUS-014 attack](2026-09-12-200350-an-exactness-obstruction-in-the-auslander-triangular-comparison.md)
gives a conditional transfer theorem. Two proposed generators fail the desired
bound for k[t]/(t⁴), with evidence valid over the algebraic closure of F₂.
Those failures do not bound representation dimension from below. A different
generator or comparison remains credible. Finite equivalence by itself does
not prove equality of representation dimensions. The semisimple wording
exception is already recorded and is not a fresh resolution target.

**AUS-030: characterize contravariant finiteness of finite-pd modules.**
The [dossier](../status/AUS-030.md) belongs to the substantial existing
approximation/FDC neighborhood. The algorithmic result for AUS-031 and the
counterexample for AUS-034 do not answer this characterization. This is an
important source of structural theorems, but its open-ended completion standard
makes it a less direct choice for the current exact-resolution goal. That is
a distinction about the requested outcome, not mathematical interest.

## Classical conjectures and stable equivalence

**AUS-018, Auslander–Gorenstein.** The
[finite-stage campaign](../../finite-stage-auslander-gorenstein-proof/LEDGER.md)
attacked a stronger finite-window statement, not precisely the original
all-stages hypothesis. Its unresolved issue is the simple modules absent from
the controlled injective window. Failure to control that finite-window sector
does not rule out an argument using the original hypothesis at every stage.

**AUS-019 and AUS-023, generalized Nakayama and Nakayama.** The
[Beligiannis audit](../../beligiannis-nakayama-audit/LEDGER.md) isolates a
projective-coverage gap in a proposed route. AUS-035 exposes the related simple
detection issue. These remain central questions; neither formal orthogonality
nor the finite number of simple labels closes the missing step.

**AUS-020, Auslander–Reiten.** Existing
[homological work](../../homological-implications/CLAIMS.md) includes conditional
Wakamatsu-tail constructions and restrictions on hypothetical self-orthogonal
modules over symmetric algebras (claims 91 and 103). A conditional construction
of a witness is not an actual witness: the required nonterminating tail remains
unconstructed. These results can constrain a new approach without excluding
all realizations of the relevant homological pattern.

**AUS-021, Gorenstein symmetry.** There are dedicated
[proof](../../gorenstein-symmetry-proof/LEDGER.md) and
[counterexample](../../gorenstein-symmetry-counterexample/LEDGER.md) campaigns.
The proof campaign handles the one-sided injective-dimension-at-most-one case
and has detailed canonical defect constructions at dimension two. It has also
refuted proposed full self-orthogonality and τ-rigidity of a canonical module;
its proved rigidity does not imply either. The unresolved problem is control
of the actual defect and subsequent relative-cover kernels. This is a serious
specific place to reconsider, but the number of intermediate claims does not
measure distance to a proof. A counterexample would also violate little FDC
on the appropriate side, so standard positive-FDC classes cannot supply one.

**AUS-022, little FDC.** The latest
[homological catalog](../../homological-implications/CLAIMS.md), claim 134,
reduces the universal conjecture to bounded finite projective dimensions of
faithful grade-one bricks, or of certain semibricks, after changing the algebra.
It preserves the original difficulty; it proves no uniform bound. This remains
among the most consequential questions in the pool. A productive attack needs
a mechanism controlling unbounded resolutions over a single fixed algebra.

**AUS-048, preservation of the number of nonprojective simples under stable
equivalence.** The [dedicated campaign](../../stable-simple-rank/LEDGER.md)
already treats representation-finite and other source-matched positive cases.
The general question allows arbitrary linear stable equivalences, not just
equivalences of Morita type. The campaign has isolated a representation-infinite
local selfinjective source case and constraints on a hypothetical target with
more simples. Cartan/Smith arithmetic admits false numerical models; an
intrinsic categorical rank argument or a new alignment theorem is still missing.
This is a top-interest problem with a concrete remaining case. The separate
classification-free proof project in finite type would not settle the original
general pool question.

## The lower-ranked recommendations

**AUS-047** was heavily attacked. Its
[dossier](../status/AUS-047.md) reduces the substantive indecomposable-summand
interpretation to a simple quotient and gives a concrete attachment candidate.
Large classes of endpoints and translation orbits satisfy the required bound,
but the global bound on almost-split middle terms is unproved. The owner
requested a pivot away. Mathematically, the incomplete coverage does not
disprove the candidate; its significance is narrower than the leading targets.

**AUS-055** already has a socle criterion, a finite-type necessity theorem,
a counterexample to the converse, and an effective membership procedure in
[its record](../status/AUS-055.md). Structural classification remains. It is
therefore misleading to present it as an untouched Ext question.

**AUS-052** has known unequal-length examples and a positive stable-hereditary
case in the [source dossier](../status/AUS-052.md); the request is to classify
equality of partition lengths. I found no comparable sustained dedicated attack.
It is a legitimate specialist problem, with less broad impact than the
homological and representation-dimension questions above.

My first conceptual re-examination would be AUS-036; my preferred distinct
direction would be AUS-010. AUS-025 remains in the strongest group. AUS-021
and AUS-048 offer substantial existing structure for a high-risk, high-impact
attack. These are qualitative assessments of the statements and present gaps,
not predictions based on which model produced the earlier work.
