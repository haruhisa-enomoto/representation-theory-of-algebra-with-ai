# Thread: Auslander--Reiten--Smalø book conjectures and problems

Status: active
Active mode: Auslander + ARS + brick-related campaign; renewed goal active
Last updated: 2027-01-01T00:58:12+09:00 by Codex
Claim catalog: [`CLAIMS.md`](CLAIMS.md)
Question catalog: [`QUESTIONS.md`](QUESTIONS.md)
Status audit: [`STATUS.md`](STATUS.md)
Active state: [broad theory program](UNION-PROGRAM.md); [shared campaign record](UNION-CAMPAIGN.md)
Active run: [broader brick campaign and preserved Atlas attack](ACTIVE.md)

## Symmetry of a stable partner

[Claim 17](notes/2026-12-23-125203-symmetry-from-one-kernel-over-the-socle-quotient.md) answers P11 by a criterion on one comparison kernel over the socle quotient, with a further trace condition in general Artin scope. [Claim 18](notes/2026-12-23-125203-the-first-radical-layer-of-the-nakayama-automorphism.md) shows that with separable residues arbitrary additive stable equivalence to a symmetric algebra forces a Nakayama representative trivial on the radical grading of each block of Loewy length at least three. Radically graded blocks in this range are symmetric, including all of length three. The proof uses stable-simple-rank:38. The remaining linear obstruction need not be assumed zero.

## Lifting stable equivalences

[Claim 15](notes/2026-12-23-124101-lifting-stable-diagrams-by-projective-additions.md) gives an obstruction criterion for P7(a) with a uniform bound on the number of linear steps after choosing projective multiplicity representations. Every prescribed equivalence lifts additively from a representation-finite source over a perfect field. [Claim 16](notes/2026-12-23-124101-four-exactness-conditions-for-lifting-a-stable-equivalence.md) answers P7(b) by a finite module presentation with a Γ-action and tests on finite lists. In infinite type the collection of tests may be infinite. No uniform bound on the size of the projective additions is asserted.

## Components

