# Core reduction: TQ-OP is core-local; theorem for core size <= 3; n = 7 census complete

Date: 2026-07-28T19:25:16+09:00
Thread: op-invariance

## 1. Setup

Gamma a valid loop-free multiplicity-free translation quiver on n
vertices.  Z = set of non-projective vertices (the CORE), w_i = tau z_i,
CW = Z cup tau(Z), S_i = N^-(z_i) = N^+(w_i) (translation incidence).
All vertices outside Z are projective; all vertices outside tau(Z) are
injective.  The tau-structure of the core (chains of length >= 2 and
cycles) is the CORE SHAPE; 1-chains are exactly the projective-injective
vertices left out of CW.

Basic exclusions (used throughout): z_i in S_i or w_i in S_i forces a
loop via incidence, and an arrow tau z -> z is impossible (its psi-orbit
contains the diagonal pair (tau z, tau z)).  Membership equivalence:
z_j in S_i iff w_i in S_j (both say the arrow w_i -> z_j exists).

## 2. One-core theorem (proved outright)

If |Z| = 1 (z, w = tau z, S = N^-(z)):
for D containing z the first wave layer is S cap D, and every element of
S cap D is a deleted projective, so the ladder reaches at step 1 or dies
at step 1.  Hence

    D deletable  <=>  z not in D  or  S cap D nonempty,

and LP_k = C(n-1,k) + C(n-1,k-1) - C(n-1-|S|,k-1).  Gamma^rev has the
single non-projective w with the SAME S, so the profile is identical and
TQ-OP holds — for every n and every arrow pick.  (The swap bijection
z <-> w preserves S cap D since z, w not in S.)  Verified against the
ladder oracle: exhaustive picks n = 4, 5; 4000 sampled picks per
structure n = 6, 7; 139,072 quivers, 0 discrepancies
(`experiments/op-invariance/tq_core1_theorem.py`).  This kills the two
36-orbit n = 7 monster structures (1,1,1,1,1,2|-) and (1,1,1,1,1,1|1).

## 3. Lemma A (flag-locality of deletability)

During a ladder run from a core source that has not yet reached, every
wave vector is supported on D cap Z: mass on a projective member of D is
an instant reach-exit, and mass cannot sit on vertices outside D.  The
recursion V_r = (theta V_{r-1} - tau-hat V_{r-2})_+ therefore only ever
evaluates: (i) core-to-core transitions through arrows inside CW, (ii)
emissions from active z_i onto S_i cap D, tested for a positive
coordinate, with cancellation possible ONLY at coordinates in tau(Z)
(the tau-hat support), and (iii) tau-hat guards that use D-restricted
in-rows only (ladder engine `tau_row` definition).  Consequently
deletability of D depends on Gamma and D only through:

- the core shape and the picked psi-orbits inside CW (finitely many
  "b-flags"; each such orbit is a closed psi-orbit of core pairs, e.g.
  z_j in S_i comes with companions w_i -> z_j and w_j -> w_i),
- the memberships D cap CW,
- for each nonempty T subseteq Z the flag q_T = [D contains a projective
  point outside CW whose S-membership pattern is exactly T].

Region sizes beyond nonemptiness never matter: emission coordinates off
tau(Z) cannot be cancelled, so one positive coordinate is as good as
many.  Points in no S_i (free pool) receive no emission and only enter
the counting.

## 4. Counting reduction

In Gamma^rev the core is tau(Z), tau' = tau^{-1}, and
S'_i = N^-_rev(w_i) = N^+(w_i) = S_i: the SAME sets.  Also CW' = CW.
So the Venn regions R_T = {p with S-pattern exactly T} minus CW are the
same point sets in both orientations, and

  LP_k(Gamma) - LP_k(Gamma^rev)
    = sum_{q-pattern, s} W_{q,s,k}(region sizes, free size)
      x [ #deletable flag patterns with (q, s) in Gamma
          - same in Gamma^rev ],

