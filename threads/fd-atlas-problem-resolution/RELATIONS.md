# Relation map for the frozen FD Atlas questions

Last updated: 2027-01-01T00:57:46+09:00<br>
Agent: /root<br>
Source boundary: [`QUESTIONS.md`](QUESTIONS.md), current assessments in
[`STATUS.md`](STATUS.md)

The canonical cross-thread implication graph is the
[`homological-implications` ledger](../homological-implications/LEDGER.md),
and its exact, evidence-bearing nodes are in
[`CLAIMS.md`](../homological-implications/CLAIMS.md).  The reciprocal
[FD Atlas crosswalk](../homological-implications/LEDGER.md#fd-atlas-crosswalk)
identifies the overlapping frozen coordinates.  This file retains the
Atlas-facing view and Atlas-specific scope guards.

This map records only relations checked closely enough to organize future
work.  A solid implication is a mathematical implication in the indicated
scope.  “Equivalent in universal strength” permits changing the algebra or
side and therefore is not a fixed-algebra equivalence or a resolution.

## Homological core

```text
FDA23-029  finitistic dimension
    ├──> FDA23-058  Wakamatsu tilting
    │        ├──> FDA23-033/034  generalized Nakayama
    │        └──> FDA23-018      Gorenstein symmetry
    └─(cross-side)─> FDA23-035 strong Nakayama
                         └──> FDA23-033/034 generalized Nakayama
                                      └──> FDA23-031/032 Nakayama

FDA23-038 very strong no-loop (Extension)
    └──> FDA23-037 strong no-loop
             └──> FDA23-036 no-loop
```

[Claim 86](notes/2026-12-13-081238-tang-no-loop-audit.md) refutes all three assertions over F₂. By [homological-implications:96](../homological-implications/CLAIMS.md#96-no-loop-does-not-imply-strong-no-loop), taking the product with the dual numbers makes global dimension infinite while retaining the finite-pd loop, so 036 does not imply 037 at a fixed algebra. [FDA23-038](status/FDA23-038.md) is also refuted in characteristic zero. Its witness satisfies both weaker assertions, so neither reverse implication from 036 or 037 to 038 holds at fixed algebra.

The fixed statements `FDA23-031` and `FDA23-032` are two standard forms of the
Nakayama conjecture; `FDA23-033` and `FDA23-034` are two forms of generalized
Nakayama.  At the universal level:

| FDA item | Checked universal-strength relation | Guard |
|---|---|---|
| `FDA23-030` | Equivalent in universal strength to `FDA23-029` | Does not prove simultaneous left/right finiteness for a fixed algebra. |
| `FDA23-035` | Equivalent in universal strength to `FDA23-033/034` and `FDA23-053` over each fixed field by [homological-implications:97](../homological-implications/CLAIMS.md#97-strong-nakayama-and-arc-over-each-fixed-field) | The determinant and wedge construction changes the algebra. Its status is proved/agent. |
| `FDA23-052` | Equivalent in universal strength to `FDA23-031/032` | Uses the generator-cogenerator formulation. |
| `FDA23-053` | Equivalent in universal strength to `FDA23-033/034` | Uses the selforthogonal-generator formulation. |
| `FDA23-055` | Equivalent in universal strength to `FDA23-033/034` | Tilting-complement conversion may pass to an endomorphism/opposite algebra. |
| `FDA23-057` | Equivalent in universal strength to `FDA23-018` | The [dual regular module](status/FDA23-057.md) tests finite right implying finite left. Take the opposite of the witness with finite left dimension. |

For exact handedness and transport details, use `HOM-CLAIMS` in
[`SOURCES.md`](SOURCES.md).  `FDA23-051` is Tachikawa's second conjecture in
selfinjective scope.  The fixed-algebra audit gives
Auslander--Reiten conjecture `=>` Tachikawa 1 and, for selfinjective algebras,
Auslander--Reiten conjecture `<=>` Tachikawa 2; those conjectures are not
separate frozen Atlas entries here.

Universally over each fixed artinian base, Tachikawa 1 now joins
Tachikawa 2 (`FDA23-051`), ARC and the Nakayama class:
[homological-implications:90](../homological-implications/CLAIMS.md#90-marczinziks-three-fold-witness-proves-universal-tc1-implies-arc)
records Marczinzik's audited September 18 draft. Claim 27 collects the
equivalences. Over each fixed field, the Chen--Xi conjecture on derived
invariance of finiteness of dominant dimension has the same strength
([91](../homological-implications/CLAIMS.md#91-universal-nakayama-is-equivalent-to-the-chen--xi-derived-invariance-conjecture)).
These are literature implications, not resolutions of the Atlas conjectures.

The [exact-category comparison](../homological-implications/CLAIMS.md#87-exact-category-nakayama--tachikawa-and-dimension-counterparts)
places the explicitly formulated exact NC, GNC, TC1, TC2, ARC and MSOC
in the same universal TC2 class, for Hom-finite idempotent-complete
exact categories over a fixed artinian base with finite projective
generator and injective cogenerator. Exact FDC, SNC, BC and PIC retain
their ordinary universal strengths, while exact GSC has strength WTC
(the latter is literature). Ordinary universal TC1=>TC2 is now established
separately by 90 and 27; this comparison does not identify ordinary GSC
with WTC. The other comparison proofs have
constructing-agent status and no certified novelty.

The [intrinsic Wakamatsu/rank comparison](../homological-implications/CLAIMS.md#88-exact-wakamatsu-bounded-rank-and-restricted-finitistic-dimension)
also identifies ordinary WTC with exact FDC restricted to categories
whose injective cogenerator has finite intrinsic pd. At fixed E with
pd_E I finite, finite findim, WTC(E) and finite id_E P are equivalent,
and all four distinguished/finitistic dimensions agree. Ordinary pd<=d
PIC equals structural PIC for categories with pd_E I<=d or id_E P<=d,
and equals unrestricted Wakamatsu-object PIC on the latter class.
These proved/agent comparisons do not prove unrestricted WTC=>PIC.

The [exact Gorenstein comparison](../homological-implications/CLAIMS.md#89-exact-gorenstein-wakamatsu-tilting-is-equivalent-to-conjecture-411)
identifies exact IGWTC with Enomoto's Conjecture 4.11, between WTC and ordinary
IGWTC in the universal map. It preserves the bound on the distinguished
dimensions, corresponding to the pd bound on the already-tilting input
in that conjecture. This has proved/agent status; ordinary IGWTC has not been
shown to imply its exact-category enlargement.
The [proof/attribution audit](../homological-implications/notes/2026-09-17-170454-exact-comparison-proof-and-attribution-audit.md)
preserves these statements while separating established results and
formal Morita consequences from candidate original comparisons.

The new class results do not collapse these nodes: `CX26` proves many of them
for centralizer matrix algebras, while `CX25` and `LI26` prove several for
virtually Gorenstein subclasses.  Each remains a proper subclass result.

## Representation type and genericity

- [HX04906](../large-indecomposable-modules/notes/2026-12-21-092918-arbitrary-field-brauer-thrall-iii.md) proves FDA23-002 by the exact infinite-dimensional count.
  Its separate finite-dimensional progressions give FDA23-003 by the
  Jordan block sizes and FDA23-004 by the composition vectors. Its
  fixed-endolength argument with CB92 gives FDA23-007. These implications
  use the common finite input over a separable closure. The finite-length
  conclusion of FDA23-004 alone gives no prescribed infinite dimension.

- The [Artin proof](../brauer-thrall-ii-simpler-proof/notes/2026-12-16-031309-brauer-thrall-for-artin-algebras.md) now gives [every multiple of one endolength](../brauer-thrall-ii-simpler-proof/notes/2026-12-16-042355-every-multiple-of-one-endolength.md) supporting an infinite family. CB92 yields the generic-module implication. For infinite residue field one can simultaneously prescribe the corresponding multiples of a composition vector.

- `FDA23-007` over perfect fields is obtained by combining the fixed-endolength
  criterion `CB92` with the representation embedding/e-discreteness theorem
  `BPS24`. For infinite perfect fields, CB92 §9.6 also gives one infinite
  ordinary-length family, and Smalø’s Theorem 3.2 then gives FDA23-004 in
  that scope.
- `FDA23-004` is separately proved/agent over infinite fields when the
  semisimple quotient is separable, hence over all infinite perfect fields:
  [ARS Claim 6](../auslander-reiten-smalo-book-problems/CLAIMS.md) uses
  Bongartz's split-algebra embedding and finite Galois descent to produce
  infinitely many indecomposables with common composition factors in
  infinitely many ordinary lengths. The same descent gives the
  perfect-field Loewy-length criterion `FDA23-003`; see
  [the independent descent proof](../bounded-endomorphism-rings/notes/2026-09-06-090457-endomorphism-loewy-lengths-under-galois-descent.md). The [Artin proof](../brauer-thrall-ii-simpler-proof/notes/2026-12-16-031309-brauer-thrall-for-artin-algebras.md) gives the unrestricted result by individual nilpotence. The prior Loewy-length proof depends on the [deletion issue](../brauer-thrall-ii-simpler-proof/notes/2026-12-16-012548-deletion-and-the-first-family.md). [Source audit](../bounded-endomorphism-rings/notes/2026-12-03-101712-tang-endomorphism-loewy-length.md)
- For [FDA23-008](status/FDA23-008.md), generic tameness implies fixed-field nonwildness over every field. The converse fails for the restriction of scalars from a nontrivial finite separable extension. Over algebraically closed fields `CB91` gives the equivalence. [Proof audit](notes/2026-12-06-105454-four-hexagon-preprints.md)
- [FDA23-010](status/FDA23-010.md) is refuted over its stated arbitrary ground field. For the central quadratic purely inseparable example the truth values (wild, controlled wild, controlled endo wild) are (true, false, false). [FDA23-011](status/FDA23-011.md) identifies strict wildness with endo-wildness over the given field.
- `FDA23-005`, `FDA23-006`, `FDA23-008`, `FDA23-010`, and `FDA23-011` are
  neighboring attempts to recognize tame/wild behavior, but no checked
  implication among their frozen statements is asserted here.
- `FDA23-009` is a derived-versus-repetitive comparison and is resolved:
  `GK02`, Theorem 6.3(1), proves tame repetitive algebra `=>` derived tame
  without finite global dimension.  Finite global dimension enters only the
  converse.  The Atlas's prose sentence is correct and its conjecture box is
  an erratum.

## Periodicity and Calabi--Yau structure

- `FDA23-012` asks whether an outer twist in a fractionally Calabi--Yau
  identity can be removed.  `CDIM20` translates this to periodic versus
  twisted-periodic behavior of a trivial extension under its separability
  hypotheses.
- `FDA23-017` is the unrestricted selfinjective twisted-periodic-to-periodic
  problem, now refuted at proved/agent status by
  [periodicity-conjecture-proof:7](../periodicity-conjecture-proof/CLAIMS.md#7-twisted-periodicity-need-not-imply-periodicity).
  Its nonsymmetric counterexample does not settle `FDA23-012`; the
  translation above is not a general equivalence between the frozen
  statements.
- Finite-generation hypotheses and fields algebraic over finite fields give
  positive subclasses for `FDA23-017`; see `PER-AUDIT`.

## Blocks

- `FDA23-015` fixes a defect group and asks for finitely many Morita classes.
  `EL18`, `EEL19`, `AE23`, `EAT24`, and `EEKLS26` are incomparable or nested
  defect-group subclasses, so all remain separate result rows.
- `FDA23-016` is a broader classification question.  Chuang--Rouquier (`CR08`)
  completely handles symmetric-group blocks by defect group, but this does
  not reduce the arbitrary finite-group problem to `FDA23-015`.

## Global dimension and quivers

- `FDA23-040` asks which values occur for a fixed quiver; `FDA23-041` and
  `FDA23-042` ask whether the resulting extremal functions are finite;
  `FDA23-043` asks for a bound by the total algebra dimension. Tang refutes
  that bound with varying Gabriel quiver. A separate construction makes d(Q) infinite on one fixed quiver, refuting FDA23-042. The implication in FDA23-041 remains open. [Fixed-quiver audit](notes/2026-12-05-144830-tang-endo-wildness-and-fixed-quiver.md) [Proof audit](notes/2026-12-04-235711-tang-eight-counterexamples.md#vii-finite-global-dimension-greater-than-algebra-dimension)
- `POE10` gives a uniform construction with global dimension at most `2` for
  every finite loopless quiver and realizes further values when specified
  subquivers occur.  It is a major row in `FDA23-040`, not a solution of the
  classification or of `FDA23-041`--`FDA23-043`.
- `FDA23-044` and `FDA23-045` concern variation inside a derived-equivalence
  class; `FDA23-046` isolates the weighted-projective-line subclass.
  [Claim 4](CLAIMS.md#4-global-dimension-need-not-interpolate-under-derived-equivalence)
  refutes interpolation in `FDA23-044`; its class has dimensions 4 and 8
  and no odd values. That class is bounded.
  [Claim 87](CLAIMS.md#87-unbounded-global-dimension-in-one-derived-class) refutes `FDA23-045` in a different class
  over each field. Its global dimensions contain an entire infinite tail.
  This construction imposes no weighted-projective-line hypothesis.

## Selforthogonality and tilting

- `FDA23-048` bounds the number of indecomposable summands of an arbitrary
  selforthogonal module; `FDA23-049` adds finite projective dimension.
  [Homological implications Claim 22](../homological-implications/CLAIMS.md#22-iwanaga--gorenstein-self-orthogonality-chain)
  proves that, when id(A_A)<=1, fixed ARC is equivalent to BC and PIC,
  and makes every selforthogonal right module have pd<=1. The bound
  id(_A A)<=1 already holds without ARC; it is a known case of
  `FDA23-018`, not a new implication. The rank equivalence is
  proved/agent; it does not prove these conjectures without the antecedent.
  [Claim 20](../homological-implications/CLAIMS.md#20-wtc-and-the-restricted-wakamatsu-conjectures)
  adds finite-pd PIC=>PIC whenever either regular id is finite, and
  WTC restricted to finite-pd, finite-id modules=>IGWTC (proved/agent).
- `FDA23-054` is refuted by `CTC26`: a faithful full-rank pretilting module
  over a basic connected quasi-hereditary complex algebra need not be tilting
  and need not admit a tilting completion.  `ENO23` remains a positive theorem
  when the relevant perpendicular category is finite, and `MAR23` remains an
  adjacent finite-projective-dimension result in periodic-MCM
  Iwanaga--Gorenstein classes.
- `FDA23-056` generalizes the projective almost-complete situation of
  `FDA23-055`; the classical projective-dimension-at-most-one theorem does not
  settle arbitrary finite projective dimension.  Chang--Tang's rank-`n-1`
  module is merely pretilting and has no complements, so it does not refute
  the frozen assertion that an almost-complete tilting module has finitely
  many complements.
- `FDA23-050` asks for an infinite *maximal* Ext-orthogonal family plus an
  infinite-direct-sum Ext condition.  The pairwise families in `HIO12` satisfy
  neither maximality clause automatically. [Claim 105](notes/2027-01-01-005746-infinite-maximal-ext-orthogonal-families-over-every-field.md)
  achieves both without approximations. By Claim 104 the example
  in characteristic zero cannot be functorially finite.

## Auslander--Reiten components

- `FDA23-060` implies `FDA23-059` by contraposition: if representation-infinite
  forces infinitely many components, an algebra with one component is
  representation-finite.  `CT26` proves this chain over perfect fields.
- `FDA23-062` and `FDA23-063` classify possible regular components under
  progressively broader tame hypotheses.  Neither currently follows from the
  component-count statements.
- `FDA23-064` and `FDA23-065` constrain stable components/almost-split middle
  terms.  `MPS13` proves `FDA23-065` for cycle-finite Artin algebras, not all
  generically tame algebras.

## Degeneration and deformation geometry

- `FDA23-067` asks whether the tame locus is Zariski open.  `GEISS95` says that
  if a tame algebra is a degeneration of another algebra, the latter is tame;
  this generization-closedness along orbit degenerations is not by itself a
  proof of Zariski openness of the full locus.
- `FDA23-069` is refuted by [Claim 1](CLAIMS.md): a strictly wild algebra
  degenerates to a controlled wild algebra which is not strictly wild.
  This contradicts the literal eight-level hierarchy, while leaving the
  representation-finite/tame/wild thresholds of `GEISS95`, the openness
  questions, and tame-growth distinctions unaffected.
- [FDA23-070](status/FDA23-070.md) is equivalent to Ringel Problem 16 under the fixed-dimension convention. For varying relations in a fixed algebra the criterion requires preservation of the semisimple quotient after passing to a quotient of the special algebra. The two classes differ even for a hereditary algebra.
