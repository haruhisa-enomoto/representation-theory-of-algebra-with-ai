# Campaign: no-gap counterexample search over non-split artin algebras

Status: approved (owner, 2026-09-02, "go for campaign for counter-example
oriented, use QPA")

Current factual boundary (2026-10-23): [finite-type no-gap now holds for every
Artin algebra](../multiplicative-basis-conceptual-proof/notes/2026-10-23-075402-artin-companions-and-composition-vector-transfer.md)
at proved/agent level, not independently audited. The Artin companion reduces
it to the [recorded arbitrary-field case](notes/2026-10-12-132848-finite-type-no-gap-over-arbitrary-fields.md).
This rules out every representation-finite counterexample stratum, including
mixed characteristic. The representation-infinite historical target is not
thereby solved or parked.

Subsequent owner direction (2026-10-12): attack representation-infinite no-gap
over perfect fields and develop new theory as needed. The current directed
investigation establishes [nonsplit socle gluing and the nonuniserial-corner
case](notes/2026-10-12-135607-nonsplit-socle-gluing-and-the-minimal-infinite-boundary.md).
The [valued-species continuation](notes/2026-10-12-143834-valued-species-local-algebras-and-weighted-lengths.md)
also settles two-vertex species over every field, local algebras over perfect
fields, and hereditary and radical-square-zero algebras over finite fields.
Any least-dimensional perfect-field counterexample must be nonlocal minimal
representation-infinite, with uniserial corner bimodules, loop rank at most one,
and nonloop arrow valuation product at most three. The general remaining class
is not resolved; these are constructing-agent proofs, not independently audited.
This updates the mathematical boundary, not the original campaign's broad
completion standard.

The [ray/covering continuation](notes/2026-10-12-152207-nonsplit-covering-transport-and-coefficient-ray-structure.md)
proves composition-length and indecomposability transport over every field,
closing the branch with a torsion-free cover exhausted by representation-finite
convex pieces. It also excludes monomial invertible-coefficient algebras with
unbounded admissible reduced walks. Standardness and a free cover are obtained
for uniform central-division coefficients. The [absolute-model continuation](notes/2026-10-12-163622-absolute-models-and-central-division-no-gap.md)
now closes that infinite-type convex-piece branch: split geometrically tame-
concealed vectors have absolute models over perfect fields; split infinite-type
algebras over every field have every length with scalar endomorphism residue.
Consequently no-gap holds over every field when all vertex endomorphism division
rings are central over the ground field, and for every constant division
extension of a split algebra. Any remaining perfect-field counterexample needs
a genuine vertex-center extension, even after central coefficient-field
normalization. General no-gap remains open; these results are proved/agent,
not independently audited.

The [center-holonomy continuation](notes/2026-10-12-171433-unwinding-center-holonomy-and-monomial-species.md)
settles every finite-dimensional monomial species with invertible arrows over
every field, not just the earlier unbounded-walk subcase. More generally an
invertible-arrow presentation satisfies no-gap when its center holonomy factors
through a torsion-free quotient of its walk group. The resulting common-central-
field cover requires no interval-finiteness or convex-exhaustion hypothesis.
Existence of such a presentation in all remaining rank-one cases, and the genuine
small-valued cases, remain unresolved; status is proved/agent without independent
audit.

## Exact target

BT0(A): if an artin algebra `A` has an indecomposable finitely generated
module of length `n > 1`, it has one of length `n-1`. The campaign seeks an
artin algebra violating BT0. By ledger claim 3 this is the same as a
counterexample among Hom-finite abelian categories over a commutative
artinian ring. Length means composition length.

## Scope and exclusions

- Counterexample oriented. A proof of BT0 for a stratum is welcome progress
  but not the target.
- Engine: the Python binding `qpa` of the Rust QPA port (owner said "QPA";
  repository policy routes live computation to the Rust port, not GAP).
- Historical primary route, now excluded by the finite-type theorem: the
  descent stratum of catalog claim 4. For a representation-finite split
  algebra `B_0 = F_q Q/I` and a quiver automorphism `ρ` of order `d`,
  the corresponding descended algebra `A` has length set
  `{ Σ_v |⟨ρ⟩_v| [N:S_v] / |⟨ρ⟩_N| : N ∈ ind B_0 }`. Search this set for a
  gap. This is a record of the earlier search, not a current finite-type route.
- Further exclusions by catalog claims: hereditary or radical-square-zero
  finite-field algebras (claim 5, now unconditional); perfect-field local
  algebras and high-valuation arrow quotients (claim 13); and any length `≤ L`
  with `L` the largest local or colocal length (claim 6).
- Owner exclusions: none stated.
- Resource limit: strata under an hour; pilot before batch.

## Resolution standard

A certified refutation is an explicit artin algebra `A` (given as a
descent datum `(F_q, Q, I, ρ)` or directly), a computed complete list
`ind A` or `ind B_0` with completeness certificate (exhausted AR knitting),
the orbit-weighted length multiset, and a gap. The verifier must recheck the
`ρ`-twist orbits and the length formula independently of the search
program. The descent bijection (claim 4) is the mathematical bridge and
must be stated in the note.

## Return conditions

- A candidate gap found: stop, verify, report to owner before any
  publication step.
- All planned strata closed negative: report scope and hand back.
- Engine limitation (for example, `ρ` acting on arrows by nontrivial
  scalars, or non-Galois descent) that the route cannot express.
