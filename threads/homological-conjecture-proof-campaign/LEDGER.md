# Thread: homological conjecture proof campaign

Status: dormant (owner status audit 2026-12-30; last work 2026-10-07; unrestricted Extension refuted)
Active mode: none (dormant)
Last updated: 2026-12-13T08:12:38+09:00 by Codex
Claim catalog: none
Campaign record: [CAMPAIGN.md](CAMPAIGN.md)

## Paper attribution — 1 October 2026

Xi–Zhang’s new paper covers the prior strong split-basic Keller target, including split nonbasic algebras. Gao–Liu–Zhang also report the relative tau-tilting criterion and an ambient sufficient condition. The owner’s current Extension allocation is unchanged.

Statement and version comparisons: [keller](../homological-implications/notes/2026-10-01-230025-recent-paper-attributions.md#keller); [selftau](../homological-implications/notes/2026-10-01-230025-recent-paper-attributions.md#selftau). Proofs were not audited in this update.

## Owner direction

On 2026-10-07 the owner separately redirected the exact Extension target
to a refutation over any one field. The current allocation is recorded in
[the Extension campaign contract](../extension-conjecture-proof/CAMPAIGN.md).
The proof-oriented umbrella and the earlier mandates below remain unresolved;
the new counterexample campaign does not count as their completion or resume
other proof targets.

On 2026-09-16 the owner resumed the Extension campaign and requested
integration of Kaufman’s 2026 dissertation first. The full conjecture was
unresolved at that date; the September 5 pause is no longer current.

Prove at least one of the open conjectures already listed in
[`homological-implications/LEDGER.md`](../homological-implications/LEDGER.md)
at the campaign's 2026-08-06 start.  The campaign is intentionally
proof-oriented, not a hunt for counterexamples.  Counterexample-oriented
search must not be used as a route-selection strategy; examples and bounded
searches are permitted only to test a proposed proof mechanism or detect a
false intermediate lemma.

The agent may choose any eligible conjecture and may pivot without further
owner approval when genuinely stuck.  A pivot does not shrink or discharge
the umbrella goal.  Each exact target should normally have its own thread;
this umbrella records the original objective, live target, decisions, pivots,
and overall completion status so they survive handoffs and context changes.

Past `parked` labels on other conjecture threads do not exclude their
conjectures from this independent campaign.

After the Keller subcampaign, the owner continued the campaign on 2026-08-07
with a stricter terminal condition: prove a further eligible conjecture,
with `KSHC_all` excluded from success.  The Keller subcampaign initially
reported the split-basic arbitrary-radical existence comparison, and a later independent audit
correctly withdrew its first claimed strong canonical-map completion.  The
focused repair campaign proposed a two-sided twisting-kernel proof of the
strong split-basic arbitrary-radical theorem, and an independent repair audit
found its Keller/CKWW kernel identification unsupported.  A further stratum
correctly expanded Keller's right-adjoint formula and proposed a bar/twisting
comparison, but a fresh independent audit found that comparison only
objectwise and not dg-natural on arbitrary Yoneda morphisms.  The claimed
strong completion is therefore still withdrawn.  A 2026-09-01 manuscript
mathematical audit then found an earlier obstruction in the existence route: the
anti-multiplicative arrow--ghost transport should land in `C(L_mu^op)`, while
the construction lands in `C(L_mu)` before invoking CKWW's left-module Morita
equivalence.  The theorem was temporarily withdrawn.  The subsequent
opposite-target repair, fresh proof audit, and sink induction establish the
existence form for all split basic algebras with arbitrary radical
multiplication at `proved/agent`. The September 5 dual-cobar candidate and
[independent audit with a finite-stage sign correction](../keller-singular-hochschild-proof/notes/2026-09-05-145927-independent-dual-cobar-audit-and-sign-correction.md)
now establish the strong canonical-map form at that split-basic scope,
also at `proved/agent`. These results do not change the continued umbrella
goal or its exclusion of Keller.
Pivots among the other eligible conjectures remain authorized under the
original rules.

On 2026-08-07 the owner then relaxed the field scope explicitly: the further
conjecture may be proved under a suitable field assumption.  The owner
subsequently flagged that the already-recorded locally finite field
Periodicity theorem is the classical finite-automorphism-group case and does
not engage the intended difficulty.  It remains a correct theorem, but the
campaign does not use it as the new terminal result. At that stage the
resolving field scope was required to include a non-locally-finite field.
For Extension the owner expressly broadened this on 2026-09-05 to any
suitable field assumption, including `F_2`; that later permission governs
the live subcampaign.

## Campaign mandate

- Exact revised umbrella target: establish a complete proof of at least one
  eligible conjecture other than `KSHC_all`, under any suitable field
  assumption.
- September proof allocation: the Extension Conjecture with any suitable field
  assumption, explicitly including finite fields by owner direction on
  2026-09-05, owned by
  [`extension-conjecture-proof`](../extension-conjecture-proof/LEDGER.md).
- Previous Keller work: the strong canonical-map form for split basic
  finite-dimensional algebras with arbitrary radical multiplication is
  proved/agent after the dual-cobar audit and sign correction. The strong
  form also remains proved/agent for split semisimple quotients when the
  radical is square zero, including nonbasic algebras. The nonzero-radical
  split-nonbasic extension and the original nonsplit separable scope remain
  unresolved; see
  [`keller-singular-hochschild-proof`](../keller-singular-hochschild-proof/LEDGER.md).
  `KSHC_all` remains excluded from the continued terminal condition by owner
  direction.
- Resolution standard: an audited proof with all hypotheses, field
  assumptions, module sides, and fixed-versus-universal quantifiers checked.
  The resulting status is `proved/agent` until the owner checks it.
- Noncompletion: a special class of algebras, the automatic locally finite
  field Periodicity argument, finite computation,
  equivalent-strength reformulation, conditional proof, or proof with an
  unresolved compatibility step does not settle the umbrella campaign.  A
  field restriction is allowed by the revised owner direction.
- A refutation found incidentally may be recorded at its actual evidence
  level, but it does not settle this proof campaign; the campaign must pivot
  and continue toward a proof.
- A literature discovery that the target was already proved corrects the map
  and triggers a pivot unless the campaign also supplies the requested proof.
- Pivot rule used during the run: record the precise obstruction and the
  reason the next target has better proof leverage before moving substantial
  work.  The completed route history is preserved in [CAMPAIGN.md](CAMPAIGN.md).
- Return conditions: success, a genuine owner dependency, or clearly
  diminishing expected value after credible proof routes and eligible pivots
  have been pursued.  Difficulty alone is not a return condition.

## Current result

The November 30 [audit](../extension-conjecture-proof/notes/2026-11-30-213851-tang-extension-counterexample-audit.md) rules out a field-wide proof of Extension over any characteristic-zero field. The general conjecture is refuted. The separate [fd-atlas-problem-resolution:86](../fd-atlas-problem-resolution/CLAIMS.md#86-a-loop-at-finite-global-dimension) also rules out the unrestricted assertion over F₂. See the [field scope](../fd-atlas-problem-resolution/notes/2026-12-13-081238-tang-no-loop-audit.md#field-scope-and-further-consequences) for the extension to characteristic-two fields without F₈. The audit gives no qualifying proof for the umbrella. [extension-conjecture-proof:100](../extension-conjecture-proof/CLAIMS.md#100-a-loop-with-last-self-extension-in-degree-eight)

### Earlier proof work

The continued non-Keller umbrella goal is unresolved. The owner explicitly
resumed the Extension Conjecture campaign on 2026-09-05 and subsequently
allowed any suitable field assumption, explicitly including `F_2`.
The target is all finite-dimensional algebras in the chosen field scope.
The [owning ledger](../extension-conjecture-proof/LEDGER.md)
and [claim catalog](../extension-conjecture-proof/CLAIMS.md) hold current
mathematical state; [CAMPAIGN.md](CAMPAIGN.md) preserves route history.

The [September 16 source audit](../extension-conjecture-proof/notes/2026-09-16-171555-kaufman-dissertation-integration.md) admits Kaufman's
two-vertex standardly graded radical-fourth-power-zero theorem and quadratic
Gröbner-basis all-degree theorem as literature special cases (Extension
Claims 92–93), together with the coherence characterization (Claim 94).
A loop ideal can nevertheless fail finite presentation (Claim 95).
The general doubling theorem's trace argument is not certified; these
findings do not complete the campaign.

The preceding checkpoint strengthens Extension Claim 90 by a retraction theorem
for split annihilator complements, including noncommutative ones. Claim 91
forces constant complementary tails in the two-vertex cyclic-bridge case
and proves that case for self-injective algebras over fields algebraic over
finite fields, or for nontrivial local fiber-product complementary corners
over arbitrary fields. See the [checkpoint proof](../extension-conjecture-proof/notes/2026-09-05-131623-split-annihilators-and-constant-corner-tails.md).
The short-bridge action-image `E_L` branch remains open at nonzero socle
overlap, of dimension one or two, beyond the proved criteria.

Extension Claim 90 proves the Extension Conjecture for every admissible
bound-quiver algebra on `x:p->p, a:p->q, b:q->p` with relation
`x^2=ab`, allowing arbitrary additional admissible relations. It uses
the finite prefix and infinite corner tails and needs no faithful
bridge action or condition on second self-Ext. Claim 89 supplies a
broader recurrence criterion for comparable bridges over commutative
Tor-persistent corners, including complete intersections and local
corners of embedding dimension at most three or radical cube zero.
These results are `proved/agent` over every field; see the
[proof](../extension-conjecture-proof/notes/2026-09-05-124247-nonfaithful-cyclic-bridges-and-self-tor.md).
These are subclass results over the indicated fields.

Extension Claim 88 proves infinitely many returns for a univariate
marked corner with dual-number vertex quotient when one nonzero bridge
is cyclic over that corner and faithful for the complementary action.
It handles an arbitrary hypothetical last degree, without a condition
on second self-Ext or cyclicity of the other bridge. The hypotheses
force two vertices. This is `proved/agent` over every field for split
basic algebras; see the
[uniform proof](../extension-conjecture-proof/notes/2026-09-05-121103-faithful-cyclic-bridge-forces-infinite-returns.md).
The entire sharp shortened-bridge family from Claim 86 consequently
satisfies the Extension Conjecture. A concrete nonfaithful cyclic
bridge defeats the proof's projective-or-Tor-detecting dichotomy, while
its marked simple is three-periodic. The general campaign remains open.

Extension Claim 87 extends the third-or-fourth-return argument to
noncyclic bridges. For a univariate marked corner, dual-number vertex
quotient, and one-dimensional second self-Ext, it suffices that both
bridges are killed by `x^(N-2)` and the complementary radical sends them
into their second loop layer. This is `proved/agent` over every field
in the split-basic scope. The remaining univariate terminal-degree-two
case requires a long bridge summand or a radical action violating this
filtration condition. See the
[proof](../extension-conjecture-proof/notes/2026-09-05-113511-short-bridges-with-second-layer-radical-actions.md).

Extension Claim 86 excludes the terminal-degree-two branch for univariate
marked corners with cyclic bridges. With `pAp=k[x]/(x^N)`, dual-number
vertex quotient, cyclic bridges, and one-dimensional second self-Ext,
third or fourth self-Ext must be nonzero. The fourth-degree bound is sharp
for every `N>=4`. Claim 85 supplies the Morita normal form used in the
proof. This finite-return result is `proved/agent`; without Claim 88's
additional faithfulness hypothesis it does not establish infinitely
many returns. See the
[proof and examples](../extension-conjecture-proof/notes/2026-09-05-111506-cyclic-bridges-force-a-fourth-return.md).

Extension Claim 84 constructs an abstract strict dg realization of
the terminal-degree-two pattern with sixth-power-zero loop,
finite-dimensional chain spaces, and degreewise-nilpotent augmentation
ideal (Extension Claim 84). It refutes the auxiliary dg no-loop proposal
based only on these properties. No ordinary finite-dimensional algebra
realizing this quotient is constructed; the actual Morita context is
the remaining distinction. See the
[construction](../extension-conjecture-proof/notes/2026-09-05-103305-sixth-power-strict-dg-realization.md).

The continuation also excludes fourth-power-zero loop representatives
from the hypothetical terminal-degree-two branch. Extension Claim 83
proves the obstruction using incompatible higher-product identities and
an exact symbolic certificate. The remaining realization must have loop
nilpotency index at least five; see the
[proof](../extension-conjecture-proof/notes/2026-09-05-101920-fourth-power-obstruction-to-terminal-degree-two.md).

The continuation also proves a sharp finite-return theorem: at a one-loop
vertex, a representative `x` with `x^3=0` forces a nonzero third or fourth
self-extension. An explicit 12-dimensional algebra realizes the degree-four
endpoint. This is `proved/agent`; see
[Extension Claim 82 and its proof](../extension-conjecture-proof/notes/2026-09-05-095910-cubic-loop-forces-third-or-fourth-self-extension.md).
It excludes cubic-zero representatives from the terminal-degree-two branch,
but does not give infinitely many returns.

The continuation also corrected an unsupported proof ingredient. A
commutative vertex quotient does not make its two loop actions agree on
a derived tensor product. A nine-dimensional counterexample to that
balancing assertion is proved directly and verified by QPA over `Q`,
`GF(2)`, and `GF(5)`. It is not a counterexample to the Extension Conjecture.
See the [correction](../extension-conjecture-proof/notes/2026-09-05-091800-noncentral-derived-loop-actions-and-terminal-parity.md).

The previous unconditional zero-Euler, later-odd-return, and terminal-parity
restrictions are therefore unverified. The derived-quotient and perfect
intersection reductions survive, as do the final-tail machinery and the
interval decomposition. The old four-cell Pagoda normal-form theorem now
carries an explicit additional loop-homotopy hypothesis.

For one bounded interval `[0,M]`, the repaired result is

```text
H(RHom_A(S,S))=k[u]/(u^(M+1)),       M>=2,
H(A /^L AfA)=k<x,eta>/(x^2, eta x-(-1)^(M-1) x eta),
|x|=0,       |eta|=-(M-1).
```

The truncated self-Ext algebra is intrinsically formal in both parities.
The earliest restored branch, `M=2`, has a nonzero sign-twisted kernel of
the forward Morita pairing. Its remaining finite-dimensional realization
problem requires every loop representative to have nilpotency index at
least five. The sixth-power construction proves that abstract strict dg
data alone cannot exclude it. Claim 86 further requires a nonunivariate
marked corner or a noncyclic bridge in every ordinary realization of
this terminal-degree-two pattern.

## Established progress and limits

- Nonfaithful cyclic bridges give infinitely many returns when the
  complementary corner is spanned by its identity and products through
  the marked vertex (Claim 90). Comparable bridges over a Tor-persistent
  commutative corner provide a broader uniform mechanism (Claim 89).
- A faithful cyclic bridge gives an arbitrary-last-degree contradiction
  in the univariate, dual-number-quotient scope, and proves infinitely
  many returns there (Extension Claim 88).
- Square-zero representatives, pure-power relations, special-biserial
  supports, faithful matrix-square packets, and away-supported correction
  towers give positive recurrence theorems in their stated scopes.
- A hypothetical bounded loop still gives nonproper negative quotient
  cohomology and opposite Tor-independent corner tails with exact finite
  prefix data.
- The canonical final-tail comparison survives the relative stable quotient;
  the remaining corner defect must retain its actual syzygy ancestry.
- A concrete periodic example has a return which is a new generator of the
  full Yoneda category. Binary products through available simples do not
  suffice to force recurrence.

These are partial results and obstructions, not a solution of the campaign.
The strong Keller theorem is proved/agent in its separately audited
split-basic scope. Keller remains excluded from the continued umbrella
terminal condition.

## Current opportunity

Extend the uniform tail argument to additional complementary generators
beyond the commutative Tor-persistent and comparable-bridge conditions.
The case with no such generators and the split annihilator-complement
case are closed by Extension Claim 90. In the resumed Koszul branch,
the new literature identifies a more focused finiteness question under
hypothetical eventual self-Ext vanishing; unrestricted loop-ideal finite
presentation is false.
Other open directions are the sign-twisted finite-dimensional
Morita-context realization problem and the simultaneous multi-interval
lifting obstruction. The abstract degreewise-nilpotent dg no-loop route
is refuted by Extension Claim 84.
Use the current owning ledger before importing any claim from historical
campaign prose, especially an Euler or parity assertion.
