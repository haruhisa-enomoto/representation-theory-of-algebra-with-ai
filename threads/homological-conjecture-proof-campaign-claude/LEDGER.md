# Thread: homological conjecture proof campaign (claude, parallel)

Status: dormant (owner status audit 2026-12-30; legacy results updated 2026-12-31)
Active mode: none (dormant)
Last updated: 2026-12-31T20:01:29+09:00 by Codex
Claim catalog: none
Campaign record: [CAMPAIGN.md](CAMPAIGN.md)

## Paper attribution — 1 October 2026

Xi–Zhang’s new paper covers the strong split-basic Keller target and the split-nonbasic case. This attribution does not resolve or redirect the currently allocated Extension campaign.

Statement and version comparisons: [keller](../homological-implications/notes/2026-10-01-230025-recent-paper-attributions.md#keller). Proofs were not audited in this update.

## Owner direction

On 2026-08-07 the owner approved a proof campaign parallel to
[`homological-conjecture-proof-campaign`](../homological-conjecture-proof-campaign/LEDGER.md),
run by claude in an explicit independent thread.  The goal is achieved when
this campaign finds a complete proof of a conjecture recorded in
[`homological-implications/LEDGER.md`](../homological-implications/LEDGER.md)
that is currently open.  The campaign is proof-oriented: counterexample
search is not a route-selection strategy; examples and bounded computations
serve only to test proposed proof mechanisms or detect false intermediate
lemmas.  A refutation found incidentally is recorded at its evidence level
but does not complete the campaign.

Past `parked` labels on other conjecture threads do not exclude their
conjectures from this campaign.

## Independence rules

- Do not take the codex campaign's then-live target (`tauHC_all`) or work its
  adjacent tau-Hochschild/tau-Han circle, and do not rely on its unsettled
  intermediate lemmas.
- Never edit `threads/homological-conjecture-proof-campaign/` or its target
  threads' canonical state.
- Avoid targets owned by other active dedicated threads (notably GSC, owned
  by `gorenstein-symmetry-proof`).
- The extension conjecture `EC` overlapped the codex campaign's
  simple-resolution lemma pool and stayed on the fallback list until
  2026-09-02, when the owner allocated `EC_all` to this campaign as the
  live target (round 49).  Codex's EC thread is read but never edited.

The separate codex proof campaign is now paused by the owner on Extension
(2026-09-05); `tauHC_all` above records the original exclusion, not its
current target. See its [ledger](../homological-conjecture-proof-campaign/LEDGER.md).

## Campaign mandate

- Umbrella target: a complete proof, at full recorded scope, of at least one
  currently-open conjecture node of the implication census.
- Resolution standard: an audited proof with hypotheses, field assumptions,
  module sides, and fixed-versus-universal quantifiers checked; status
  `proved/agent` until the owner checks it.
- Noncompletion: narrower theorems, finite computations,
  equivalent-strength reformulations, conditional proofs, and refutations
  are progress only.
- Pivot rule: record the precise obstruction and the reason the next target
  has better proof leverage before moving substantial work.
- Return conditions: success, a genuine owner dependency, or clearly
  diminishing expected value after credible routes and eligible pivots.
  Difficulty alone is not a return condition.

## Current result

The Ω-finite assertion for arbitrary Artin algebras fails by [fd-atlas-problem-resolution:86](../fd-atlas-problem-resolution/CLAIMS.md#86-a-loop-at-finite-global-dimension). The simple has finite projective dimension, so only finitely many syzygies are nonzero. Its endomorphism field F₈ over F₂ puts it outside the [elementary scope of the September reduction](notes/2026-09-02-132741-omega-finite-reduction-and-the-cap-gap.md). That case remains open.

The unrestricted target is refuted by [extension-conjecture-proof:100](../extension-conjecture-proof/CLAIMS.md#100-a-loop-with-last-self-extension-in-degree-eight). The marked syzygies have bounded dimensions and infinitely many indecomposable summand types. Thus this characteristic-zero witness also leaves the elementary Ω-finite case open. See the [syzygy proof](../extension-conjecture-mechanism/notes/2026-11-30-215653-projective-dimension-and-the-auslander-reiten-conditions.md#why-passing-to-syzygies-cannot-produce-an-arc-witness-here).

**December restricted proofs.** [The approximation theorem](notes/2026-12-31-200129-approximation-and-a-finite-projective-dimension-test-for-extension.md) proves Extension for one-dimensional simples over every corner of an algebra of global dimension at most two, including torsionless-finite algebras. It also suffices for the torsionless total left perpendicular to admit right approximations of torsionless modules. The auxiliary simple has the same self-Ext dimensions and would have finite projective dimension. [Finite diagrams](notes/2026-12-31-200129-the-finite-syzygy-diagram-descends-to-finite-fields.md) reduce the whole elementary Ω-finite problem to finite fields, preserving all projective multiplicities at once. Both proofs are proved/agent, with no independent audit or owner check. The reduction alone does not settle the remaining case. No computation or campaign restart was involved.

### September proof record

```text
umbrella goal: prove one currently-open census conjecture
    |
    `-- no qualifying proof yet
          live target (owner-allocated 2026-09-02): EC_all — every simple
                        S with Ext^1(S,S) != 0 has Ext^i(S,S) != 0 for
                        infinitely many i (census claim 36)
          working core: EC at loop vertex v  <=>  k not perfect over
                        the derived quotient B = Λ/^L ΛfΛ (round 41,
                        comparison lemma proved); equivalently (REG-real)
          new stratum (round 49): power-relation criterion — a loop
                        whose nilpotency power is a minimal relation has
                        Ext^i(S,S) != 0 for all i and a non-nilpotent class
          working conjecture (EC-strong): a simple with a loop always has
                        a non-nilpotent self-extension class
          Tor-test (round 50): EC fails at v iff some syzygy of S is
                        induced from a Tor-orthogonal corner module
                        X in T_Γ(eAf); if all such X have finite pd
                        (gldim Γ finite, Γ uniserial with eAf non-free,
                        eAf with a simple summand, ...) EC holds at v
          hard core: corners fAf with >= 2 generators and a Tor-blind
                        bridge eAf (Klein-four-type corners); explicit
                        16- and 19-dimensional examples H1, H2 (round 51)
          ladder (round 51): an exact sequence 0 -> K -> Ω^{p+q}S -> Ω^pS -> 0
                        with K in ^⊥S makes the marked Ext pattern
                        q-periodic from degree p; H1 (p=0,q=4) and H2
                        (p=1,q=2) are decided this way
          exact form: EC fails at v iff L ⊗^L_A S is perfect over the
                        local quotient L = A/AfA (Tor_1^A(L,S) = 0 always);
                        concretely iff the minimal free L-complex
                        Q = L ⊗_A P_•(S) (ranks b_i) is finite (round 52)
          marked cycle (round 53): a marked vertex of the syzygy graph
                        (S in its top) on an oriented cycle forces
                        Ext^{p+mq}(S,S) != 0; decides the growth frontier
                        H3 (six indecomposable syzygy summands, ΩS on a
                        2-cycle), which no earlier criterion reaches
          mechanism catalogue: power relation, Tor-test, bounded corner
                        Tor, ladder, marked cycle — covers every algebra
                        examined so far (402 finite algebras + witnesses)
          current target (owner, 2026-09-02 13:00): the Ω-finite theorem
                        — EC for simples whose syzygies involve finitely
                        many indecomposables — by proof only, no further
                        computational strata
          Ω-finite state (through round 56): reduced to "a marked vertex of the
                        finite syzygy graph is reachable from a cycle";
                        loop-power and bridge-cycle criteria recorded;
                        the general direct-summand splitting step remains open
          parked: GBC_all (= TFAR_all) — all routes converge on the
                  symmetric-TC2 / YamDom walls; owner directed pivot
```

## Campaign history

Target selection (2026-08-07): the open census nodes were ranked by graph
position.  Sinks implied by the classical conjectures are the logically
weakest, hence the most plausible proof targets.  Among them `GPC` and
`IGWTC` contain `TC2_all` on the self-injective/Iwanaga--Gorenstein stratum,
and `SτC` was closed by the codex campaign at an FDC/Strong-Nakayama
boundary.  `GBC` is trivially true on self-injective algebras, sits strictly
below both `NC` and `TC1`
([`homological-implications:12`](../homological-implications/CLAIMS.md)),
and is untouched by any other thread.

The original target `GBC_all`: for every finite-dimensional algebra `A`, if the
regular `A`-bimodule is Gorenstein-projective then `A` is self-injective.
Fixed-algebra equivalences from the source (Cruz--Marczinzik,
arXiv:2508.18398v1; TFAR from arXiv:2404.02274v1):

```text
GBC(A) <=> (NC(A) or TC1(A)) <=> TFAR(A),
```

where `TFAR(A)` says an algebra with `n`-torsion-free Auslander--Reiten
sequences for every `n>=1` is self-injective.  Known: `FDC(A) => GBC(A)`;
verified classes: Iwanaga--Gorenstein, left weakly Gorenstein, finite
finitistic dimension, and gendo-symmetric iff NC there.

Round 1 (2026-08-07,
[grounding note](notes/2026-08-07-210918-gbc-grounding-and-torsionless-reduction.md)):
the GBC hypothesis is exactly `(H1)+(H2)`, and `GBC(A)` is equivalent to
the Core statement that `(H1)+(H2)` force the injective cogenerator `D(A)`
to be torsionless (an injective submodule of a projective splits off).
Under `(H2)` the canonical bimodule `V = Hom_A(D(A),A)` acquires an
infinite projective coresolution via the inverse Nakayama functor, so
under `(H1)+(H2)` it is infinity-torsion-free with `A-dd_A V = infinity`.
Open first lemma: `V ∈ ⊥A`.  Routes: V-pairing, Mueller-tower descent,
and TFAR/AR-theoretic.

Round 2 (2026-08-07,
[frontier note](notes/2026-08-07-211421-frontier-and-trace-ideal-reformulation.md)):
frontier confirmed — the sources give no partial results beyond the four
known classes, and pose the open `2m`-bound Question.  Core restated: for
the two-sided ideal `U = tr_{D(A)}(A)` of elements whose multiplication
factors through an injective, `t(D(A)) ≅ D(A/U)` and the target is
`U = A`.  Under `(H1)` all torsion modules have grade `>= domdim`, so
`Ext_A^i(D(A/U), A) = 0` for all `i`.  `U ⊇ AeA` (QF-3 idempotent), with
equality on the gendo-symmetric stratum, where `U = A` is exactly
generator-TC2 over symmetric algebras.  Since no non-self-injective
algebra of infinite dominant dimension is known, the proof target is
quantitative: a computable bound on `domdim` plus bounded Ext-vanishing
forcing self-injectivity.

Round 3 (2026-08-07,
[L1 note](notes/2026-08-07-212705-L1-trace-ideal-theorem-and-calibration.md)):
proved (L1): for `domdim A >= 1` the trace of injectives equals `AeA`
(the projective cover of `D(A)` is projective-injective and covers are
surjective).  Core is now `(Core'')`: the hypotheses must force `AeA = A`.
Calibration (QPA, GF(2)): `U = AeA` on the Auslander algebras of
`k[x]/x^2` and `kA_2`, the SGC extension `K^{[1]}` of Kronecker, and all
445 Nakayama constructor runs (`n <= 4`, `height <= 6`); for `K^{[1]}`,
`grade t(D(A)) = 3 > domdim = 2`.

Round 4 (2026-08-07,
[floor note](notes/2026-08-07-213140-symmetric-tc2-floor-and-translation.md)):
proved that `GBC_all` implies full TC2 for symmetric algebras — the
gendo-symmetric stratum of GBC is exactly symmetric `TC2_all`, since the
generator condition is free over a self-injective base.  The campaign's
difficulty floor is therefore a 50-year-old named problem.  Active route:
prove `(H1)+(H2)` force the QF-3 corner `eAe` to be self-injective, which
would reduce `GBC_all` exactly to TC2-for-generator-cogenerators over
self-injective algebras.  Translation progress: `D(A) ≅ M ⊗_B D(M)`,
under `(H1)` the tensor is Tor-underived, and
`Ext_A^i(D(A), A) ≅ H^i RHom_B(M, RHom_A(D(Af), A))`; the naive
`Ext_B^i(νM, M)` formula is refuted by the `kA_2` calibration data.

Round 5 (2026-08-07,
[anatomy note](notes/2026-08-07-213849-gbc-anatomy-and-obstruction-map.md)):
definitive obstruction map.  `(H1)` descends the TC1 hypothesis to the
corner `B = eAe` (both `B` and `D(B)` are summands of the Mueller
generator-cogenerator), and GBC is exactly TC1 relativized to
`domdim = infinity`.  Two complementary walls: (1) gendo-symmetric
stratum = symmetric `TC2_all` (Tate-degree `{-1,0}` wall); (2)
non-self-injective-corner stratum = a relativized form of Yamagata's
`YamDom` (census claim 65).  Both are named open problems; `(H2)` is
extra information only on wall 2.  The bimodule complete-resolution
shortcut was audited and is circular exactly at
`Tor_1(Omega^{-1}_{A^e}(A), -)`.

Round 6 (2026-08-07,
[evaluation-sequence note](notes/2026-08-07-214138-four-term-evaluation-sequence.md)):
the stratum-1 lever closes without a breakthrough.  On the
gendo-symmetric stratum `Ae ⊗_B eA ≅ D(A)` as bimodules, giving the
canonical four-term sequence `0 → D(Λ) → D(A) → A → Λ → 0` with
`t(D(A)) = ker(ev)`; the GBC obstruction is exactly the known open
exactness of the Fang--Koenig counit, and the `(H1)`-invisibility of
`D(Λ)` is its Reiten shadow, not independent leverage.  Byproduct: at
the wall `AeA` is never a stratifying ideal.  Current assessment: both
walls stand; remaining in-scope directions are the quantitative
`2m`-type bound on restricted classes and wall 2 with `(H2)` input.

Round 7 (2026-08-07,
[trichotomy note](notes/2026-08-07-214305-corner-trichotomy-and-new-stratum.md)):
new verified stratum — `GBC(A)` holds (vacuously) whenever the corner
satisfies `0 < pd_{eAe} D(eAe) < infinity`, since corner descent plus
ARS VI.5.5 make `(H1)` impossible there.  The corner invariant
`pd_B D(B)` therefore splits the conjecture into exactly: (1) Morita
algebras (`B` self-injective) — symmetric sub-case is full TC2; the
ν-twisted non-symmetric sub-case is unexplored and is where `(H2)` has
never been used; (2) settled; (3) `pd_B D(B) = infinity` — the
Yamagata-relative wall.

Round 8 (2026-08-07,
[Tate-window note](notes/2026-08-07-214518-unified-tate-window-wall.md)):
on the Morita stratum `(H2)` collapses to
`Ext_B^{>=1}(M', (M')^σ) = 0` (inner RHom degenerates because `D(Ae)` is
projective-injective there), and twisted Serre duality identifies the
two hypotheses as the two halves of a duality pair.  Wall 1 unified: GBC
on all self-injective corners is exactly statement `(W)` — no
self-injective algebra has a nonprojective module with stable self-Ext
concentrated in Tate degrees `{-1,0}`.  Round 9 (2026-08-07,
[G2 note](notes/2026-08-07-214930-g2-closed-morita-reduction-complete.md)):
G2 proved — `D(Ae)` is the ν-twisted `eA` on the Morita stratum (the
pairing map is injective by faithfulness and bijective by the
self-injective dimension count `dim Hom_B(M,B) = dim M`).  The reduction
`GBC(Morita stratum) <=> (W)` is now proved/agent end to end, so
`GBC_all = (W) + wall 2` exactly.  The surviving Tate degrees are the
stable identity and the AR-class, so `(W)` is irreducible to
AR-formalities.  The Keller pivot option is closed: codex is actively
working that thread concurrently.  Next: attack `(W)` via the graded
trivial-extension Tate algebra `Λ ⋉ D(Λ)[1]` with `Λ` local, and wall 2
with `(H2)` input.

Round 10 (2026-08-07,
[frontier note](notes/2026-08-07-215157-w-frontier-and-rigid-counting.md)):
`(W)` frontier certified against Marczinzik arXiv:1609.00588 — the
`o_k` rigid-summand counting bound is the strongest quantitative tool;
the open kernel is symmetric algebras with all `o_k` infinite (wild,
non-Fg).  Exclusions assembled: a counterexample module must be
aperiodic with unbounded syzygies.  Enumerated next strata: verify tame-symmetric `o_k`
finiteness; probe aperiodic window-rigidity over wild local
self-injective algebras.  Addendum
([Schulz-sharpness note](notes/2026-08-07-215342-schulz-window-sharpness.md)):
census claim 17's Schulz algebra shows the eventual-window weakening of
`(W)` is false — aperiodic eventually-rigid modules exist over
self-injective algebras — so `(W)` proofs must force low-degree
nonvanishing; the Diveris--Purin mechanism on quantum exterior algebras
is the template to study first next session.

Round 11 (2026-08-07,
[razor note](notes/2026-08-07-215848-diveris-purin-razor.md)):
Diveris--Purin arXiv:1309.1088 (now in the local catalog, with
arXiv:1407.1062) reduces wall 1 to its final razor form `(W')`: over a
symmetric algebra, no quasi-simple boundary module of a stable-`ℤA∞` AR
component has extension degree 0.  Eventually-rigid modules exist even
over symmetric algebras (Liu--Schulz, `ed = 1`), so exactly one
Ext-degree separates the known constructions from a
Nakayama-counterexample.  Next session: the Liu--Schulz probe — what
forces `Ext^1 != 0` at the boundary, and does the mechanism generalize.

Round 12 (2026-08-07,
[formal-consistency note](notes/2026-08-07-220123-formal-consistency-of-the-razor.md)):
durable obstruction — the `(W')`-counterexample profile is fully
consistent with the stable triangulated formalism (AR sequences, Serre
duality, all long exact sequences); the two surviving Tate degrees are
exactly the stable identity and the AR class, and quasilength-`l`
modules acquire the `2l`-shifted windows of the Diveris--Purin formula
with no contradiction.  Purely formal routes to `(W')` are therefore
closed; the proof must use ring-level structure.  This is the campaign's
parked-live frontier.  Session-start pointer:
[Liu--Schulz probe setup](notes/2026-08-07-220242-liu-schulz-probe-setup.md)
(exact reference, the reusable `ringel-zhang-computation` QPA template,
and the ordered next-session queue).

Round 14 (2026-08-07,
[boundary-computed note](notes/2026-08-07-220846-liu-schulz-boundary-computed.md)):
queue item 1 executed — the Liu--Schulz algebra built in QPA over `Q`
(`q = 2`), certified symmetric; the family `M_λ = R/(x+λy)R` verified as
the `ed = 1` boundary: constant 4-dimensional syzygies through `Ω^6`,
`Ext^1 = k`, `Ext^{2..6} = 0`, one stable map.  Mechanism: `Ω`-twist
`ΩM_λ ≅ M_{qλ}` and the candidate stable generator `1̄ ↦ ȳ` forced by the
quantum-exterior subalgebra — ring-level, invisible to the stable
category.  New attack shape for `(W')`: classify two-generator
degeneration pairs forcing the degree-1 class and try to exclude
`ed = 0`.  Round-14 flag closed (2026-08-07T22:10:55+09:00,
`experiments/.../liu-schulz-stable-generator-check-python-qpa.py`):
the projective-factoring line of `Hom(ΩM, M)` has image dimension 1
while the subalgebra map `1̄ ↦ ȳ` has image dimension 2, so the latter
is the stable `Ext^1` generator — the degree-1 forcing at the boundary
is verified to be the quantum-exterior degeneration map.

Round 16 (2026-08-07,
[transporter note](notes/2026-08-07-221338-transporter-criterion.md)):
proved the transporter criterion — for symmetric local `Λ` and a cyclic
bounded pair `ann_r(u) = u'Λ`, `Ext^1(Λ/uΛ, Λ/uΛ) != 0` iff
`dim(Λu' ∩ uΛ) + dim(ann_l(u') ∩ uΛ) > dim uΛ`; always `u` feeds the
second term and `uΛu'` the first, with the dichotomy `uΛu' = 0 iff
Λu' ⊆ u'Λ`.  Verified by hand on Liu--Schulz (`2 + 3 > 4`), matching
QPA.  The cyclic-bounded case of the razor is now finite linear
algebra; next session: prove the inequality for twist-chains, which
would strictly extend Schulz's periodic exclusion.

Round 17 (2026-08-07,
[excess-intersection note](notes/2026-08-07-221607-excess-intersection-form.md)):
the transporter inequality is an excess-intersection statement for the
four principal ideals `uΛ, Λu, u'Λ, Λu'`: both criterion terms are
two-sided annihilator spaces, generic bounds fall short by exactly
`m = dim uΛ`, and on the model the excess is carried by the second
socle layer (`α = 2, β = 3 > 4 - 1`).  Frontier for next session: show
the chain relations `uu' = 0`, `u'u'' = 0` force the required overlap
in low socle layers over any symmetric local algebra.

Round 18 (2026-08-07,
[f-function note](notes/2026-08-07-221839-f-function-formula.md)):
proved the f-function formula — over self-injective local `Λ` with a
cyclic chain, `dim \widehat{Ext}^i(M,M) = f(i) + f(i-1) - m` where
`f(i) = dim(Λu^{(i)} ∩ uΛ)`, via the QF double-annihilator identity
`ann_l(u^{(i)}) = Λu^{(i-1)}`.  Verified against QPA on Liu--Schulz.
A full-window counterexample is forced into a rigid two-integer
alternating profile `(a, c)`; Schulz's weakly-symmetric modules show
individual degrees can genuinely vanish, so excluding the profile must
use symmetry beyond QF formalism.  The cyclic case of the razor is now:
exclude one two-parameter profile.

Round 19 (2026-08-07,
[linkage note](notes/2026-08-07-222100-profile-linkage-and-strata-strategy.md)):
the symmetric-form orthogonality links all shift-profiles
(`a' = a + d - 2m`, common `c`) and the linked system stays consistent —
φ-duality plus the full f-machinery cannot exclude the profile,
extending the invisibility theorem.  New complete-in-principle program:
profile-exclusion by dimension strata — for each `d` the realizing pairs
`(Λ, u)` form a constructible set whose emptiness is decidable; first
stratum `d <= 8`.  Also proved: `dim Λt = dim tΛ` over any Frobenius
algebra; the f-formula is QF-general.

Round 20 (2026-08-07,
[quantum-plane note](notes/2026-08-07-222333-quantum-plane-window-and-orbit-return.md)):
complete closed-form Tate window of the quantum-plane family
`M_λ = Λ_q/(x-λy)Λ_q` by transporter arithmetic: `ΩM_λ ≅ M_{-qλ}`,
stable maps `M_α -> M_β` exist iff `α = -qβ`, window exactly `{0, 1}`,
`ed = 1`; untwisted Tate degree `-1` vanishes, so one-sided windows
exist over non-symmetric self-injective algebras — the `{-1,0}` window
is symmetry-specific.  Orbit-return principle: window degrees are
parameter-orbit returns; in rank-one models symmetry forces `q = 1`,
hence periodicity, hence no full window.  New normality lemma
(QF-general): `Λu = uΛ` forces `Ext^1(Λ/uΛ, Λ/uΛ) ≠ 0`, so
counterexample chains are non-normal at every step.  The `d <= 8`
stratum should be parametrized by orbit geometry, not raw structure
constants.

Round 21 (2026-08-07,
[stratum note](notes/2026-08-07-222709-loewy-three-stratum-closed.md)):
first infinite-family stratum closed unconditionally.  Lemma A: every
symmetric local algebra with `rad³ = 0` is commutative (socle
one-dimensional + symmetry of the form).  Lemma B: over any commutative
local artinian ring, `Ext^1(Λ/(u), Λ/(u)) ≠ 0` for every
`0 ≠ u ∈ rad` (the restriction map in the Ext sequence vanishes by
commutativity; a top-to-socle map survives).  Hence no cyclic
full-window or `ed = 0` module exists over symmetric local algebras of
Loewy length `<= 3` or over commutative Frobenius local algebras, in
any dimension.  The `d <= 8` program reduces to noncommutative
symmetric local algebras of Loewy length `>= 4`; the finite profile
list is recorded in the note (`d = 6`: `(1,2,2,1)`; `d = 7`: two
profiles; `d = 8`: including quaternion and Liu--Schulz, both with
returns).

Round 22 (2026-08-07,
[Loewy-4 note](notes/2026-08-07-223318-loewy-four-commutativity-criterion.md)):
Loewy-length-4 commutativity criterion: a symmetric local algebra with
`rad⁴ = 0` is commutative iff its cyclic triple form `T(v,w,z) = φ(vwz)`
is symmetric; automatic when `dim rad/rad² = 2` (word-orbit argument,
char-free) or when `dim rad²/rad³ = 1` (rank-one factorization).  This
closes profile `(1,2,2,1)` (`d = 6`) and all `(1,n,1,1)`.  Moduli: for
`dim V = 3` the noncommutativity is exactly one alternating 3-form
`ω ∈ Λ³V*` — the `(1,3,3,1)`, `d = 8` quantum family containing
Liu--Schulz, explaining why `d = 8` is the first boundary dimension.
Remaining `d <= 8`: `(1,2,1,1,1)` realizability, `(1,3,2,1)`,
`(1,2,2,1,1)` (quartic `xxyy - xyxy` parameter), `(1,4,2,1)`,
`(1,3,3,1)` classification, thin `L >= 5` profiles.

Round 23 (2026-08-07,
[Theorem E note](notes/2026-08-07-223731-loewy-four-middle-two-theorem.md)):
kernel descent finishes Loewy length 4: if `dim rad²/rad³ <= 2` the
cyclic triple form descends to a `<= 2`-dimensional space, hence is
symmetric, hence `Λ` is commutative (any characteristic; subsumes
rounds C/D; closes `(1,3,2,1)` and `(1,4,2,1)`).  At `d <= 8` the only
possible noncommutative symmetric local algebras are the `(1,3,3,1)`
`(S,ω)`-family at `d = 8` and a short list of Loewy `>= 5` profiles
(`(1,2,1,1,1)`, `(1,2,2,1,1)`, `(1,2,1,1,1,1)`, `(1,3,1,1,1)`, and
`d = 8` analogues).  All other strata carry no rigid cyclic module.

Round 24 (2026-08-07,
[Theorem F note](notes/2026-08-07-224108-theorem-F-1nn1-chains-nonrigid.md)):
the last Loewy-4 wall falls.  Theorem F: over any symmetric local
algebra with layers `(1,n,n,1)` — the family containing Liu--Schulz
and quaternion — every cyclic chain module has `Ext¹ ≠ 0`.  Proof by
leading-degree counting in the transporter criterion: chain elements
have nonzero degree-1 part, `m = 2 + rank μ(v,−)`, the socle lies in
all four ideals so common degree-2 classes lift into the
intersections, giving `f(0) >= 2 + (2r−n)⁺`, `f(1) >= n − 1`, and
`f(1) + f(0) > m` in every case.  Sharp on Liu--Schulz (`ed = 1` is
optimal: no cyclic-chain `ed = 0` in the class where Diveris--Purin
found `ed = 1`).  Corollary: Loewy length `<= 4` is COMPLETELY closed
at `d <= 8`; only thin Loewy `>= 5` profiles remain.

Round 25 (2026-08-07,
[Theorem G note](notes/2026-08-07-224704-theorem-G-dim-six-commutative.md)):
profile `(1,2,1,1,1)` forces commutativity: the mixed-square branch
collapses the radical filtration; the Loewy-5 quartic form
`Q = φ(v₁v₂v₃v₄)` is well defined, factors as `κ·β⊗β`, and cyclicity
with `κ ≠ 0` kills the mixed coefficients; `κ = 0` is unrealizable;
associativity plus `φ`-symmetry force `xy = yx`.  Corollary: EVERY
symmetric local algebra of dimension `<= 6` is commutative, hence (by
round-21 Lemma B) the `d <= 6` stratum of the razor is completely
closed — no Ext¹-rigid cyclic module exists there.  Near-miss
recorded: without associativity the f-machinery admits a rigid
configuration (`ξ₁ ≠ ξ₂`); the multiplication table excludes it —
confirming where exclusion power genuinely lives.  Next: `d = 7`
profiles `(1,2,2,1,1)`, `(1,2,1,1,1,1)`, `(1,3,1,1,1)`.

Round 26 (2026-08-07,
[H/I note](notes/2026-08-07-225107-theorems-H-I-d7-reduction.md)):
Theorems H and I: profiles `(1,2,1,1,1,1)` and `(1,3,1,1,1)` force
commutativity by the round-25 skeleton (tower normalization; the
top-degree quintic/quartic factors through `β`; a dead tower kills the
socle, so `κ ≠ 0`; cyclicity, associativity, and `φ`-symmetry
eliminate every noncommutative parameter).  `d = 7` is now one profile
from closure: `(1,2,2,1,1)`, whose modulus is the symmetric form
`B(m,m') = φ(mm')` on the 2-dimensional middle via
`δ = B(μ(x,x),μ(y,y)) − B(μ(x,y),μ(x,y))`.  Ansatz evidence (truncated
quantum plane) says its symmetric members are commutative.  Working
conjecture: minimal noncommutative symmetric local dimension is 8,
attained exactly by `(1,3,3,1)` — where Theorem F closes all chains.

Round 27 (2026-08-07,
[Theorem J note](notes/2026-08-07-225515-theorem-J-12211-char-not-2.md)):
profile `(1,2,2,1,1)` forces commutativity in characteristic `≠ 2`.
The structural collapse (any char): `B(m,m') = φ(mm')` has radical
`km₀`, `ℓ∘μ = c·P₁⊗P₁`, the `x`-tower revives with `κ = φ(x⁴) ≠ 0`,
and the quartic modulus `δ` vanishes identically.  In char `≠ 2` the
two associativity routes to `x²y/yx²` clash, forcing `α(a−b) = 0`,
and Frobenius nondegeneracy kills `a ≠ b` (the `m̃₀`-Gram-row becomes
proportional to the socle row).  Corollary: over char `≠ 2`, every
symmetric local algebra of dimension `<= 7` is commutative — minimal
noncommutative dimension is exactly 8 — and the razor's `d <= 7`
stratum is completely closed.  A char-2 exception candidate (explicit
7-dim table) is flagged for QPA verification next session.

Round 28 (2026-08-07,
[J′ note](notes/2026-08-07-225807-theorem-J-prime-char-free.md)):
the char-2 exception closes — Theorem J is characteristic-free.
Lemma O (orthogonality bound): `φ(W·U) = 0` forces
`dim W <= d − dim U`.  For `(1,2,2,1,1)` with `a ≠ b`, the three
directions `m̃₀, x³, s` pair against only `{1, x}`, violating the
bound `3 <= 2`.  Theorem K: over any field, every symmetric local
algebra of dimension `<= 7` is commutative — sharp at `d = 8`
(`(1,3,3,1)`).  The razor's cyclic stratum is closed unconditionally
for `d <= 7`, and Theorem F covers `(1,3,3,1)` chains at `d = 8`.
Remaining `d = 8`: Loewy `>= 5` profiles (Lemma O is the weapon) and
full-window exclusion beyond Ext¹ on `(1,3,3,1)`.

Round 29 (2026-08-07,
[pivot note](notes/2026-08-07-230625-pivot-to-EC.md)): PIVOT.  GBC_all
parked (obstruction recorded: every route converges on the
symmetric-TC2 / YamDom walls; owner directed away from stratum
iteration).  PerC skipped (codex reactivated its dedicated thread at
23:05:39 — collision).  New live target: `EC_all` (claim 36, Extension
/ Very Strong No Loop conjecture).  Grounding lemma: minimality gives
`Ext^i(S,S) ≅ Hom(P_i, S)`, so EC is exactly syzygy-top recurrence:
`S ∈ top ΩS` must imply `S ∈ top Ω^iS` infinitely often.  Local case =
claim 37's automatic instance.  Attack map: (1) self-injective stratum
via Diveris--Purin eventual rigidity + idempotent-refined
transporters; (2) the new intermediate conjecture "eventual avoidance
⟹ finite projective dimension" (with SNL, implies EC); (3) calibrate
on radical-square-zero, where recurrence is a nonnegative-matrix
spectral question.

Round 30 (2026-08-07,
[EC strata note](notes/2026-08-07-231101-EC-first-strata-and-window-form.md)):
EC holds on radical-square-zero algebras (loop paths of every length)
and on ALL monomial algebras (the pure overlap tower of the minimal
loop power `x^t` in Bardzell's resolution hits `Ext^i(S_v,S_v)` for
every `i`) — both with the strong no-gap conclusion.  Symmetric case
reformulated: EC ⟺ no simple has a finite Tate window containing
degree 1; a counterexample window contains `{-2,-1,0,1}` (double the
TC2-wall mass), and Fg excludes it (support-variety argument).  New
intermediate statement `AvC` (eventual avoidance ⟹ finite pd), which
with the SNL theorem implies EC over algebraically closed fields.
Next: special biserial stratum; idempotent-refined transporters;
fetch Bardzell + ILP sources.

Round 31 (2026-08-07,
[anatomy note](notes/2026-08-07-231715-EC-frontier-correction-and-anatomy.md)):
frontier corrected from the primary source (ILP arXiv:1103.5361v1,
fetched and filed): EC is known for monomial algebras
(Green--Solberg--Zacharia 2001) and special biserial algebras
(Liu--Morin 2004) — round 30's monomial theorem downgraded to
rederivation; SB removed from the queue.  Periodicity lemma: periodic
simples satisfy EC along an arithmetic progression, so EC holds for
all periodic algebras.  Anatomy theorem: a symmetric-algebra
EC-counterexample simple is nonprojective, non-periodic, eventually
rigid with finite window ⊇ `{-2,-1,0,1}`, lies in a `ℤA∞` stable
component at finite extension degree, and the algebra fails Fg and is
neither monomial nor SB.  New working core: can a SIMPLE lie on a
`ℤA∞`-boundary-coray with finite window?  (Known boundary witnesses
are non-simple.)  This is a different wall from symmetric-TC2: the
module is prescribed, not quantified.

Round 32 (2026-08-07,
[CY note](notes/2026-08-07-232049-EC-CY-frobenius-structure.md)):
`stmod` of a symmetric algebra is `(-1)`-Calabi--Yau, so the complete
Ext-algebra `E(S)` of a simple is graded-local graded-Frobenius with
one-dimensional socle in degree `-1`; the AR formula is the CY-form in
degrees `(1, -2)`; every loop class composes nontrivially with a
stable map `S → τS` (loop-completion).  Invisibility recorded: the
formal constraints are satisfiable by an abstract model, so exclusion
needs the quiver loop as a ring element.  Active route: a Tate--
Hattori--Stallings trace for loop multiplication on complete
resolutions of eventually-rigid simples, the stable analogue of ILP's
SNL trace argument — if it exists with the two expected properties,
EC holds for all symmetric algebras.

Round 33 (2026-08-07,
[trace note](notes/2026-08-07-232522-tate-e-trace-and-the-ILP-gap.md)):
ILP's machine fully digested from the filed source.  Their `e`-trace
is ALREADY defined on `End(S)` for eventually-rigid simples (the
`e`-boundedness hypothesis IS eventual rigidity).  Proved: the Tate
`e`-trace on complete resolutions exists over symmetric algebras
(both tails `e`-bounded via duality; two-sided telescoping), but the
stable Euler anchor vanishes by CY-parity — the stable trace is
obstruction-blind, necessarily.  Exact gap in the ILP method for EC:
their contradiction anchors at the trace of the loop on the REGULAR
module, which stabilization kills; unstably, the filtration modules
`a^iΛ` need `e`-boundedness, which fails maximally in the chain case
(`ΩM ≅ M`, `top M = S` gives `Ext^j(M,S) ≠ 0` for all `j`).  Two
live sub-routes: (1) relocate the filtration (ann-tower propagation —
the campaign's transporter domain); (2) the half-trace comparison
(`χ_{≥0}(S)·ē` 2-torsion constraint in `HH₀(Λ_e)`).

Round 34 (2026-08-07,
[framework note](notes/2026-08-07-233128-local-quotient-trace-framework.md)):
the local-quotient trace framework.  For an eventually-rigid simple,
`C = P_•(S) ⊗_Λ Λ_e` is a PERFECT complex over the local algebra
`L = Λ_e` with canonical chain endomorphism `φ_x` (left
multiplication by the loop) of Lefschetz trace `χ_{≥0}(S)·x̄`.
By-product: eventual rigidity forces `Tor_i^Λ(S, Λ_e) = 0` for
`i >> 0` — the Tor-persistence criterion is a new computable
sufficient condition for EC.  New lemma: for LOOPS (single cyclic
permutation) ILP's functional `θ` descends to `HH₀(L)`, giving an
explicit trace form with `θ(x̄) = 1`.  EC for cyclically-free loops
over symmetric algebras is reduced to ONE missing evaluation: an
independent proof that the tail traces `θ(Λ_HS(φ_x on C_{Ω^jS}))`
vanish.  Formal principles provably cannot supply it (parity,
nilpotency, additivity all close consistently); candidate sources are
the symmetric half-vs-half duality and an `L`-level filtration — the
campaign's local-algebra machinery operates natively there.

Round 35 (2026-08-07,
[stratified EC note](notes/2026-08-07-233530-stratified-EC-theorem.md)):
NEW THEOREM (stratified EC): over an elementary algebra, a loop
always survives in the local quotient (`eΛfΛe ⊆ eJ²e`, so
`x̄ ∈ rad L \ rad² L`), and if `ΛfΛ` is a stratifying ideal then CPS
derived inflation transports `Ext^i_L(S_L,S_L) ≠ 0` (all `i`, `L`
local `≠ k`) up to `Ext^i_Λ(S,S) ≠ 0` for ALL `i` — EC in no-gap
form, with no symmetry/monomial/SB hypothesis: the first fully new
EC stratum of the campaign.  THE PINCER: stratifying regime ⟹ EC
(Theorem B); Tor-persistent regime ⟹ EC (round 34); a counterexample
vertex needs `ΛfΛ` non-stratifying yet `Tor^Λ_*(S, L)` eventually
zero.  The stratification-failure modules are now the central
objects.  Queue: file the CPS/Koenig--Nagase locator; express
`Tor^Λ_*(S,L)` via failure modules; QPA test on smallest
non-stratifying two-vertex loop algebras.

Round 36 (2026-08-07,
[derived-quotient note](notes/2026-08-07-233835-derived-quotient-reduction.md)):
rigidity propagates: the `S`-filtration of `L` turns eventual
rigidity into `Tor^Λ_{>>0}(L,L) = 0`, so a counterexample vertex has
a BOUNDED-failure surjection `Λ → L`.  Framing: the derived
vertex-quotient `REL = L⊗^L_ΛL` is a connective dg algebra with
bounded homology, `H_0 = L` local (loop in `rad\rad²`), not formal,
and `S` perfect over it (modulo one flagged Verdier-comparison
lemma).  The campaign's new core: does a connective dg algebra with
bounded homology, local artinian `H_0 ≠ k`, and perfect simple exist
at all?  Commutatively this violates Auslander--Buchsbaum--Serre;
the noncommutative case is the Dwyer--Greenlees--Iyengar circle.  If
the regularity statement holds, EC follows at every loop vertex over
elementary algebras — full EC over algebraically closed fields.
Queue: fetch DGI; prove the comparison lemma; QPA pincer test.

Round 37 (2026-08-07,
[REG note](notes/2026-08-07-234156-REG-conjecture-and-commutative-closure.md)):
the reduction target is named (REG): no connective dg algebra with
bounded homology, local artinian `H_0 ≠ k`, and perfect simple.
Commutative case CLOSED by the Avramov--Gulliksen cell-monotonicity
mechanism (adjoined cells in `m²` make `Ext(k,k)` polynomial-larger,
never finite; verified on `Kos(x²; k[x]/x⁴)`); locators queued.  So
the pincer gap is empty for commutative-structured derived
vertex-quotients.  Noncommutative REG is the campaign's named
conjecture: REG + Verdier comparison ⟹ EC at every loop vertex
(elementary) ⟹ EC_all over algebraically closed fields.  QPA pincer
test spec fixed (two-vertex loop algebra over GF(2), window +
stratifying + Tor location, pilot-first).

Round 38 (2026-08-07,
[window-complex note](notes/2026-08-07-234425-window-complex-constraints.md)):
first structural constraints on the window complex `C` over `L`:
minimality at degree 0 forces `im ∂_1 = rad L` (the complex starts
exactly like the minimal resolution of `S_L`), so REG restates as a
finite-replacement impossibility: the infinite minimal `L`-resolution
of the simple cannot be truncated to a finite minimal free complex
with `H_0 = S` and window-bounded homology.  Rank-one case dies
(`H_0 = L ≠ S`).  Attack recorded: the socle-versus-filtration
dimension squeeze (`dim H_e ≥ w_e·dim soc_l L` against the
`S`-filtration cap), Lemma-O-style counting over `L`.

Round 39 (2026-08-07,
[squeeze-void note](notes/2026-08-07-234651-L-level-squeeze-void.md)):
NEGATIVE result closing off the naive attack: the pure-`L`-level
squeeze is void — the model `[L --x--> L]` over `k[x]/x²` realizes a
counterexample-shaped window `(1,1)` with every round-38 constraint
satisfied, and the spectral-sequence bookkeeping absorbs all
Betti-tail growth into an unbounded correction series.  REG is false
for bare perfect `L`-complexes; the entire content sits in the
REL-module/descent data: `C ⊗^L_L REL ≃ S ⊗^L_Λ REL` and its
iterates.  The QPA pincer test is now the critical path: fixed `Λ`
makes both sides finite and the realizability question computable.

Round 40 (2026-08-07,
[pincer-test note](notes/2026-08-07-235444-qpa-pincer-test-executed.md)):
QPA pincer test EXECUTED per the round-37 spec.  Exact scope: 2
algebras over GF(2) (quiver: loop `x` at 1, `a: 1→2`, `b: 2→1`;
relations `x²−ab, xa, bx`, with/without `ba`), Ext-window to i = 12,
full syzygy-isomorphism scan, corner dims machine-verified.  Variant 1
(`ba = 0`): `fΛf = k`, `ΛfΛ` STRATIFYING, `Ω¹S ≅ Ω²S`, all
`Ext^i(S,S) = 1` — stratifying jaw, and the round-35 lower bound is
TIGHT.  Variant 2 (`ba ≠ 0`): `fΛf = k[t]/t²`,
`Tor_i^{fΛf}(Λf,fΛ) ≠ 0` for every i ≥ 1 — NOT stratifying — but
`Ω⁴S ≅ S`: periodic, EC via the round-31 lemma.  Pincer closes with
no gap at this size; both smallest candidates are FORCED periodic, so
counterexample anatomy (non-periodic + eventually rigid) needs bigger
algebras, consistent with Diveris–Purin.  Variant 2 is the standing
calibration model for the descent identity (first concrete
non-stratifying loop datum).  Next: Verdier comparison lemma.

Round 41 (2026-08-08,
[comparison note](notes/2026-08-08-000625-comparison-lemma-proved-derived-quotient.md)):
the COMPARISON LEMMA IS PROVED — one of the two flagged open pieces
falls.  For `K = {M ∈ D(Λ) : Mf ≃ 0}`, the object
`G = cone(Λf ⊗^L_Γ fΛ → Λ)` is a compact generator (elementary
Bousfield/recollement argument, self-contained), so `K ≃ D(B)` for
the derived quotient `B = REnd(G)` and `Ext_Λ^i(S,S) ≅ Ext_B^i(k,k)`
for ALL i with no error term.  `H_0(B) = L`, `H_1(B) = ker μ`,
`H_i(B) = Tor_{i−1}^Γ(Λf, fΛ)`.  Theorem: EC fails at `v` ⟺
`k ∈ per(B)` (minimal-semifree generator counting).  Both pincer
jaws re-derive in one line.  CORRECTION: the round-36/37 REG object
`REL` was wrong — `B` computes Ext and its homology is unbounded;
naive REG-B over `B` is likely FALSE via the abstract candidate
`B₀ = REnd_{k[η]/η³}(k)` (hand-computed `H_0 = k[y]/y²`, `H_i` dim 2
for all i; perfectness of `k` modulo LPWZ double duality — locator
queued).  Hence EC ⟺ `(REG-real)`: no derived quotient of a
finite-dimensional elementary algebra at a loop vertex has perfect
simple.  Next: transplant the ILP trace to `B` with the ambient
`Λ`-anchor — the exact ingredient abstract `B₀` lacks.

Round 42 (2026-08-08,
[Massey/A∞ note](notes/2026-08-08-001351-massey-tower-and-a-infinity-reformulation.md)):
trace route closed: `HH_0(B) = L/[L,L]` keeps the loop, every
finite-length `L`-module is `B`-perfect with vanishing rad-trace
(proved), but additivity dies at the unbounded Postnikov tail — the
ILP anchor-kill reappears as a boundary-at-infinity.  The finer
invariant is the loop's MASSEY TOWER: hand computation shows
`⟨y,y,y⟩ ∌ 0` in `B₀` (essential triple power; no strictly
square-zero representative), while realizable loops lift strictly
nilpotently and carry the explicit Drinfeld witness `w = Σ p_i h q_i`.
Reformulation via Keller/LPWZ Koszul duality: EC (elementary) ⟺
(EC-A∞), a statement about finite-dimensional A∞-algebras whose
cobar homology is concentrated in degree 0; `B₀` visibly fails that
condition (`H_1 ≠ 0`).  Named first attack: (EC-Koszul) — a
finite-dimensional Koszul algebra with a loop at `v` has
`dim e_vΛ^!e_v = ∞`; not covered by GSZ/LM.

Round 43 (2026-08-08,
[Koszul-shell note](notes/2026-08-08-001803-EC-koszul-grounding-and-matrix-hilbert-shell.md)):
(EC-Koszul) grounded.  One-vertex case PROVED (units in `ℤ[t]`:
`H_E(t)H_Λ(−t) = 1` with both polynomial forces `Λ = k`).  General
case reduced to the matrix statement (POS): no polynomial `P` with
`P(0) = I`, `Q = P⁻¹` entrywise coefficient-nonnegative, loop
`A_vv ≥ 1`, and `Q_vv` polynomial.  Hand computation: corner-only
conditions are CONSISTENT to `t⁴` (`abc = 1 + aγ + bβ`,
`δ = (1+β)(1+γ)+1`), so corner bookkeeping cannot suffice, but full
entrywise positivity bites — the simplest family member dies at `t⁴`
with off-corner coefficient `−4`.  Two-sided rigidity picture:
over the Koszul dual `E`, EVERY vertex of a finite-dim Koszul `Λ`
is eventually rigid (`Ext_E(T_v,T_v) = e_vΛe_v`) — eventual-rigid
loops are abundant on INFINITE-dimensional algebras (`k[x]` the
trivial case); EC = the assertion that finiteness excludes them.
Next: positivity structure of `P⁻¹` or the Koszul-complex corner
pairing.

Round 44 (2026-08-08,
[ETA note](notes/2026-08-08-002340-eta-theorem-skeleton-and-x2-lemma.md)):
sharpened target (ETA): the dual loop `η = x*` is non-nilpotent in
`E` — implies (EC-Koszul).  PROVED the x²-lemma (no Koszulness
needed): a finite-dimensional quadratic algebra with a loop has a
defining relation with nonzero `x⊗x`-coefficient, i.e. `η² ≠ 0`
always — the `N = 2` case is closed unconditionally.  PROVED:
`gldim E ≤ ℓ` with f.g. finite free resolutions of simples (finite
Koszul complex), and `[E,E]₁` is off-diagonal, so a loop class never
lies in it.  Trace skeleton: `η^N = 0` + additivity of the
Hattori–Stallings trace along the `η`-power filtration forces
`η ∈ [E,E]₁ = 0`, contradiction.  COMPLETE MODULO (FFR-η): finite
f.g. free resolutions for the ideals `η^iE` (Lenzing-pattern;
locator queued; `E` non-noetherian in general so not free).  The
anchor-kill obstruction of rounds 33/42 is ABSENT here — finite
gldim means no stabilization.  (FFR-η) ⟹ EC on the full Koszul
stratum, strictly beyond GSZ/LM.

Round 45 (2026-08-08,
[noetherian-theorem note](notes/2026-08-08-003348-EC-koszul-noetherian-theorem-and-q-ladder-no-go.md)):
THEOREM (proved/agent, literature-anchored): every finite-dimensional
Koszul algebra whose Ext-algebra `E` is graded right noetherian
satisfies EC at every loop vertex — the dual loop `η` is
non-nilpotent.  Trace core confirmed against MIT OCW 18.706 Lec 11
(HS trace extends to f.g. modules over noetherian rings of finite
homological dimension, additive; Lenzing Math. Z. 108 (1969)
313–324 is the original).  Covers Fg-type algebras and
exterior/quantum-exterior duals; no self-injectivity assumed; new
stratum beyond GSZ/LM.  NO-GO recorded: the q-weighted trace
(dropping FFR) degenerates via the diagonal ladder
`q^αη − q^{α+1}η` — finite cell support is necessary, the
rounds-33/42 boundary-at-infinity in a new guise.  Single remaining
gap for full (EC-Koszul): (FFR-η) over non-noetherian `E`
(candidates: Koszulity of `X_η`, Piontkovski coherence).

Round 46 (2026-08-08,
[smoothness note](notes/2026-08-08-003922-smoothness-regularized-trace-and-koszul-module-criterion.md)):
three durable results toward (FFR-η).  (1) `E` is HOMOLOGICALLY
SMOOTH: the bimodule Koszul complex is a length-`ℓ` f.g. free
bimodule resolution — (ETA) is the noncommutative-graded "smooth ⟹
reduced-at-loops" principle.  (2) Sharpened no-go: the canonical
smooth-resolution trace is IDENTICALLY ZERO for every module (all
diagonal entries vanish), so infinite-rank resolutions are
trace-blind — resolution-dependence proved by the `E`-vs-`[E]`
comparison; (FFR-η) is irreplaceable.  (3) FFR criterion: for
KOSZUL `E`-modules, FFR ⟺ finite-dimensionality of the Koszul-dual
module over the noetherian side `Λ`; `ηE` fails Koszulity (its
Λ-shadow `X_η` has a nonlinear syzygy), so the open piece is the
extension to modules with finitely many linear strands.  CDC (census
claim 45) examined and declined as pivot — no better leverage.

Round 47 (2026-08-08,
[strand note](notes/2026-08-08-004137-strand-reformulation-necklaces-and-eta-homology.md)):
(FFR-η) reformulated: every Tor-strand `T^{(s)}(ηE)` is PROVED a
finite-dimensional Λ-module (supported in ≤ ℓ+1 homological
degrees), so the gap is exactly "finitely many nonzero strands" —
infinitely many short-lived strands is the only failure mode.
HH₀(E) computed in necklace form via round-46 smoothness (loops =
length-1 necklaces, survive; off-diagonal dies) — the cyclic
structure is ready for a Van den Bergh-type pairing.  Named the
decisive candidate lemma (ZF): the η-homology
`Z = ker(λ_η)/im(λ_η)` on `A = e_vE` is finite-dimensional;
(ZF) + descending induction through `η^iE` ⟹ (FFR-η) ⟹ full
(EC-Koszul).

Round 48 (2026-08-08,
[PBW-theorem note](notes/2026-08-08-004548-EC-for-PBW-algebras-theorem.md)):
TWO new unconditional theorem strata.  Theorem 1 (pure-square
loops): `x⊗x ∈ R` ⟹ `x^{⊗i} ∈ K_i` for all `i` ⟹ EC at `v` —
so (EC-Koszul) is open only for `x̄² ≠ 0`.  Theorem 2 (PBW):
every finite-dimensional G-quadratic algebra satisfies EC at every
loop vertex — finiteness forces `x⊗x` to be a GB leading term
(else all `x^{⊗i}` normal: infinite basis), and PBW duality makes
`x*^{⊗i}` normal in `E` for all `i` (`#E-normal₂ = dim E₂ = dim R
= #Λ-leading₂`); includes all quadratic monomial algebras, no
noetherianity or trace machinery.  (ZF) corrected to N-complex form
(`Z_j = ann(η^j)/η^{N−j}A`).  Open region now: Koszul, non-PBW,
`E` non-noetherian, `x̄² ≠ 0` — thin.  Finishing candidate:
replace the GB by Backelin's distributive common bases
(coherence-of-bases across degrees).

Round 49 (2026-09-02,
[power-relation note](notes/2026-09-02-101552-power-relation-criterion-and-pos-refutation.md)):
owner re-allocated EC and asked for a big result in short recorded rounds.
The loop subalgebra `R_n = k[x]/(x^n) -> eAe` gives an exact functor
`M |-> eM` with `S |-> k`, hence a graded algebra map
`φ: Ext_A(S,S) -> Ext_{R_n}(k,k) = k[ε,t]/(ε^2)` with `θ |-> ε`.  PROVED:
`φ` is nonzero in degree 2 iff the loop power `x^n` is a minimal relation
(`x^{⊗n} ∉ JI + IJ`); then `t` lies in the image, so `Ext^i(S,S) != 0`
for ALL `i` and `Ext_A(S,S)` contains a non-nilpotent element.  This
re-derives the square-zero (`n = 2`) propagation and Green--Solberg--
Zacharia, and is independent of the special-biserial theorem; calibrated
in QPA on four two-vertex algebras (`E1`, `E4` satisfy the criterion; `E2`,
`E3` fail it and hold EC by periodicity).  PROVED: in the bigraded
degeneration `gr_J gr_x A` the loop power is always a minimal relation, so
EC always holds for the degeneration; survival under the May spectral
sequence is the remaining question on that route.  NEGATIVE: the
round-43 numerical statement (POS) is false (exhaustive search: 4 and 18
solutions in the `r=2`, degree-3 and `r=3`, degree-2 strata), but every
solution was then reported excluded by codex's zero-Euler constraint.
**Correction, 2026-09-05:** that constraint is unverified: its derived-balancing
proof ingredient is refuted by the [explicit counterexample](../extension-conjecture-proof/notes/2026-09-05-091800-noncentral-derived-loop-actions-and-terminal-parity.md).
The numerical solutions are not excluded by that argument. The current
`extension-conjecture-proof:71` records the counterexample to balancing.  Recorded: bounded corner
Tor `Tor^Γ_*(eAf,fAe)` (in particular `pd_Γ(fAe) < ∞`) forces EC, as a
corollary of `extension-conjecture-proof:23`.  Named working conjecture
(EC-strong): a simple with a loop has a non-nilpotent self-extension
class; every known case produces one.

Round 50 (2026-09-02,
[Tor-test note](notes/2026-09-02-110422-tor-test-criterion-syzygy-return-and-two-vertex-census.md)):
PROVED the module-theoretic reformulation: EC fails at `v` iff some
syzygy `Ω^m S` lies in `^⊥S = {M : Ext^*(M,S) = 0}`, and `^⊥S` is exactly
the image of the exact fully faithful induction `Af ⊗_Γ -` on
`T_Γ(U) = {X : Tor_{>0}^Γ(eAf, X) = 0}` (with `pd_A Φ(X) = pd_Γ X`).
Hence the TOR-TEST CRITERION: if every `X in T_Γ(eAf)` has finite
projective dimension, EC holds at `v`; corollaries: `gldim fAf < ∞`,
`fAf` local with `eAf` having a simple summand, `fAf = k[t]/(t^n)` with
`eAf` non-free, `eAf` projective.  PROVED the syzygy-return theorem: if
`S | Ω^p S` then the split-projection class in `Ext^p(S,S)` is
non-nilpotent and `Ext^{mp+j}(S,S) ⊇ Ext^j(S,S)`.  Recorded that the
complete-intersection corner `k[x,y]/(x^2-y^2,xy)` over `GF(3)` escapes
both the power-relation and the return mechanisms (Eisenbud operators
supply the non-nilpotent class).  CENSUS: all 252 finite two-vertex
algebras of the quadratic-plus-one-cubic menu over `GF(2)` satisfy
power-relation, return, or eventual periodicity, and every one is already
decided by the Tor-test corollaries (corner `k` or `k[t]/t^2`, bridge
simple or free).  The hard core is isolated: corners with at least two
generators and a Tor-blind bridge, smallest candidate
`Γ = k[s,t]/(s^2,t^2)`, `eAf ≅ Γ/(s)`, `fAe ≅ Γ/(t)`.

Round 51 (2026-09-02,
[ladder note](notes/2026-09-02-111903-ladder-theorem-and-klein-corner-hard-core.md)):
PROVED the LADDER THEOREM: an exact sequence
`0 -> K -> Ω^{p+q}S -> Ω^pS -> 0` with `Ext^*(K,S) = 0` gives
`Ext^{i+q}(S,S) ≅ Ext^i(S,S)` for all `i >= p`, hence EC whenever the
window `[p, p+q)` is not all zero (automatic for `p <= 2`); eventual
periodicity and syzygy return are the cases `K = 0` and split.  PROVED the
exact local-quotient form: EC fails at `v` iff `L ⊗^L_A S` is perfect over
`L = A/AfA`, with `H_0 = k` and `Tor_1^A(L,S) = 0` always.  HARD CORE
REALIZED: two Klein-corner algebras over `GF(2)` (`H1`: relations
`s^2,t^2,st+ts,as,tb,ba,x^2+ab,bxa+st`, dim 16, marked pattern `1,1,1,0`
repeating with all syzygies indecomposable of linearly growing dimension;
`H2`: `s^2,t^2,st+ts,as,tb,x^2+ab,xa`, dim 19, marked pattern all ones
with linear growth to `S_2`) defeat the power-relation, Tor-test, return
and periodicity criteria, but both carry ladders (`H1`: `Ω^4S -> S` with
`S`-orthogonal kernel `(4,4)`; `H2`: `Ω^3S -> ΩS` with kernel `(6,8)`),
which decide EC there.  Corner Tor computed: `H1` has a Tor-independent
bridge pair (bounded derived-quotient homology, so it is also covered by
`extension-conjecture-proof:23`), whereas `H2` has `Tor_i^Γ(U,V) = k` for
every `i >= 1` together with a Tor-blind bridge: the first witness beyond
every previously recorded criterion, decided only by its ladder.  Klein
census in progress (218/482 cases, 47 finite so far).  Working statement (EC-ladder): Tor-test or a ladder with
`p <= 2` at every loop vertex.

Round 52 (2026-09-02,
[census note](notes/2026-09-02-123525-klein-corner-censuses-and-the-growth-frontier.md)):
PROVED the local-quotient-complex lemma: `Q = L ⊗_A P_•(S)` is a minimal
free `L`-complex of ranks `b_i` with `H_i(Q) = Tor_i^A(L,S)`, and `t_i`
equals the `eA`-multiplicity in the resolution of the right module
`L_A = eA/eAfA`; EC fails iff `Q` is finite; at a last marked degree
`t_N >= b_N·dim soc(L_L)`; a ladder forces eventually periodic marked
Betti numbers (equivalently `Ω_B`-periodicity of the residue over the
derived quotient).  CENSUSES CLOSED: rank-two Klein corner, 482 cases,
132 finite (26 Gröbner timeouts), 108 with return or periodicity, the
other 24 classified (square-zero loops, `H1`/`H2` ladder families,
minimal cubic powers, simple-summand bridges) except the GROWTH FRONTIER
`H3 = (x^2+ab, xa, sbx)` with `ba` free and its mirror: marked pattern
`1,1,1,2,3,5,9,16,28,49,86`, no return through degree 10, no ladder
possible, loop power in `IJ`.  Rank-three corner (both bridges on one
plane, linearly growing corner Tor), 200 cases, 18 finite, all decided by
return at degree 3 or a square-zero loop.  Next: the `Ω`-graph of `H3`
and its minimal `L`-complex.

Round 53 (2026-09-02,
[marked-cycle note](notes/2026-09-02-124715-marked-syzygy-cycles-decide-the-growth-frontier.md)):
PROVED the marked-cycle theorem: if an indecomposable nonprojective
summand `N` of some `Ω^pS` with `Hom(N,S) != 0` lies on an oriented cycle
of length `q` in the syzygy graph, then `Ext^{p+mq}(S,S) ⊇ Hom(N,S) != 0`
for all `m` (stable maps `N -> S` equal ordinary maps).  This generalizes
syzygy return and is independent of ladders (compatible with exponential
marked growth).  The growth frontier `H3` is decided by it: its syzygies
are sums of six indecomposables, `ΩS` (top `S ⊕ S_2`) lies on the 2-cycle
`ΩS -> N4 -> ΩS`, and `Ω(ΩS)` contains `Ae`, giving all degrees; the
Fibonacci multiplicities are the powers of the graph's transition matrix.
The catalogue now has five mechanisms and covers every algebra examined.

Round 54 (2026-09-02,
[Ω-finite note](notes/2026-09-02-132741-omega-finite-reduction-and-the-cap-gap.md)):
owner narrowed the campaign to the Ω-finite theorem by proof only and
stopped the running syzygy-graph census (86 of 252 graphs computed; all
had a marked vertex on a cycle, always `S`, `ΩS` or `Ω^2S`). As
[corrected in December](notes/2026-12-31-200129-the-finite-syzygy-diagram-descends-to-finite-fields.md), the relevant nonprojective
vertices Z are the descendants of reachable cycles. This is the union of
supports over every tail of degrees. Eventual vanishing is equivalent to
all these vertices lying in the total left perpendicular of S, and gives
vanishing above |V|−|Z|. For right modules use X⊗ᴸ_A L. A nonzero free
restriction in degree zero requires the syzygy to lie in the total
perpendicular, including its projective summands. The loop-power and
bridge-cycle mechanisms here are at the submodule level only.

Round 55 (2026-09-02,
[killed-generator note](notes/2026-09-02-133416-killed-generator-lemma.md)):
PROVED the killed-generator lemma: if a minimal generator `g` of a module
`N` at vertex `w` satisfies `gc = 0` for `c in e_wA` with `c` outside
`Σ (ω)_g J` (in particular for any arrow `c`), then `e_g c` is a minimal
generator of `ΩN`; hence a marked generator killed by the loop, or any
generator killed by an arrow into `v`, forces `Ext^1(N,S) != 0`.  Round
49's power criterion is the case `N = ΩS`.  Consequences for a failure of
EC: the marked generators of the last marked syzygy are not loop-killed,
their loop-nilpotency power lies in `eAfAe`, their annihilators lie in
`eAfA` (so the cyclic modules they generate surject onto `L_A`), and every
generator of every later syzygy is moved to nonzero elements by all
arrows into `v`.  Also PROVED: under `xa = 0`, `x^2 = ab`, `b` injective
on `eA`, the relation module `Ω^2 S` is the pullback of `eA -> xA` along
`D = {d : ad in xA} -> xA`, so the bridge 2-cycle `ΩS -> aA -> ΩS` follows
from the single splitting condition "`b·eJ` is a direct summand of
`ann_{e_wA}(a·)`" (satisfied in `E3`, `H2`, `H3`).

Round 56 (2026-09-02,
[cycle-theorems note](notes/2026-09-02-135044-cycle-theorems-and-coordinate-minimal-loop-powers.md)):
PROVED the loop-power cycle theorem (`x^{n-1}A` and `xA` alternate as
syzygy summands under three splitting hypotheses on the annihilators of
loop powers, giving all degrees) and checked that monomial algebras
satisfy them via Huisgen-Zimmermann's path-module decomposition, so
Green--Solberg--Zacharia is a corollary.  PROVED the bridge cycle theorem
(`xa = 0`, `x^2 = ab`, `b` injective on `eA`, `b·eJ` splits off
`ann(a·)`, `aA` splits off `ann(x·)`), which decides `E3`, `H2`, `H3` in
all degrees.  PROVED the coordinate-minimality criterion: a loop power
`x^k` killing a marked generator `g` and not lying in `R_g J` (`R_g` the
coordinate ideal of `g`) forces a marked next syzygy; at the entrance of
a failure every such power lies in `(eAfA)J`.  Recorded the constraints
on cyclic caps `eA/I` (`I in ^⊥S`, `f`-generated, generators surviving
all arrows into `v`).  The Ω-finite theorem stays open at the splitting
step; no computation was run.

## Target history

| Target | Exact scope | Status in this campaign | Decision |
|---|---|---|---|
| Gorenstein bimodule conjecture (`GBC_all`) | finite-dimensional algebras, per Cruz--Marczinzik arXiv:2508.18398v1 | parked 2026-08-07 | All routes converge on symmetric `TC2_all` / relativized `YamDom`; owner directed pivot away from stratum iteration; 28 rounds of durable theorems retained |
| Periodicity conjecture (`PerC_all`) | twisted-periodic implies periodic | skipped 2026-08-07 | Preferred pivot, but `threads/periodicity-conjecture-proof` reactivated by codex at 23:05:39 — active-thread collision forbidden |
| Extension conjecture (`EC_all`) | census claim 36, all Artin algebras | universal statement refuted in characteristic zero and over F₂ | The elementary Ω-finite case holds for level-two corners and reduces in general to finite fields. |

## Completion status

Not complete.  No qualifying proof yet.

## Corrections and durable obstructions

- [December graph and cap conventions](notes/2026-12-31-200129-the-finite-syzygy-diagram-descends-to-finite-fields.md) supersede the corresponding statements of round 54.
- The target-selection statement that `GBC` carries "no TC2 kernel" was
  wrong and is corrected (2026-08-07): on the gendo-symmetric stratum
  `(H1) => (H2)`, so GBC there equals NC there and contains the open
  generator-relative TC2 statement over symmetric algebras. The later
  all-field refutation of GBC is recorded in [the campaign table](CAMPAIGN.md#route-history).
- Round 30's "monomial theorem" for EC is a rederivation of a known
  result (Green--Solberg--Zacharia 2001, per ILP arXiv:1103.5361v1
  lines 645--647); status corrected to proved/literature on 2026-08-07.
  The special biserial case is also known (Liu--Morin 2004) and was
  removed from the queue before being worked.
- The round-36/37 REG framing targeted the wrong dg algebra
  (corrected 2026-08-08, round 41): `REL = L ⊗^L_Λ L` has bounded
  homology at a counterexample but does not compute `Ext_Λ(S,S)`;
  the derived quotient `B` does (comparison lemma, proved), and its
  homology is unbounded in general.  Bounded-homology REG is
  therefore vacuous for EC, and the naive unbounded version is
  likely refuted by `B₀ = REnd_{k[η]/η³}(k)`.  The surviving open
  statement is `(REG-real)`: realizable derived quotients never have
  perfect simple.