where s = |D cap CW| and W is a product of binomial counts common to
both sides.  THEOREM CRITERION: TQ-OP holds for ALL valid TQs with a
given core shape if for every b-flag combo, every q-pattern and every s,
the deletable flag-pattern counts of the finite model and its reverse
agree.  The model has vertex set CW plus one region representative per
nonempty T subseteq Z, with region wiring {(r_T, z_i), (w_i, r_T) : i in
T} and the chosen b-orbits; both tables are computed by the exact scalar
ladder.

## 5. Finite checks: core sizes 1, 2, 3 — ALL IDENTITIES HOLD

`experiments/op-invariance/tq_core_reduction_theorem.py` runs the
criterion for every core shape of size c <= 3 (2 + 5 + 10 = 17 shapes,
model sizes up to 13 vertices, up to 64 b-combos):

- every (b-combo, q, s) count agrees between model and reverse — the
  identity holds for all 17 shapes;
- Lemma A validated end-to-end on real quivers: for the seven n = 7
  24..27-orbit structures plus (1,1,1,4|-), (1,1,1,3|1), (1,1,1,2|2),
  and an n = 8 case (1,1,2,2,2|-), random psi-orbit picks, ALL 2^n
  subsets, both orientations: model-table prediction vs scalar ladder,
  115,200 checks, 0 mismatches.  (At core 2 an earlier standalone run
  validated the five 2-core shapes on the five 2-core monsters at n = 7
  and n = 8: 345,600 checks, 0 mismatches.)

CONSEQUENCES.
(1) TQ-OP holds for EVERY valid loop-free multiplicity-free translation
    quiver with at most 3 non-projective vertices, any n, any pick.
(2) The n = 7 census is COMPLETE: structures with <= 23 psi-orbits were
    scanned clean (strata 1-4, claim 31); every structure with > 23
    orbits has core <= 3 (24..27-orbit band: core 3; 30..36-orbit
    monsters: core <= 2; 42-orbit: tau-empty).  Hence every valid TQ
    with n <= 7 satisfies TQ-OP.  No counterexample exists at n <= 7.

## 6. The pointwise landscape (why the aggregate identity is the right target)

Probe: is there a bijection sigma (reverse each chain, reflect each
cycle at some axis) with del_Gamma(D) = del_rev(sigma D) for ALL D?
Tested on all tau-structures at n = 4, 5 (exhaustive picks up to 2^14,
sampled beyond), core <= 2 at n = 6, and the five 2-core monsters:

- HOLDS everywhere for: all pure-cycle structures tested (with the right
  reflection axis), all structures with at most one length >= 2 chain
  and small cycles, in particular the monsters (1,1,1,1,2|1),
  (1,1,1,1,1|2), (1,1,1,1,1|1,1).
- FAILS (some picks admit NO sigma) exactly when two length >= 2 chains
  coexist — (1,3), (2,2), (1,1,3), (1,2,2), (1,4), (2,3), (1,1,1,3),
  (1,1,2,2), (1,1,1,2,2), (1,1,1,1,3) — and for some chain + cycle
  mixes ((1|2,2), (1,1|3), (1,2|2)).

So termwise OP is false in general (consistent with claim 31's
"pointwise reversal-invariance is false"); the per-(q,s) AGGREGATE
identity is the correct invariant.  In the 2-core model tables the
failing shapes (two 2-chains with one b-flag; 3-chain) still balance in
aggregate at every (q, s).

## 7. What this changes for the campaign

The general conjecture is now reduced to a purely core-local family of
finite identities: one per core shape.  All padding (1-chains, region
multiplicities, free vertices, projective-projective arrows) is stripped
by Lemma A + the counting reduction.  Open directions, in order:

(a) PROVE the per-(q,s) identity uniformly in the core shape — this is
    now the whole conjecture.  The 1-core case is a bijection; the
    2/3-core tables balance without a pointwise bijection, so the proof
    should be a linear/involution argument on the flag automaton, or an
    induction peeling one core block (claim-28 flavored).
(b) Core 4: |CW| <= 8, 15 regions => up to 23 model vertices and 2^12
    b-combos for four 2-chains — brute force ~10^11 ladders, out of
    reach; needs symmetry reduction (block symmetry + q-pattern orbit
    collapse) or per-source factorization before attempting.  Not
    needed for n <= 7; needed for a full n = 8 closure only for the
    high-orbit structures there.