[Claim 14](notes/2026-12-23-121533-endolengths-in-infinitely-many-ar-components.md) proves C3 and hence C2 for Artin algebras. Infinitely many endolengths each occur in infinitely many components. The proof combines the repository’s first-family theorem with the arithmetic and coefficient methods of Chang–Tang and Tang. [Hexagon v2](https://hexagonmath.org/2612.00281v2) already states the ordinary component theorem. Its flagged external dependency is bypassed here.

## Proper waists

The [Artin criterion](../finite-waist-type/notes/2026-12-23-115452-finite-waist-type-over-artin-algebras.md) answers P9 using two finite recursions and the same orbit lemma as P6. The result belongs to [finite-waist-type](../finite-waist-type/LEDGER.md).

## Almost projectives

The [Artin criterion](notes/2026-12-23-115225-almost-projective-finiteness-over-artin-algebras.md) answers P6. Once the division-ring dimensions exclude large coefficient spaces, one checks a linear map for each admissible cover and kernel. For an infinite split field only stars in the incidence graph survive the first obstructions. The [orbit lemma](notes/2026-12-23-115225-a-linear-test-for-transitivity-on-lifts.md) also applies to extension spaces.

## Uniserials

The [uniserial tests](notes/2026-12-23-114349-uniserial-type-and-maximal-length-over-artin-algebras.md) settle P1 and P2 over Artin algebras, extending Bongartz’s ordered uniqueness criterion to all infinite residue fields. For P4 they characterize maximal lengths by incidence in fixed Hom spaces. The [polynomial decision procedure](notes/2026-09-06-062412-maximal-uniserial-length-criterion.md) remains available over algebraically closed fields.

## Indecomposable quotients

[Claim 3](notes/2026-12-23-113858-one-indecomposable-covers-a-family-over-an-artin-algebra.md) answers P8 for every Artin algebra. Every indecomposable has finitely many indecomposable quotient types precisely when all blocks with infinite underlying set have finite representation type. In a block where this fails a single source covers a full family at one length. The previous split-field result also fixes the indecomposable kernel.

## Gorenstein symmetry

[C13](STATUS.md#conjectures) is refuted in the book’s orientation over each field by [Gorenstein symmetry, claim 255](../gorenstein-symmetry-counterexample/CLAIMS.md#255-gorenstein-symmetry-fails-over-every-field) (proved/literature).

## Strong no-loop

[C7](STATUS.md#conjectures) and the global-dimension assertion in its book comment are refuted by [fd-atlas-problem-resolution:86](../fd-atlas-problem-resolution/CLAIMS.md#86-a-loop-at-finite-global-dimension). The simple has endomorphism field F₈ over F₂. This leaves the elementary theorem intact. [Proof audit](../fd-atlas-problem-resolution/notes/2026-12-13-081238-tang-no-loop-audit.md)

## Ordinary Brauer–Thrall II

[Claim 11](CLAIMS.md#11-ordinary-brauerthrall-families-are-detected-blockwise) gives the exact block criterion for C1 by the [Artin proof](../brauer-thrall-ii-simpler-proof/notes/2026-12-16-031309-brauer-thrall-for-artin-algebras.md). It proves the connected case and gives a counterexample to the literal arbitrary-product statement.

## Composition-factor conjecture

[Claim 10](CLAIMS.md#10-composition-factor-uniqueness-forces-finite-type-for-every-artin-algebra)
records Chen–Chen–Wen–Xia's full-Artin resolution of C4 at proved/literature.
The [v1 proof audit and comparison](notes/2026-10-31-072946-composition-factor-paper-audit.md)
found no fatal gap. Claim 6 retains its stronger bounded-fiber and ordinary
Brauer–Thrall II conclusions when the semisimple quotient is separable over
the base field.
The new theorem does not settle unrestricted C1 or the general no-gap
question. This literature resolution changes no owner direction or campaign tally.

## Audited external & December 2026 resolutions

ARS C8–C12 were refuted over `k = F₂(q,H₁,H₂)` (and `ℂ` for C11) by the [Oct 7 audit](../openai-homological-counterexample-audit/notes/2026-10-07-085615-consequences-and-repository-impact.md). Subsequently, `C8`–`C10` and `C12` are refuted over **every field** (and ARC over every nonzero commutative ring) by [`hexagon:2612.03817v1`](https://hexagonmath.org/2612.03817v1) / `PALOMAR-2026-12-24-000158` (`auslander-reiten-counterexample:1, 77`), and `C11` (FDC) and `C13` (GSC) are refuted over **every field** at `proved/literature` level by [`hexagon:2612.01488v1`](https://hexagonmath.org/2612.01488v1) / `PALOMAR-2026-12-23-000024` (`gorenstein-symmetry-counterexample:255`). `STATUS.md` gives the matched statements; only `C5` and `C6` remain open among `C1–C13`.

## Paper attribution — 1 October 2026

The update records perfect-field AR-component results, representation-finite Cartan, restricted ARC results, global homological equivalences, and the E-infinite brick-BT theorem. None should be substituted for its unrestricted Artin-algebra target.

Statement and version comparisons: [arc](../homological-implications/notes/2026-10-01-230025-recent-paper-attributions.md#arc); [cartan](../homological-implications/notes/2026-10-01-230025-recent-paper-attributions.md#cartan); [equivalences](../homological-implications/notes/2026-10-01-230025-recent-paper-attributions.md#equivalences); [bricks](../homological-implications/notes/2026-10-01-230025-recent-paper-attributions.md#bricks); [arcomponents](../homological-implications/notes/2026-10-01-230025-recent-paper-attributions.md#arcomponents). Proofs were not audited in this update.

## Historical mathematical checkpoint (2026-09-11 union campaign)

*(Historical September 2026 snapshot preserved below; for the current December 2026 status of all ARS conjectures and problems see [`STATUS.md`](STATUS.md).)*

The renewed free-choice goal remains active and unachieved: resolve another
previously recorded Auslander, ARS, or brick-related question. All exclusions
and free pivots persist. The current attack returns to Wang's
critical-to-strict conjecture, the previously recorded allocation 48.

[Claim 23](../brick-conjectures/CLAIMS.md#23-faithful-supports-can-have-infinitely-many-unrealized-critical-pairs)
closes a numerical shortcut: even a faithful old support can have
infinitely many numerical critical and strict pairs but only one
realized pair. The example has a representation-finite base and an
explicit stable brick family on another support. Its matrix fixtures
pass over Q, F2 and F3. This is an obstruction and a positive example
for Wang, not a full resolution. The corresponding AR diagnostic was
stopped once the family proved brick-infiniteness; it produced no census.
No computation is running. Further work must compare visible supports
or pivot, rather than infer realizability from faithfulness and numbers.

[Claim 22](../brick-conjectures/CLAIMS.md#22-liftable-old-module-extensions-force-strict-pairs)
now applies to arbitrary E: a nonzero extension between old summands
forces a strict pair whenever the framing lifts through that extension.
A proper old-module degeneration also forces a strict pair when its
Hom_B(E,−) dimension is constant. These strengthen the projective-E
result and give relative extension restrictions in the general case.
A six-dimensional brick-finite algebra shows that an old degeneration
alone is insufficient: its framing cannot lift across the Hom-dimension
jump. The missing finiteness bound for realized critical pairs remains
unproved. Critical bricks need not be ordinarily rigid, and the general
relative bound is not an ordinary self-extension bound.
The [proof and obstruction](../brick-conjectures/notes/2026-09-11-200112-liftable-framings-force-strict-pairs.md)
record partial progress, with no new allocation or resolution.

The preceding configuration-space attack, allocation 53, remains open.

[Claim 37](../brick-conjectures/CLAIMS.md#37-configuration-equality-for-all-nakayama-algebras)
now proves equality of the configuration ideals for every Nakayama
C-algebra, including arbitrary cyclic Kupisch series and boundary scheme
structure. The former local theorem is subsumed.

[Claim 38](../brick-conjectures/CLAIMS.md#38-projective-injective-socles-localize-configuration-mesh-rings)
identifies the original Laurent mesh ring with a localization of the ring
for the quotient by a nonsimple projective-injective socle. A minimal counterexample to the
full conjecture must be connected, have no projective-injective module,
and have a cyclic two-term AR quiver.

[Claim 39](../brick-conjectures/CLAIMS.md#39-configuration-equality-for-radical-square-zero-branching-algebras)
also proves full scheme equality for radical-square-zero quivers with at
most one incoming and two outgoing arrows per vertex, and their opposites.
A local fork identity and closure under Jasso reduction handle their
cyclic examples without projective-injective modules. The remaining attack
concerns algebras outside these classes. An exact symbolic probe of a
five-dimensional two-loop core supplied no counterexample. These are
reductions and family closures, not a full resolution.

[Claim 40](../brick-conjectures/CLAIMS.md#40-node-splitting-isolates-the-simple-configuration-discrepancies)
now identifies the precise node-splitting obstruction. For every
representation-finite radical-square-zero algebra, its Laurent
F-polynomial kernel is generated by the simple discrepancies
`t_(S_i)−1−y_i`. Their vanishing remains unproved in general. Exact
rational mesh inputs for separated types A6 and E6 agree with the
splitting presentation. An exploratory E6 unit-parameter calculation
returned a single reduced expected point; the A6 symbolic system remains
undecided after reduction to five variables. These diagnostics add no
full resolution or promoted finite computational claim.

The Boolean induction route now has a precise obstruction:
[Claim 34](../brick-conjectures/CLAIMS.md#34-simultaneous-zero-node-compatibility-can-fail)
shows that A=k(1 ⇄ 0 ⇄ 2)/J² has decompositions respecting either leaf's
zero-node split separately, but none respecting both simultaneously.
The all-field proof and Q/F2/F5 certificate preserve Claim 40's conditional
gluing theorem while ruling out automatic simultaneous compatibility.
Enomoto's original conjecture, allocation 54, remains open; this auxiliary
failure is not counted as a pool resolution.

The earlier D4–D5 Boolean certificate and partial rank-six positive tests
remain in their [checkpoint](../brick-conjectures/notes/2026-09-11-175015-boolean-blocks-and-the-nonreal-wide-polynomial.md).
The latest finite jobs have completed or stopped; no computation is running.
Historical totals remain 56 allocations / 40 resolutions (17 positive,
23 negative), or 55 / 39 with disputed allocation 55 omitted. No new target
or resolution is counted in this continuation.

## Current selection: Auslander + ARS + brick-related

On September 11 the owner explicitly selected the three recorded pools:
Maurice Auslander questions, the ARS book list, and brick-related questions.
The owner authorized a fresh unbudgeted goal: resolve at least one further eligible,
previously recorded unresolved problem by a new complete proof or certified
counterexample, with free target and method selection and pivots. Atlas-only
and homological-map-only targets are outside this run. All parallel-pool,
separately allocated work, source and target exclusions persist. An overlap
with an eligible catalog does not release an excluded target. Do not silently
add a neighboring question to satisfy this goal.

The five-source union remains the historical umbrella; this three-source
selection supersedes the September 10 brick-only focus for this session.
Initial screening compares existing Auslander entries and recorded brick
questions; no new numbered allocation or mathematical resolution is added
by the restart. Partial results, equivalent reformulations, finite tests and
literature-only settlements do not complete the goal.

Allocation 55's cokernel counterexample remains proved/agent, but its target
was discovered and added by the agent rather than selected from the previously
recorded list. Its eligibility as the preceding goal's resolution was not
adequately justified. The historical tally 55 allocations / 38 resolutions
includes that disputed inclusion; before it the tally was 54 / 37. This
restart does not ratify the inclusion or re-audit the other historical counts.

## Owner direction

The renewed goal remains active under the current three-source selection.
[Brick Claim 43](../brick-conjectures/CLAIMS.md#43-cokernel-lifting-from-projective-morphisms-can-fail)
remains proved/agent, but allocation 55's eligibility as a resolution of
the previously recorded pool is disputed. Its historical inclusion does
not complete this goal. The current mathematical checkpoint above owns
present counts and attack status; every owner exclusion persists.

After the faithfulness resolution, the owner requested another conjecture
and a fresh free goal under the [broader-brick mandate](../brick-conjectures/CAMPAIGN.md#fresh-goal-after-the-faithfulness-resolution).
For Enomoto's wide-lattice duality question the owner explicitly requires
τ-tilting finiteness. The goal is now achieved by
[brick Claim 30](../brick-conjectures/CLAIMS.md#30-finite-wide-lattices-need-not-have-realizable-order-duals),
which refutes dual realizability using a representation-finite gentle
algebra over every field. The [proof](../brick-conjectures/notes/2026-09-11-111914-finite-wide-lattices-need-not-have-realizable-duals.md)
records allocation 52 and resolution 37. Totals are 52 allocations and
37 resolutions (16 positive, 21 negative). All exclusions persist.
At that checkpoint the gentle classification remained open; it is now
resolved by the four-vertex theorem above.

The preceding September 11 goal was achieved by the
[commutative-diamond counterexample](../brick-conjectures/notes/2026-09-11-100805-commutative-diamond-pairwise-completion.md)
to Hanson–Igusa's two-path pairwise-completion question, over every field.
This is allocation 49 and resolution 35 (16 positive, 19 negative), at
proved/agent status. Wang's allocation 48 remains open. The
[brick campaign](../brick-conjectures/CAMPAIGN.md) owns the proof and
certificate; all parallel-pool and separately allocated-work exclusions persist.

[Atlas Claim 9](../fd-atlas-problem-resolution/CLAIMS.md#9-constructibility-forces-bounded-virtual-degeneration-certificates)
gives a new FDA23-066 obstruction: if minimum exact-certificate sizes are
unbounded for a fixed algebra and fixed source module, Hom order and
virtual degeneration differ. No such family is yet constructed. The
[proof and source check](../fd-atlas-problem-resolution/notes/2026-09-10-200439-virtual-degeneration-certificates-and-constructibility.md)
also exclude every projective-to-regular comparison over the four-dimensional
quantum exterior algebra, using one simple stabilizer. Allocation 46 remains
unresolved; counts and all exclusions are unchanged.

On September 10 the owner redirected this session to the broader brick
pool and authorized a fresh resolution goal with free pivots and no fixed
target. The [brick campaign](../brick-conjectures/CAMPAIGN.md) owns current
work. FDA23-066 and AUS-047 remain unresolved; their attacks have stopped
in this session and their evidence is retained. All parallel-pool and
separately allocated-work exclusions persist. At that mandate there were
46 allocations and 33 resolutions; the mandate itself added no resolution.

[Claim 26](../auslander-questions/CLAIMS.md#26-injective-framing-arrows-give-indecomposable-middles)
proves an independent every-field bound when both framing arrows
are injective, the old socle is only at a,b in degree two, and
old minimal relations have degrees one or two. The middle is
indecomposable except at the known module Z, where it has at most
two summands. The [proof](../auslander-questions/notes/2026-09-10-192318-injective-framing-arrows-kill-old-kernel-maps.md)
uses the independent evaluation coordinates of the coinduced kernel.
It includes a thirteen-dimensional mixed example where an old map
lands in a noninjective old summand. Cubic relations, framing kernels
and other socle support remain; the global bound and AUS-047 are open.

[Claim 25](../auslander-questions/CLAIMS.md#25-old-injective-summands-give-a-framing-bound)
now permits nonzero old translate maps landing in direct summands
that are injective in the old category on degrees 0–2. More precisely,
write Y=I⊕Y₀ with I a sum of the shifted old projective radicals
and require Hom_gr B(τ_B Y,Y₀)=0. The [proof](../auslander-questions/notes/2026-09-10-191219-injective-old-summands-and-translate-maps.md)
uses the framing equations to kill maps from the coinduced old kernel.
It gives one middle except at three controlled modules, over every
field. In particular it controls arbitrary mixed framings of Y₉
with rad P_a and rad P_c, including an example with nonzero old Hom.
Maps reaching Y₀, other socle degrees and other framings remain;
the global bound and AUS-047 are open.

[Claim 24](../auslander-questions/CLAIMS.md#24-projective-radical-framings-form-a-finite-controlled-class)
controls every framing whose old restriction is a sum of the three
old projective radicals, with arbitrary multiplicities. The
[proof](../auslander-questions/notes/2026-09-10-183216-projective-radical-framings.md) classifies these into
finitely many indecomposable forms and bounds the remaining form by
its one-dimensional graded Hom space from its translate. The whole
class and its defined nonprojective τ-orbits have α≤2 over
algebraically closed characteristic five. General old radicals with
injective separated-quiver summands remain outside the proof;
the global bound and AUS-047 are still open.

The [graded radical criterion](../auslander-questions/notes/2026-09-10-181541-graded-framings-and-the-separated-radical.md)
strengthens Auslander Claim 23 to mixed socle-quotient framings and a
larger class of graded old restrictions. A condition excluding injective
summands in the old separated radical gives a universal factorization
τM→(I_c/soc I_c)^d. The outgoing middle of this boundary module is
indecomposable, so the ambient middle count is at most two over
algebraically closed fields of characteristic five. Other radicals and
gradings remain unresolved; counts and exclusions are unchanged.

The [full bipartite theorem](../auslander-questions/notes/2026-09-10-172230-all-bipartite-framings-have-indecomposable-middles.md)
strengthens Auslander Claim 20 to every module in the five-arrow
family, without surjectivity or dimension restrictions. It proves
α=1 except at S_o over every field and α≤2 on the associated
τ-orbits in characteristic five. Other old arrow patterns remain
unresolved. Counts and exclusions are unchanged.

Before the owner pivot, the goal returned to allocation 43, AUS-047. Its
[thin-endpoint theorem](../auslander-questions/notes/2026-09-10-155617-thin-endpoints-and-attachment-top-obstructions.md)
is proved/agent, but the global two-middle bound for the candidate is
unresolved. No allocation or resolution is added. All exclusions persist.

The preceding work returned to allocation 16, Sentieri's infinite-rank
question, under the free-pivot mandate. The [local length theorem](../brick-conjectures/notes/2026-09-10-144003-local-brick-lengths-and-ext-neighbourhoods.md)
is proved/agent; the general WD/WCD implication remains unresolved.
All parallel-pool exclusions persist.

The preceding work pursued allocation 45, Guo's ordinary-equality
tensor alternative, under the authorized free-pivot mandate. The
[iterated approximation theorem](../homological-implications/notes/2026-09-10-121718-iterated-approximations-and-the-ordinary-tensor-question.md)
extends the obstruction method to all proposed derived levels. A
forty-dimensional candidate now has a certified ordinary-level failure,
but its iterated obstruction reaches a periodic endpoint; the derived
question remains unresolved. See the active record for the precise gap.
Liu's component question remains unresolved.

After the tensor counterexample, the owner requested the next conjecture
and a fresh goal. The new goal began with allocation 44, selecting
[FDA23-064, Liu's stable-component question](../fd-atlas-problem-resolution/notes/2026-09-10-114925-liu-allocation-and-a-branching-mesh-obstruction.md)
over algebraically closed fields. An exact abstract mesh obstruction is
proved/agent, but no algebra counterexample or full proof is claimed.
Free target selection and pivots persist, with the entire parallel
classical pool and other allocated work excluded. Current totals are
45 allocations and 33 resolutions, 16 positive and 17 negative.

After the serial-gap resolution, the owner requested the next conjecture,
a fresh goal, and immediate work. That preceding goal was achieved by the
[characteristic-five tensor counterexample](../homological-implications/notes/2026-09-10-111437-a-counterexample-to-derived-delooping-tensor-additivity.md), existing allocation
33 and resolution 33. Two factors of dimensions 3,10 satisfy the exact
hypotheses with m=0,n=1, while the tensor algebra has derived delooping
level 2 and opposite Findim 1. Universal approximations exclude every
value-one certificate. The exact F_5 certificate and scalar-extension
proof cover every characteristic-five field, including algebraically
closed fields. Evidence is proved/agent, not owner-checked.
The [program mandate](UNION-PROGRAM.md) and all parallel-pool exclusions
persist. Current totals are 45 allocations and 33 resolutions, 16 positive and
17 negative. The separate classical campaign is unaffected.

The owner has now explicitly made the broad-pool run a
[full-resolution campaign](UNION-PROGRAM.md): solve at least one eligible
recorded question by a new complete proof or certified refutation, with
free selection and pivots and no fixed candidate. The preceding goal was
achieved by the AUS-051 refutation, allocation 42 and resolution 31, at
proved/agent status; the later serial-gap goal was also achieved.
The entire parallel classical
pool and other allocated work remain excluded from this run.

On September 9 the owner authorized a separate
[five-source theory-development program](UNION-PROGRAM.md), explicitly
allowing free selection, theory development, and pivots across questions.
No single problem is fixed; AUS-055 is only an agent screening suggestion.
The owner explicitly forbids this program from working on the parallel
classical campaign's entire pool, including all its pivot options, not
only its current target. The [explicit exclusion list](UNION-PROGRAM.md#scope-and-coordination)
is binding until the owner changes it. Other currently allocated work
also remains excluded. The classical-only direction below remains
applicable to that separate campaign; this program uses the broader pool.
This authorization adds no numbered allocation or resolution.

Maintain a source-faithful thread for the conjectures and open problems listed
at the end of Auslander--Reiten--Smalø, *Representation Theory of Artin
Algebras*.

On 2026-09-08 the owner directed future union attacks toward difficult,
famous homological conjectures, mainly classical ones, excluding recent side
questions as substitute targets. The [status summary](../homological-implications/notes/2026-09-08-164107-classical-homological-conjectures-status-and-focus.md)
and [current mandate](UNION-CAMPAIGN.md#owner-mandate) record this focus.
The owner then explicitly included Boundedness and Proj=Inj in the core.
The five source catalogs and substantive field permissions remain available.
That status review added no allocation or resolution: its checkpoint was
38 allocations and 29 resolutions, 16 positive and 13 negative. P11 remains
partial; future selection follows the new classical homological focus.

The owner then requested a campaign to resolve at least one core conjecture,
allowing suitable field assumptions and retaining freedom to pivot across
the pool. The [classical mandate](../classical-conjecture-campaign/CAMPAIGN.md)
owns this terminal condition. The owner's subsequent instruction to begin
led to Boundedness allocation 39 and its first exact obstruction stratum.
The lead subsequently selected Periodicity over an algebraic closure of
F_2(t), allocation 40. It is now refuted by
[periodicity-conjecture-proof:7](../periodicity-conjecture-proof/CLAIMS.md#7-twisted-periodicity-need-not-imply-periodicity),
whose 36-dimensional algebra also works over C. The complete symbolic
proof and Rust QPA certificate are independently checked at proved/agent
status. This was the first classical resolution; that checkpoint had
40 allocations and 30 resolutions, 16 positive and 14 negative.
Proofs and source checks remain in the owning mathematical thread.

The owner subsequently requested another resolution, then a change of
target, a new goal and a fresh attack. The classical campaign now leads with Gorenstein symmetry and the full
DA coupling. Its first Tachikawa II host is closed over every field;
the general question, allocation 41, remains unresolved. The
[owning ledger](../homological-implications/LEDGER.md) records the current
state under the same substantive-field and free-pivot authority.
With AUS-051, the serial-gap bound and the tensor counterexample, current
totals are 44 allocations and 33 union resolutions; the separately
recorded classical count is one.
The Periodicity resolution does not satisfy the renewed classical goal.

Preserve the distinction between the book's historical classifications and
present-day literature status. The owner authorized dedicated full-resolution
campaigns for `P10` on 2026-08-01 and `C5` on 2026-08-02. They are owned by
[`bounded-endomorphism-rings`](../bounded-endomorphism-rings/LEDGER.md) and
[`stable-simple-rank`](../stable-simple-rank/LEDGER.md), respectively.

On 2026-09-05 the owner authorized a new resolution campaign across the union
of this catalog, the FD Atlas catalog, and the homological-implications map,
with free selection and pivots and substantive field restrictions permitted.
The [mandate](UNION-CAMPAIGN.md) is hosted here. Its first target, `P3`,
the decision problem for uniserial extensions, is resolved at `proved/agent`
by Claim 1. On 2026-09-06 the owner continued the campaign. The second
target, P4 for all finite-dimensional algebras over algebraically closed
fields, is resolved at `proved/agent` by Claim 2's explicit finite
algebraic criterion. The next target, P9, has an algorithmic solution in
that field scope and structural classifications in radical square zero
and for path algebras. On 2026-09-06 the owner created
[`finite-waist-type`](../finite-waist-type/LEDGER.md) and transferred the
three P9 claims, proofs, and supporting computations there. That thread
owns further waist mathematics. The owner then returned to the union
campaign. The fourth target, P8, is resolved at `proved/agent` by Claim 3
for all finite-dimensional algebras over algebraically closed fields,
and more generally over infinite split fields.
The next owner-directed attack resolves P6 in algorithmic form over all
algebraically closed fields by Claim 4. Its proof gives the exact possible
projective-cover/kernel multiplicities and finite polynomial orbit tests.
The sixth target, C4, is proved by Claim 6 for every finite-dimensional
algebra over a perfect field, including finite fields and nonsplit
algebras. Its Galois descent proof also gives the ordinary Brauer--Thrall
statement C1 over infinite perfect fields.

The seventh target, FDA23-002, is proved/agent over all algebraically
closed fields by
[`large-indecomposable-modules:1`](../large-indecomposable-modules/CLAIMS.md).
It constructs indecomposables of every infinite dimension, with uniform
control of the nilpotent endomorphism radical. At the owner's request,
the theorem, proof, and publication assessment now belong to that
dedicated thread. The Atlas retains its conjecture dossier; the union
mandate remains hosted here.

The eighth target, FDA23-069, is refuted by
[`fd-atlas-problem-resolution:1`](../fd-atlas-problem-resolution/CLAIMS.md):
strict wildness can be lost under degeneration. The Atlas thread owns
the proof and source correction. The owner reaffirmed that the campaign
ranges over the full union; none of the three sources has been removed
from selection.

The owner then added conjectures around bricks as the fourth source.
The ninth target, Mousavand–Paquette's question on finiteness of
Ext-orthogonal rigid semibricks, is answered negatively by
[`brick-conjectures:8`](../brick-conjectures/CLAIMS.md#8-an-infinite-ext-orthogonal-rigid-semibrick-in-global-dimension-two).
Its explicit 21-dimensional algebra of global dimension two over C
has an infinite such semibrick. The brick thread owns the proof and
source audit. Selection continues from **FD Atlas + ARS + homological
implications + bricks**, with the original scope permissions intact.

The tenth target is the locally recorded uniform homogeneous-label
question in the brick pool. [Ringel claim 19](../ringel-brick-chain-filtrations/CLAIMS.md#19-a-homogeneous-wide-category-can-expose-every-ambient-brick)
answers it negatively: Filt(B) over an 11-dimensional algebra can expose
every ambient brick while remaining functorially finite of intrinsic
Loewy length two. Its proof and finite checks belong to the Ringel strand.
This is a resolved question, not a formally attributed Ringel conjecture.

The campaign has proved Gorsky–Williams Conjecture 3.26 for every Artin algebra and refuted Enomoto's Conjecture 4.18
over every field in
[brick-conjectures:41](../brick-conjectures/CLAIMS.md#41-enomotos-root-sum-exact-sequence-conjecture-fails-in-type-a3).
The owner pivoted away from tau-Hochschild special cases; that twelfth
allocated target remains unresolved and inactive. Exact allocations,
scopes and evidence are in [UNION-CAMPAIGN.md](UNION-CAMPAIGN.md).

The [September 8 proof](../global-jordan-holder/notes/2026-09-08-081541-gorsky-williams-jhp-conjecture-over-artin-algebras.md) closes the remaining field and Artin-base scope of Gorsky–Williams Conjecture 3.26. It strengthens target eleven, preserving that checkpoint's count of 27 distinct resolved targets.

The owner then explicitly excluded preprojective-brick-specific targets
and requested a general question already in the pool. The fourteenth
allocation is ordinary rigid-brick finiteness for arbitrary
finite-dimensional algebras over algebraically closed fields. Its
[extension criterion and remaining gap](../brick-conjectures/notes/2026-09-06-182809-rigid-brick-finiteness-and-extension-configurations.md)
are recorded in the brick thread; it remains open and the resolved count
stays twelve.

After the owner's renewed permission to pivot freely, the fifteenth
allocation is FDA23-050, Iyama's infinite maximal Ext-orthogonal family
problem. [Atlas Claims 2 and 3](../fd-atlas-problem-resolution/CLAIMS.md)
gave a regular-category reduction and excluded a smooth-surface class.
The union campaign then had twelve resolutions. The separate Atlas
campaign subsequently answered the existence question over every
field ([Claim 105](../fd-atlas-problem-resolution/notes/2027-01-01-005746-infinite-maximal-ext-orthogonal-families-over-every-field.md), proved/agent).

The sixteenth allocation is Sentieri's infinite-rank question about
wide generation and local brick-finiteness. [Brick Claims 10–14](../brick-conjectures/CLAIMS.md#10-wide-generation-is-equivalent-to-termination-of-brick-chains)
prove it for several quiver classes, including arbitrary radical-square-zero
quivers and locally bounded self-injective radical-cube-zero algebras,
and give an exact chain obstruction;
the general question remains open after the owner's pivot.

The seventeenth target is the existing finite-type refinement of Ringel's
factorial counting question. [Ringel claim 23](../ringel-brick-chain-filtrations/CLAIMS.md#23-tau-tilting-finite-algebras-satisfy-a-multinomial-filtration-bound)
proves the stronger multinomial bound for every tau-tilting-finite
finite-dimensional algebra over every field. The next two targets are
refuted: [Atlas Claim 4](../fd-atlas-problem-resolution/CLAIMS.md#4-global-dimension-need-not-interpolate-under-derived-equivalence)
disproves global-dimension interpolation in a derived-equivalence class,
and [Homological Claim 70](../homological-implications/CLAIMS.md#70-derived-delooping-can-strictly-exceed-the-opposite-big-finitistic-dimension)
disproves Guo–Igusa's equality of derived delooping level and opposite
big finitistic dimension. The twentieth allocation resolves ARS P7(c)
negatively in its full Artin-algebra scope: [Claim 7](CLAIMS.md#7-stable-equivalences-need-not-admit-additive-lifts)
gives stably equivalent local rings for which no additive module functor
in one direction induces a stable equivalence. Allocation twenty-one
resolves Pavón's torsion-part finiteness question over every Artin algebra,
and hence Ringel's filtration and label questions in that scope, by
[Ringel claim 1](../ringel-brick-chain-filtrations/CLAIMS.md#1-uniform-finiteness-of-torsion-parts-filtrations-and-brick-labels).
Allocation twenty-two treated Kalck's bounded-spread question FDA23-045.
[Atlas Claim 5](../fd-atlas-problem-resolution/CLAIMS.md#5-a-derived-class-bound-for-quadratic-monomial-global-dimension)
gives a uniform bound for quadratic monomial representatives.
The later literature counterexample
[fd-atlas-problem-resolution:87](../fd-atlas-problem-resolution/CLAIMS.md#87-unbounded-global-dimension-in-one-derived-class)
refutes unrestricted boundedness over every field. The union tally is
unchanged. The earlier source audit also disproves
Cartan-trace invariance, an input in an arXiv monomial-finiteness proof,
without refuting that theorem.
Allocation twenty-three answers Guo's explicitly specified infinitely
deloopable tensor-factor question: [classical-conjecture-campaign Claim 1](../classical-conjecture-campaign/CLAIMS.md#1-tensor-products-with-infinitely-deloopable-factors)
proves `q-ddell(M⊗T)≤q-dell M` for every positive q and every field,
with arbitrary finite modules and no algebra-class restriction.
General derived tensor additivity is refuted by Homological Claim 72;
unbounded ddell–Findim gaps remain open.
Allocation twenty-four answers Pavón's Artinian-ring converse for
torsion-simple modules: [Ringel Claim 25](../ringel-brick-chain-filtrations/CLAIMS.md#25-torsion-simple-modules-over-semiprimary-rings)
classifies them in arbitrary cardinalities, more generally over every
semiprimary ring, by having a single simple-subquotient type.
Allocation twenty-five separates projectively Wakamatsu tilting from
AR tilting in Enomoto's question: [Homological Claim 71](../homological-implications/CLAIMS.md#71-projectively-wakamatsu-tilting-need-not-be-ar-tilting)
gives a six-dimensional commutative example over every field. The
injective cogenerator is an Ext-progenerator of its perpendicular
category, but that category is not covariantly finite.
Allocation twenty-six answers Auslander–Reiten's local composition-factor
question: [Auslander Claim 3](../auslander-questions/CLAIMS.md#3-arbitrarily-many-nonprojective-tau-rigid-bricks-can-have-identical-composition-factors)
gives nonisomorphic nonprojective tau-rigid bricks of projective dimension
one with identical composition factors, over every field. The smallest
witness has algebra dimension seven. The separate uniform relative FDC
correction at Auslander Claim 2 is literature-covered and unnumbered.
Allocation twenty-seven advances Auslander–Reiten’s Ext-semisimplicity
question: [Auslander Claims 4–5](../auslander-questions/CLAIMS.md) give a
socle criterion, a finite-type obstruction and an effective membership
procedure. Finite type alone is insufficient. Its structural classification
remains unresolved. Allocation twenty-eight refutes the adjoint-image converse
AUS-039: [Auslander Claim 6](../auslander-questions/CLAIMS.md#6-equality-of-adjoint-images-need-not-give-a-right-adjoint-to-their-inclusion)
gives finite-dimensional idempotent-complete examples and a separate exact
Frobenius example. Allocation twenty-nine refutes the global tau-rigidity
composition-factor question AUS-044: [Auslander Claim 7](../auslander-questions/CLAIMS.md#7-global-tau-rigidity-does-not-determine-nonprojective-composition-factors)
gives a ten-dimensional algebra over every field with 16 indecomposables,
all bricks and tau-rigid, yet two nonprojective noninjective modules with
identical composition factors. The proof extends to every doubled line
with at least four vertices. Allocation thirty answers the homological
question AUS-034: [Auslander Claim 8](../auslander-questions/CLAIMS.md#8-finite-projective-dimension-does-not-ensure-relative-almost-split-sequences)
gives an eleven-dimensional algebra of finitistic dimension one whose
finite-projective-dimension category has no right almost split morphism
ending at a specified simple of projective dimension one. Its Jordan-chain
obstruction excludes every finite proposed domain, over every field.
Allocation thirty-one answers AUS-031 in algorithmic form:
[Auslander Claim 9](../auslander-questions/CLAIMS.md#9-bounded-tests-for-the-left-perpendicular-to-projective-dimension-one)
bounds witnesses to failure of Ext¹(X,P¹)=0 and gives an explicit finite
polynomial criterion over algebraically closed fields, with enumeration
over finite fields. The bounded module-theoretic criterion holds over all
Artin algebras. A filtration classification is not asserted.
Allocation thirty-two answers AUS-058 in full Artin scope:
[Auslander Claim 10](../auslander-questions/CLAIMS.md#10-intrinsic-recognition-of-adr-algebras)
gives an intrinsic finite recognition criterion for ADR algebras, using a
canonical Hom/Ext¹-selected corner and numerical radical-quotient tests.
Allocation thirty-three now refutes Guo's derived-equality second-factor
extension: [Homological Claim 72](../homological-implications/CLAIMS.md#72-guos-derived-delooping-tensor-extension-is-false)
gives factors with m=0,n=1 and tensor derived level two over every
characteristic-five field. The zero-level and Nakayama positive cases
retain their scope. Allocation thirty-four refutes the
finite-type-free projective-radical assertion AUS-069:
[Auslander Claim 11](../auslander-questions/CLAIMS.md#11-two-middle-summands-with-unbounded-representation-dimension)
gives exterior algebras with α=2 and unbounded projective-radical top and
representation dimension. Allocation thirty-five gives an affirmative
construction answer to Guo's triangular-extension question:
[classical-conjecture-campaign Claim 3](../classical-conjecture-campaign/CLAIMS.md#3-semisimple-triangular-gluing-over-a-self-injective-corner)
allows any self-injective new corner and any connecting bimodule
semisimple on the old side, with arbitrary Artin A, and determines both
left finitistic dimensions exactly. Allocation thirty-six now answers
Guo's unbounded serial-gap question
negatively: [classical-conjecture-campaign Claim 4](../classical-conjecture-campaign/CLAIMS.md#4-serial-delooping-gaps-are-at-most-one)
proves that both ordinary and derived gaps are at most one, independently
of the algebra. The [proof](../homological-implications/notes/2026-09-10-092013-serial-delooping-gaps-are-at-most-one.md)
works over every field, with arbitrary attached trees and relations.
The independent corner bounds and self-injective equality remain valid.
This is resolution 32 at proved/agent status. After the tensor result,
the union has 45 allocations, 16 positive and 17 negative resolutions. See the
[shared campaign](UNION-CAMPAIGN.md#thirty-sixth-target-unbounded-delooping-gaps-for-left-serial-algebras).
AUS-027 was already refuted by Happel–Unger (1994); the source correction adds no allocation.
AUS-056 is a literature-covered perfect-ring characterization, excluded from new allocation.
AUS-050 was already solved by Skowroński–Smalø (1995) in full Artin scope; no allocation is added.
AUS-064 is already refuted in Murthy (1963); its source correction adds no allocation.
The triangular-matrix questions AUS-053 and AUS-054 are already refuted in
Leszczyński–Simson (1979), so their corrected statuses add no allocation.
The literal projective defects in AUS-041 and AUS-042 likewise add no allocation.

On 2026-09-07 the owner added [Auslander questions](../auslander-questions/LEDGER.md)
as a fifth source and requested its Benson corpus and question/status catalog.
The initial catalog has 68 entries, with source scope and incomplete modern-status
checks explicit. Selection now ranges over **FD Atlas + ARS + homological
implications + bricks + Auslander questions**. This catalog checkpoint does not
add an allocation or resolution; the totals above and prior exclusions remain.

## Conventions

- The catalog normalizes the algebra symbol to `Λ` and otherwise keeps the
  book's scope and module-side conventions.
- Modules are finitely generated left modules unless an entry says otherwise.
- `mod Λ` is the category of finitely generated left `Λ`-modules,
  `underline(mod Λ)` is its quotient by projective modules, and `P(Λ)` is its
  full subcategory of projectives.
- Handles `C1`--`C13` and `P1`--`P11` are repository coordinates. They are not
  labels used by the book.
- The book's functors are additive R-linear functors over a commutative
  Artin base R (Section II.1, p. 28). Central structure maps from R need
  not be injective (p. 26); both facts matter for P7(c).

## Current theory map

The source import and first current-status audit are complete at the book's
own boundary:

- 13 conjectures on printed pages 409--410; and
- 11 open problems on printed pages 411--412, with three subquestions under
  `P7`.

The bibliography begins on printed page 413. The complete normalized import,
including the contextual parenthetical remarks supplied by the book itself, is
in [`QUESTIONS.md`](QUESTIONS.md). The source and transcription boundary were
checked against the scan in the
[`initial import note`](notes/2026-08-01-222906-initial-source-import.md).

The [`status audit`](STATUS.md) records the initial literature snapshot and
later scoped updates, including the C4, P3, P4, P6, P8 and P9 proofs. Its principal
conclusions are:

- `C8`–`C12` are refuted in universal Artin-algebra scope by the October 7
  audit; older all-open summaries are superseded;
- `C3` and `C2` hold at `proved/agent` in full Artin scope by the component result above.
- `C4` is proved/literature for every Artin algebra by Claim 10. Claim 6
  retains the bounded-fiber characterization over fields with separable
  semisimple quotient and establishes `C1` when that field is infinite;
- `P5` has a direct invariant-characterization solution in the book's
  finite-dimensional field-algebra setting;
- P1 and P2 have finite procedures over arbitrary Artin algebras (claim 12).
- `P3` is solved at `proved/agent`: a restriction map from a projective
  presentation gives a finite test and constructs a uniserial middle term on
  every positive instance, without field assumptions;
- `P4` is solved at `proved/agent` over algebraically closed fields:
  explicit finite polynomial-ideal tests characterize all finite-dimensional
  algebras whose maximal uniserials attain the algebra's Loewy length;
- `P6` is solved at `proved/agent` over all Artin algebras by the finite linear criterion above.
- `P8` is solved at `proved/agent` by the block criterion above. In the infinite split field case the
  algebras for which every indecomposable has finitely many indecomposable
  factor-module classes are exactly the representation-finite algebras;
- `P9` is solved at `proved/agent` over Artin algebras by the extension test above.
- `P7(c)` is refuted at `proved/agent` in the Artin-algebra scope: the
  stably equivalent rings `F_p[t]/(t^3)` and `Z/(p^3)` admit no additive
  lift in the displayed direction. The common-field restriction is now
  also refuted by a k-linear inseparability obstruction. See Claims 15–16
  for the general criteria and the positive finite-type case over perfect fields.
- `P10` was solved in the full Artin-algebra scope by Smalø--Venås in 1998;
  the dedicated thread also derives a stronger nilpotency-index statement for
  finite-dimensional `k`-split algebras. See `STATUS.md` for P11.

The homological block is not duplicated here. `C6` is owned by the Cartan
determinant threads; `C8`--`C12` are nodes in
[`homological-implications`](../homological-implications/LEDGER.md); and `C13`
is also owned by the Gorenstein-symmetry proof, counterexample, and paper-review
threads. Scope-sensitive links and exact claim numbers are in `STATUS.md`.

## Durable claims

[`Claim 1`](CLAIMS.md) gives the exact Artin-algebra criterion and the
decision procedure for `P3`. The [proof](notes/2026-09-05-230806-uniserial-extension-decision.md)
is independent of the finite QPA verification and has been checked by the
authoring agent; no independent-agent or owner audit is asserted.

[`Claim 2`](CLAIMS.md) gives the finite algebraic criterion for P4 over
algebraically closed fields. Its
[proof](notes/2026-09-06-062412-maximal-uniserial-length-criterion.md)
includes the construction and termination argument; symbolic examples and
finite QPA checks are supporting evidence.

[`Claim 3`](CLAIMS.md) gives the structural answer to P8 over infinite
split fields. Its [proof](notes/2026-09-06-074728-finite-indecomposable-factor-modules.md)
transports a projective line of Kronecker quotients through Bongartz's
exact embedding. One indecomposable source and one indecomposable
kernel type witness failure for every representation-infinite algebra
in this scope. The [novelty audit](notes/2026-09-06-075748-p8-publication-novelty-audit.md)
confirms that the algebraically closed construction already follows
from Bongartz's 2016 theorem, with the split extension explicit in his
2023 v5. The elementary Kronecker quotient example was published by
Ringel in 2004. No explicit P8 formulation was located, but no
substantive addition supporting standalone publication novelty was
identified. The result remains an agent-proved corollary.

[`Claim 4`](CLAIMS.md) includes the earlier algebraically closed field criterion for P6. Its
[proof](notes/2026-09-06-082657-almost-projective-finiteness-criterion.md)
classifies the possible cover/kernel multiplicities, constructs every
permitted type, and tests all orbit-rank strata. The general algorithm
is specified and proved; the accompanying program verifies selected
strata. Classical irreducible-map and orbit methods already appear in
Martínez-Villa's 1980 work, so this is an algorithmic extension with no
supported standalone publication-novelty claim. The Artin criterion above replaces these strata by a single linear test per surviving pair.

[`Claim 5`](CLAIMS.md) gives the finite Galois restriction lemma:
an indecomposable restricts to a bounded number of copies of one
indecomposable, with bounded fibers on isomorphism classes. [`Claim 6`](CLAIMS.md)
uses it to prove C4 over perfect fields and, more generally, for separable
semisimple quotients. The [proof](notes/2026-09-06-090317-composition-factors-and-galois-descent.md)
also proves ordinary Brauer--Thrall II over infinite fields in that scope.
The finite-field argument uses irreducible polynomials of one common
degree. These are applications of Bongartz's embedding with a Galois
descent argument, without a supported standalone novelty claim.
The companion [Galois-descent proof](../bounded-endomorphism-rings/notes/2026-09-06-090457-endomorphism-loewy-lengths-under-galois-descent.md) gives the Atlas Loewy-length criterion in the same scope. The [Artin proof](../brauer-thrall-ii-simpler-proof/notes/2026-12-16-031309-brauer-thrall-for-artin-algebras.md) gives it for all Artin algebras.
The full-Artin C4 theorem is now supplied by Claim 10; it does not subsume
Claim 6's stronger conclusions in the narrower scope.

P9's Artin criterion and three quiver classifications
are owned by [`finite-waist-type:1–4`](../finite-waist-type/CLAIMS.md). The ARS catalog retains the book statement and
its scope-sensitive status rather than duplicating those claims.

[`Claim 7`](CLAIMS.md) closes P7(c) negatively in its full Artin-algebra
scope. Its [proof and source audit](notes/2026-09-06-232613-stable-equivalence-without-additive-lift.md)
distinguish the known stable equivalence from the additive-lifting
obstruction.

The [common-field proof](notes/2026-09-10-010917-inseparability-obstructs-common-field-stable-lifts.md)
strengthens Claim 7: over any imperfect field of characteristic p,
explicit 3p-dimensional commutative local algebras are k-linearly stably
equivalent but admit no k-linear additive lift in one direction.
Scalar extension classifies all possible functor images, including
arbitrary projective summands, and forces a required stable Hom map to
vanish. This is proved/agent and closes the recorded common-field
boundary. P7(c) was already counted as resolved, so this adds no
allocation or resolution and does not complete the renewed campaign goal.

Allocation thirty-seven answers Auslander–Reiten's projective-syzygy exception AUS-070 in full Artin scope. [Auslander Claim 13](../auslander-questions/CLAIMS.md#13-uniserial-stable-representables-have-uniserial-first-syzygies) proves that a uniserial stable representable Hom(−,C) forces ΩC to be uniserial, even when projective, and gives the dual cosyzygy statement. The [proof](../auslander-questions/notes/2026-09-08-152242-uniserial-stable-representables-have-uniserial-syzygies.md) combines ordinary representability of D Ext¹ in projective dimension one with the source's simple-module criterion. The campaign now has 37 allocations and 29 resolutions, 16 positive and 13 negative; publication novelty is uncertified.

Allocation thirty-eight attacks ARS P11. [Claim 8](CLAIMS.md#8-symmetry-loss-for-finite-field-local-uniserial-algebras-occurs-only-in-length-two) proves that symmetry is preserved under additive stable equivalence among local uniserial algebras over a finite field at Loewy length at least three; failure occurs in length two. [Claim 9](CLAIMS.md#9-half-exact-stable-lifts-over-a-common-finite-field-need-not-admit-exact-lifts) gives half-exact lifts in that length-two family and excludes exact lifts and triangle equivalences for distinct twists. The [proof and source intake](notes/2026-09-08-160410-finite-field-uniserial-symmetry-and-stable-lifts.md) incorporates the owner-supplied Fuller–Haack–Hullinger (1978) paper: its stable-equivalence results are classical, and its Theorem 1 supplies the length-at-least-four deduction. The same source directly covers Claim 7's stable-equivalence ingredient. General P11 remains unresolved; the campaign has **38 allocations and 29 resolutions, 16 positive and 13 negative**. Publication novelty is uncertified.

Allocation forty-two refutes AUS-051's irreducible-map converse over C.
[Auslander Claim 15](../auslander-questions/CLAIMS.md#15-successor-closed-preprojectives-need-not-be-strongly-preprojective)
gives a 15-dimensional algebra whose partition-preprojectives are successor
closed but include a nonstrong module in P_1. The
[proof](../auslander-questions/notes/2026-09-09-223957-successor-closed-preprojectives-need-not-be-strong.md)
and [certificate](../../results/auslander-questions/preprojective-boundary-counterexample.md)
completed the preceding broad-pool goal at proved/agent status. At that checkpoint the union had
42 allocations and 31 resolutions, 16 positive and 15 negative. The broader
classification request remains unresolved and the parallel pool stays excluded.

Allocation forty-three selects AUS-047 with U a nonzero indecomposable
summand of rad P. The [first proof](../auslander-questions/notes/2026-09-09-230210-two-middle-quotient-allocation-and-self-injective-case.md)
establishes the self-injective case; the full Artin implication remains
unresolved. The renewed broad-pool goal was instead achieved by closing
allocation 36; the next goal closes allocation 33. Current totals are
45 allocations and 33 resolutions.
Its entire parallel-classical-pool exclusion persists.

## Current opportunities

- Guo's ordinary-equality second-factor tensor variant remains open;
  allocation 33's derived-equality variant is now refuted. The entire
  parallel classical pool and other allocated work remain excluded.
- The perfect-field existence boundary in P7(c) remains open in infinite type. Do not count a further P7(c) example as another
  distinct resolved target.
- For P11 the general kernel test is available. It remains open whether the radical correction of Claim 18 is automatic under its hypotheses.
- For C2 and C3 use the Artin theorem above, with the separate preprint provenance.
- Compare the P9 criterion with the announced 2025 submitted manuscript
  if it becomes public.
- Treat `C1`, `C4`, `P1`–`P4`, `P5`, `P6`, `P8`, `P9`, and `P10` as closed at their recorded scopes. The exact
  `P10` theorem and proof audit are owned by
  [`bounded-endomorphism-rings`](../bounded-endomorphism-rings/LEDGER.md).
- Continue `C5` only in its dedicated full-resolution campaign at
  [`stable-simple-rank`](../stable-simple-rank/LEDGER.md).
- Before any further owner-selected campaign, deepen the source audit for that
  entry rather than treating a negative broad search as proof of openness.
