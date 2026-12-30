# Thread: syzygy-dynamics counterexamples

Status: dormant / legacy (Xi-transfer campaign exhausted 2026-09-01; first allocation Extension externally refuted in char 0 & `𝔽₂`)
Active mode: none (dormant)
Last updated: 2026-11-30T21:40:34+09:00 by Codex (Extension Conjecture audit)
Claim catalog: none
Active state: none
Campaign contract: [CAMPAIGN.md](CAMPAIGN.md)

## Paper attribution — 1 October 2026

Recent delooping papers report strict and unbounded gaps and failure of tensor additivity. Chang–Tang’s revised completion paper retains its counterexamples. These are source attributions, not new counterexamples constructed in this thread.

Statement and version comparisons: [delooping](../homological-implications/notes/2026-10-01-230025-recent-paper-attributions.md#delooping); [tilting](../homological-implications/notes/2026-10-01-230025-recent-paper-attributions.md#tilting). Proofs were not audited in this update.

## Owner direction

The owner authorized a full-resolution counterexample campaign on 2026-09-01
and replaced its scope later that day. The current mandate is to construct a
genuinely new counterexample to any exact open conjectural assertion in
representation theory by using a load-bearing mechanism from, or a clear
generalization of, Xi--Zhang's singular-presilting construction. The target
pool is no longer restricted to `homological-implications`; the method is no
longer unrestricted. The exact revision and release decision are recorded in
[`2026-09-01-191732`](notes/2026-09-01-191732-xi-transfer-mandate-and-extension-release.md).

The Extension Conjecture was released unresolved by owner direction after
several construction strata. It is not the active target. Tau-Han was briefly
audited as a possible successor under the superseded homological-only scope,
but was never allocated. The campaign is currently selecting a new target by
direct Xi-transfer fit.

The first method-led selection pass is recorded in
[`2026-09-01-200128`](notes/2026-09-01-200128-first-method-led-target-screen.md).
No conjecture was allocated. Direct versions of Stable Brick,
Auslander--Reiten component finiteness, Gorenstein-projective/Tachikawa
realization, bounded-length torsion connectivity, Co-Gorenstein extension
closure, and periodic mutation failed the Xi-transfer feasibility gate. The
general presilting-completion question was excluded because finite-dimensional
counterexamples already exist.

The second method-led selection pass is recorded in
[`2026-09-01-211819`](notes/2026-09-01-211819-second-method-led-selection-closure.md).
No conjecture was allocated.  It corrects two closed literature leads,
proves/agent that the natural Xi module family has nonzero ordinary Ext in
every positive degree, and closes the direct Finitistic Auslander, reversible
periodicity, self-injective weak-simple-minded, stable-equivalence,
Gorenstein-generator, and CKW terminology routes.  The two passes exhaust the
currently credible direct Xi-transfer targets, so the campaign is at its
unresolved return condition and awaits new owner direction rather than
continuing by unrelated methods.

## Conventions

- `Xi--Zhang mechanism` denotes the audited
  construction recorded as
  [`homological-implications:68`](../homological-implications/CLAIMS.md#68-the-singular-presilting-conjecture-is-false-in-positive-characteristic).
  It is now a required load-bearing source or ancestor of the final
  construction, not merely motivation.
- When Xi--Zhang's construction is relevant, distinguish its potentially
  reusable ingredients:
  parameterized syzygy dynamics, nonfaithful stabilization, positive-characteristic
  inseparability, and direct generators-and-relations construction.
- A possible analogy is not evidence for a counterexample.  Any future target
  needs an exact named statement, hypotheses, and a finite or otherwise
  checkable failure certificate.
- `Eligible target` means an exact open conjectural assertion in
  representation theory with a primary source and checkable scope. It need
  not be named or represented in the current implication graph.

## Released first allocation

The first allocation (Extension Conjecture) now has external counterexamples in characteristic zero ([extension-conjecture-proof:100](../extension-conjecture-proof/CLAIMS.md#100-a-loop-with-last-self-extension-in-degree-eight), `proved/literature`, last marked projective in degree 8) and over `𝔽₂` at finite global dimension ([fd-atlas-problem-resolution:86](../fd-atlas-problem-resolution/CLAIMS.md#86-a-loop-at-finite-global-dimension), `proved/literature`). Several other screened September 1 targets (Stable Brick/E-finiteness, AR component finiteness, Finitistic Auslander, Periodicity, Tachikawa/ARC) have also since been resolved in their owning threads.

The audited Xi--Zhang result belongs to `homological-implications`; this thread
owns the new construction campaign and any future transfer analysis. The
Extension Conjecture was the first construction target. For a split basic
algebra and a simple `S_x`, the exact failure certificate is that the marked
projective `P_x` occurs in `P_1` of the minimal resolution but disappears from
all sufficiently late `P_n`.  The existing proof thread supplies a
12-dimensional two-vertex near-miss in which the marked projective disappears
in degree three but returns periodically in degree four.  The first
construction stratum starts from that packet and tests whether a deformation
or splice can replace the forced return by a permanently away-supported
syzygy cycle.

The first stratum is now recorded in
[`2026-09-01-145927`](notes/2026-09-01-145927-first-extension-strata-and-xi-funnel.md).
The elementary quadratic, doubled-relation, and one-way splice packets all
returned to the marked vertex in their stated finite windows.  A new
Xi--Zhang-corner funnel realizes the Pagoda prefix `(1,1,1,1)`, but degree
four returns with multiplicity four over `Q` and multiplicity two in the
derivative-zero `GF(2)` specialization. Thus the Frobenius mechanism changes
the correction block but does not yet kill it.

The corrected kernel analysis is recorded in
[`2026-09-01-153651`](notes/2026-09-01-153651-omega-four-correction-and-radicalization.md).
For the `GF(2)` funnel, the two marked minimal generators of `Omega^4` in
the cover `P_1 direct-sum P_2^3` are `(a,0,0,0)` and `(0,c*a,0,0)`.
The exact remaining design condition for this prefix is that the marked top
of the degree-three kernel vanish while the resulting away kernel retains an
all-degree annihilator recursion. A full-radical 32-case reverse-transport
census and a 28-case auxiliary radicalization census found no handoff in their
exact finite scopes.

The two-column matrix and relative-endomorphism continuation is recorded in
[`2026-09-01-172546`](notes/2026-09-01-172546-two-column-and-endomorphism-obstructions.md).
The complete 256-case `GF(2)` quadratic two-column stratum has 161
finite-dimensional cases. Its only three marked-zero cases all have profile
`1,1,1,0,1,1,1,0,1`; the apparent cubic absorber moves the marked return one
degree earlier. The Xi orbit quotient `N` also cannot serve as the marked
summand of `End_B(X direct-sum N)`: `rad End_B(N)` has square zero, so any
surviving loop has a strict square-zero representative and propagates in all
degrees. Larger cyclic target modules can have a non-square-zero loop, but
the verified coefficient strata remain recurrent through degree five.

The attempted multi-step continuation is recorded in
[`2026-09-01-175355`](notes/2026-09-01-175355-self-extension-square-zero-trap.md).
Every self-extension `0 -> U -> V -> U -> 0` carries the canonical nonzero
square-zero endomorphism `V -> U -> V`. If it survives as a marked loop, the
strict-square-zero propagation theorem forces self-Ext in every degree. For
indecomposable nonisomorphic `U,V`, adding an away copy of `U` makes the two
factor maps radical, so their composite falls into the square of the radical.
Thus a longer Xi module does not by itself supply the needed loop. A viable
relative-endomorphism construction must instead start with a loop having no
square-zero representative, whose nonzero square is killed only by
factorization through away summands.

The full two-reverse-bridge continuation is recorded in
[`2026-09-01-184418`](notes/2026-09-01-184418-full-two-bridge-transport-closure.md).
Over `GF(3)`, all `3^8=6561` linear transport matrices were tested; exactly
234 satisfy the associativity equations, and all 234 are finite-dimensional
with the full reverse block intact. They split exactly into 171 period-four
cases, 45 cases periodic after the first syzygy, and 18 additive-growth
cases. The computed module isomorphisms certify infinite marked recurrence
in all degrees. Thus a second reverse bridge is not the missing mechanism in
the rank-one architecture `a^2=b*c1`; the next presentation must change the
forward factorization rank or the ambient syzygy mechanism.

## Durable claims

- `proved/agent`: for `k=F_p`, `K=F_p(t)`, `F(T)=T^p`, and the fixed
  Xi--Zhang algebra `A_F`, the modules `E_q=N_{t^q}` indexed by positive
  integers `q` not divisible by `p` form an infinite orthogonal exceptional
  family in `D_sg(A_F)`. Thus this one local singularity category has basic
  presilting objects with arbitrarily many indecomposable summands. See
  [`2026-09-01-200530`](notes/2026-09-01-200530-infinite-orthogonal-exceptional-family.md).
- `verified-computationally`: the two explicit radical-five Xi-funnel algebras
  in
  [`xi-funnel-near-miss`](../../results/syzygy-dynamics-counterexamples/xi-funnel-near-miss.md)
  have marked profiles `1,1,1,1,4` over `Q` and `1,1,1,1,2` over `GF(2)`
  through degree four.  Neither is a counterexample.
- `verified-computationally`: in those same algebras the marked minimal
  `Omega^4` generators are recorded exactly by the verifier; over `GF(2)`
  they are `(a,0,0,0)` and `(0,c*a,0,0)` in the degree-three cover.
- `verified-computationally`: the
  [`bridge-correction strata`](../../results/syzygy-dynamics-counterexamples/bridge-correction-strata.md)
  contain no marked-zero handoff in the stated 32- and 28-case finite scopes.
- `verified-computationally`: the complete
  [`two-column matrix stratum`](../../results/syzygy-dynamics-counterexamples/two-column-matrix-strata.md)
  has 161 finite-dimensional presentations among 256 cases; exactly three
  have a marked zero through degree eight, and each has marked profile
  `1,1,1,0,1,1,1,0,1`.
- `proved/agent`: for the Xi critical quotient `N=B/x0B` over `Q`, every
  loop at the `N` vertex of `End_B(X direct-sum N)` has a strict square-zero
  representative. Hence a loop there forces nonzero marked self-Ext in every
  positive degree.
- `proved/agent`: every self-extension `0 -> U -> V -> U -> 0` carries the
  canonical nonzero square-zero endomorphism `V -> U -> V`. Retaining its
  loop class forces all-degree propagation. If `U,V` are indecomposable and
  nonisomorphic, adding `U` as an away companion moves that map into the
  square of the radical.
- `verified-computationally`: the stated cyclic and two-generator target
  modules in the
  [`Xi endomorphism strata`](../../results/syzygy-dynamics-counterexamples/xi-endomorphism-strata.md)
  produce only the marked profiles `1,1,2,4,8,16` and
  `1,1,2,2,2,2` among looped targets through degree five.
- `verified-computationally`: the complete coherent
  [`two-reverse-bridge transport stratum`](../../results/syzygy-dynamics-counterexamples/two-bridge-transport-stratum.md)
  over `GF(3)` contains 234 finite-dimensional full-width algebras. Exactly
  171 satisfy `Omega^4(S) isomorphic to S`, 45 satisfy
  `Omega^2(S) isomorphic to Omega(S)`, and 18 satisfy
  `Omega^5(S) isomorphic to Omega^2(S) direct-sum Omega(S)`. These identities
  certify nonzero marked self-Ext in infinitely many degrees in every case.

## Current opportunities

- Match the infinite orthogonal exceptional family from
  [`2026-09-01-200530`](notes/2026-09-01-200530-infinite-orthogonal-exceptional-family.md)
  against exact open conjectures about exceptional or presilting collections
  in non-Gorenstein singularity categories, or against quotient/recollement
  statements that preserve the family. Check hypotheses such as existence of
  a silting object, smoothness, and Gorensteinness before allocation.
- Search current and locally cataloged representation-theory conjectures for
  conclusions sensitive to parameterized syzygies, stabilization kernels,
  orbit categories, singularity categories, or Frobenius degeneration.
- Prefer targets for which Xi--Zhang's existing algebra/module family already
  satisfies most hypotheses, leaving one explicit transport or invariant to
  verify.
- Treat the Extension calculations as a warning against targets requiring a
  permanent ordinary self-Ext handoff: once the direct Xi transfer reaches
  the recorded recurrence mechanisms, release such a target rather than
  resuming the unrestricted bridge search.
- Allocate one exact target only after its internal and current-literature
  status checks pass and the load-bearing Xi mechanism is stated explicitly.