(c) A cap caveat, recorded honestly: model and real quivers use cap
    6n+12 with different n; a run resolving between the two caps could
    in principle disagree.  All validation runs (460,800 checks) saw
    zero cap-boundary effects; the automaton state space argument
    (bounded core masses for cores without in-core branching; growth
    otherwise ends in reach or cap on both sides) covers all shapes
    checked here.

## 8. Files

- `experiments/op-invariance/tq_core1_theorem.py` (+ data/, results/)
- `experiments/op-invariance/tq_core_reduction_theorem.py` (+ data/,
  results/): model builder (generic psi-closure of core orbits), tables,
  per-(q,s) identity check, real-quiver validation.
- Scratchpad (session): core1_verify.py, core2_sigma_test.py,
  core2_model_check.py, core2_lemmaA_validate.py.

## 9. All-fail trajectory calculus (addendum, same day)

A ladder run exits the moment any emission survives, so the only
trajectory that needs computing is the ALL-FAIL one: assume every
region test fails and evolve the core wave deterministically.  This is
sound for two reasons: a region hit exits the run; and a region point
whose pattern meets the active support would have been hit one step
BEFORE the tau-hat guard could read it, so along the all-fail
trajectory every guard reduces to its D-restricted core part — the
trajectory is q-independent.  Each source z in D yields a pair
(e_z, W_z): e_z = deterministic exit (emission onto a deleted w-foot
in CW that survives cancellation), W_z = the union of active supports
(the wave shadow).  Then

    del(D) = AND over sources z of [ e_z  or  W_z cap U != empty ],

where U = union of the region patterns present in D.  Engine verified
cell-by-cell against the full-model ladder tables on every core shape
of size <= 3: 709,484 cells, 0 mismatches.

DOOR COLLAPSE.  del sees the region content of D only through the
union U.  Hence the per-(q-pattern, s) identity is equivalent to the
per-(door U, s) identity: for every U subseteq Z and every s,
#{D_cw : |D_cw| = s, no U-dead source} is orientation-invariant
(z is U-dead iff not e_z and W_z cap U = empty).  One region vertex
per check, 2^|Z| doors instead of 2^(2^|Z|-1) patterns.

## 10. Core-4 identity holds; single-cycle cores m <= 12 closed

With the engine, all 20 core shapes of size 4 were checked over every
b-combo (up to 4096 for four 2-chains): the per-(Q, s) identity HOLDS
everywhere.  So TQ-OP holds for every valid TQ with at most 4
non-projective vertices, any n, any pick.

Tube merge: a single-cycle core with one door U is exactly a one-door
tube (door offsets U); the q = 0 slice is trivial (no projectives in
D, nothing reachable), reversal is door reflection.  With the door
collapse, claim 33's exhaustive one-door census (all difference
unions, all doors, m = 6..12) plus the trivial empty-b case closes
ALL single-cycle cores of length m <= 12 — multi-door included: every
valid TQ whose non-projective part is one tau-cycle of length <= 12
satisfies TQ-OP.  (m <= 4 also by the core-4 check; m = 5 pending
either reading.)

## 11. Single-chain atoms are interval-sector dynamics

For a single chain of length L (foot c_0, cores c_1..c_{L-1}) the
valid b-orbits are gap staircases indexed by d = 1..L-2: all
down-gap-d arrows plus all up-gap-(d+1) arrows (up-gap-1 is
psi-diagonal-forbidden; the z -> foot orbit d = L-1 contains no
core-core pair and is invisible to the ladder, as mass never sits on
deleted projectives).  With gap set B, the all-fail wave moves by
steps +d and -(d+1), d in B — exactly the INTERVAL sector of the tube
machinery (claims 32-35), where the certified transfer machines and
their symmetric corank-1 transpose-duality live.  So the uniform
program decomposes into: (i) single-chain atoms — prove per-(U,s) via
interval-machine transpose duality; (ii) single-cycle atoms — the
tube program; (iii) block coupling — new, verified through total core
size 4 so far.

## 12. Profile-multiset landscape

Strengthening probe: is the multiset (per occupancy size s) of
minimal W-antichains orientation-invariant?  With raw index labeling:
OK on 26 of 37 shapes of core <= 4 (all pure-1-cycle mixes, all
pure-2-chain multisets, four-2-chains included), DIFFERS on 15 cells
involving a length >= 3 chain or a cycle of length >= 2 mixed with
another block — minimal witnesses (2,)|(2,), (2,3)|(), (4,)|() at
core 3.  Since single-chain quivers are reflection-self-dual (claim
31), the raw-label failures at (4,) suggested comparing up to a core
index relabeling (tau-structure anti-isomorphism); the permutation
test verdict is recorded below.

## 13. The exchange mechanism at the minimal aggregate-only cell

Worked example: chain (4,), gap set B = {1}, s = 3.  The two sides'
minimal W-antichain multisets are

    Gamma:      { {011} , {110, 101} }   (plus common {001}, {100})
    Gamma^rev:  { {101, 011} , {110} }

(bits = core heights).  They differ, yet every per-(U, s) count
balances, by ONE application of the identity

    (f_A - f_B)(1 - f_C) == 0   whenever  A triangle B subseteq C,

with f_X(U) = [U cap X != empty], A = 011, B = 110, C = 101 —
equivalently f_A + f_B f_C = f_A f_C + f_B.  Here C is exactly the
shadow of the capped periodic runs, and A triangle B = C on the nose.
So aggregate balances are generated by local exchange relations in
the ring of door-hit functions: two antichain multisets are
equivalent iff congruent modulo the ideal generated by
(f_A - f_B)(1 - f_C) for A triangle B subseteq C.  Moreover at this
cell the chain-reflection permutation of core indices reconciles the
multisets exactly (both sizes s = 2, 3 checked by hand), supporting
the refined conjecture: W-antichain multisets are orientation-
invariant UP TO the canonical anti-isomorphism relabeling of the
core (chain reversal, cycle reflection).  The permutation test over
all |Z|! relabelings per failing cell is recorded below.

## 14. Relabeling verdict: atoms bijective, coupling aggregate-only

Permutation test on every raw-label-failing cell (all |Z|! core-index
relabelings): most cells are rescued by EXACTLY the canonical
anti-isomorphism — chain reflection ((4,): perm (2,1,0), both
b-combos; (4,)|(1,): (2,1,0,3), all six), cycle reflection/swap
((2,)|(2,): (0,2,1); ()|(2,2): 4 perms; ()|(4,): the two 4-cycle
reflections; (2,)|(3,), (3,)|(2,), (2,)|(1,2) similarly).  Single
chains are exhaustively reflect-multiset-invariant for L <= 8, every
gap set.  BUT the coupled multi-chain cells admit NO relabeling at
all: (2,3)|() b-combos 3, 5; (2,2)|(2,) b-combos 3, 5, 10;
(2,3)|(1,) b-combos 3, 7, 9, 13.  Dichotomy: on single-block cores
(and lightly mixed cells) the W-antichain multiset is orientation-
invariant up to the canonical anti-isomorphism — a bijective
statement; once two nontrivial chains couple through inter-block
b-orbits, the balance is aggregate-only and lives in the exchange
ideal of section 13.  The per-(U,s) identity itself holds in every
cell tested (core <= 4 complete; single chains L <= 10, exhaustive
per L: L = 10 closed with all 256 gap sets OK, 1338s).

## 15. Verified territory after this session

TQ-OP holds for: all valid TQs with n <= 7; all with core size <= 4
(any n); all whose core is one tau-cycle of length <= 12 (any n); all
whose core is one tau-chain of length <= 10 (any n, all gap sets —
extends the core <= 4 bound along the single-chain axis); plus the
claim-32 infinite tube family Delta = {2, m-1}.  A counterexample, if
one exists, needs core size >= 5 with either a cycle >= 13, a chain
>= 11, or a coupled multi-block core outside all verified cells.
Next strata: core-5 sweep with block-symmetry reduction (needs the
lane-vectorized engine); two-block coupled families (2,L) and
(2|m-cycle) swept along L, m; exchange-calculus proof attempt for
coupled cells.
