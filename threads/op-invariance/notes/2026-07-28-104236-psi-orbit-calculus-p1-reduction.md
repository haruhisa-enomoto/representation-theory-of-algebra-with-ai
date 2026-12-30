# The psi-orbit calculus: single-chain self-duality and the |P|=1 reduction

Date: 2026-07-28T10:42:36+09:00
Agent: claude
Thread: op-invariance
Depends on: `2026-07-28-100051-signed-core-formula-wall-core-identity.md`,
`2026-07-28-095020-orbit-surgery-transpose-symmetry-mesh-category.md`.
Artifacts: `experiments/op-invariance/tq_small_census_p1_reduction.py`,
paired data/results files.

Setting as before: valid = finite multiplicity-free loop-free translation
quiver, tau injective partial with N^-(x) = N^+(tau x); deletability by
factor ladders, nonterm = bad.

## 1. The psi-orbit calculus (proved)

On ordered vertex pairs define psi(u, v) = (tau v, u), a partial
injection (defined iff v in dom tau, inverse (u, v) -> (v, tau^{-1} u)
defined iff u in im tau).  Translation incidence for an arrow set E says
exactly: E is closed under psi and psi^{-1}.  Hence

**Lemma 1.**  The valid arrow sets on a fixed tau-structure are exactly
the unions of psi-orbits containing no diagonal pair (v, v).

Orbit ends: iterating psi lowers pairs until the second coordinate is
projective (down-end = an arrow into some p in P); iterating psi^{-1}
raises until the first coordinate is injective (up-end = an arrow out of
some b in I).  Orbits entirely on tau-cycles are periodic and have no
ends.

Let sigma be any bijection that reverses every tau-chain in place
(c_i -> c_{L-1-i}, possibly permuting equal-length chains) and reflects
tau-cycles (z_i -> z'_{kappa - i} onto a same-length cycle).  Then
sigma tau = tau^{-1} sigma, and on pairs sigma(u,v) := (sigma v, sigma u)
satisfies sigma psi = psi^{-1} sigma.  So sigma maps psi-orbits to
psi-orbits reversing them, and sigma is an isomorphism
Gamma -> Gamma^rev iff E is sigma-invariant as a set of orbits.

## 2. Single-chain self-duality (theorem, proved)

**Theorem.**  Every valid TQ whose tau-structure is one chain and no
cycles satisfies Gamma iso Gamma^rev via the reflection
c_i -> c_{L-1-i}.  Hence TQ-OP holds trivially for these quivers.

Proof.  By Lemma 1 it suffices that reflection maps each psi-orbit to
itself.  The orbit through the down-end (c_{j0}, c_0) is
x_{2m} = (c_{j0+m}, c_m), x_{2m+1} = (c_m, c_{j0+m+1}); it terminates
upward exactly at first coordinate c_{L-1}, i.e. at the up-end
(c_{L-1}, c_{L-1-j0}).  Reflection maps the down-end (c_{j0}, c_0) to
(c_{L-1}, c_{L-1-j0}), the up-end of the SAME orbit.  Since sigma
conjugates psi to psi^{-1}, it maps the whole orbit to itself.  QED

## 3. Orbit types at |P| = 1 and cut-invariance (theorem, proved)

Fix a tau-structure with ONE chain c_0..c_{L-1} plus cycles.  The
psi-orbits fall into four families:

- chain-internal: the orbits of Section 2, parameter j0;
- door families: per cycle Z (write tau z_i = z_{i-1}) and offset
  a in Z_m, the orbit O_a = {(z_{a+t}, c_t)} cup {(c_t, z_{a+t+1})},
  t = 0..L-1 (down-end = arrow z_a -> c_0, up-end = arrow
  c_{L-1} -> z_{a+L}); write S_Z subset Z_m for the offsets present;
- cycle-internal difference families {d, 1-d} (an arrow z_i -> z_{i+d}
  forces the whole diagonal family of difference d and the family of
  difference 1-d; d in {0,1} is forbidden by loop-freeness);
- cycle-cycle offset families (periodic, both directions linked).

**Theorem (cut-invariance).**  For |P| = 1 and L >= 2,
Gamma - {c_{L-1}} iso Gamma - {c_0}, via the chain index shift
c_t -> c_{t-1} together with the simultaneous rotation z -> z+1 of
every cycle.

Proof.  Cutting the bottom keeps every family with door sets S_Z and
chain parameters j0 unchanged (families lose their t = L-1 members).
Cutting the top and relabeling c'_{t-1} = c_t turns door family O_a
into O'_{a+1}: door sets become S_Z + 1; chain-internal parameters j0
are unchanged; cycle-internal and cycle-cycle families are unchanged.
Rotating all cycles simultaneously by +1 is an isomorphism of the
underlying structure that shifts every door set by +1, fixes difference
families (differences are rotation-invariant), and fixes cycle-cycle
families (simultaneous rotation reindexes t -> t+1 inside each family).
Composing identifies the two cuts.  QED

Machine check: 300 random |P|=1 TQs, LP(Gamma - bot) = LP(Gamma - top),
zero failures (artifact part D).

## 4. Boundary locality and the |P|=1 reduction (theorem, proved)

**Lemma 2 (boundary locality).**  For any valid TQ and any injective
vertex b, the Q-deletable sets avoiding b are exactly the Q-deletable
sets of Gamma - {b}.  Dually for a projective p and S-deletability.

Proof.  Deletability of D reads only the induced data on D: arrows
within D, the guard [tau v in D][N^-(v) cap D nonempty], and the root
set P cap D.  Removing b changes none of these for D avoiding b:
b injective means b not in im tau, so no vertex's projectivity changes
(P(Gamma - b) = P(Gamma)); the only new injective is tau b.  QED

**Theorem (|P|=1 reduction).**  TQ-OP holds for every valid TQ with
|P| = 1 iff the BOTH-ENDPOint balance holds for every such TQ:

    B_k = #{D deletable, D contains c_0 and c_{L-1}}
        = #{D reverse-deletable, D contains c_0 and c_{L-1}} = B'_k.

Proof.  Deletable D nonempty must contain the unique projective c_0;
reverse-deletable must contain c_{L-1}.  Splitting on membership of the
other endpoint and applying Lemma 2:

    LP_k(Gamma)     = [k=0] + LP*_k(Gamma - c_{L-1}) + B_k,
    LP_k(Gamma^rev) = [k=0] + LP*_k((Gamma - c_0)^rev) + B'_k,

where LP* omits the empty set (for L = 1 the middle terms are absent).
Induct on L: for L >= 2, Gamma - c_0 and Gamma - c_{L-1} are |P|=1
quivers with chain length L-1 (or |P|=0, all-cycle, trivial profile,
when L = 1); by induction TQ-OP gives
LP*((Gamma - c_0)^rev) = LP*(Gamma - c_0), and cut-invariance gives
LP*(Gamma - c_0) = LP*(Gamma - c_{L-1}).  Subtracting, TQ-OP for Gamma
is equivalent to B_k = B'_k.  Conversely TQ-OP implies the balance by
the same identities.  QED

Machine check: boundary identity and both-endpoint balance, 300 random
|P|=1 TQs, zero failures (artifact part D).

So the wall calculus at |P| = 1 is now pinched to a single stratum:
sets containing both chain endpoints.  Pointwise it is FALSE there
(82/604 both-endpoint sets differ, artifact part E); the balance is
aggregate.

## 5. Reverse-isomorphism: the generic mechanism and its limits

By Section 1, an anti-automorphism exists iff the orbit set is
sigma-invariant for some choice of cycle reflections and chain/cycle
pairings.  For door families, sigma with cycle offset kappa maps O_a to
O_{kappa - a - L}, so a single cycle needs its door set S to satisfy
S = (kappa - L) - S for some kappa: S must be reflection-symmetric in
Z_m.  Machine statistics (artifact part C, n <= 7): at |P| = 1, 150/150
random TQs admit an anti-automorphism; at |P| = 2 it fails on 107/150,
at |P| = 3 on 122/150.

The symmetry is NOT forced: the tube with m = 6, S = {0,1,3}
(asymmetric in Z_6) is a valid TQ with no anti-automorphism, yet its
profiles agree ([1,1,3,3,1,0,0,0] both ways).  So reverse-isomorphism
is the generic but not the universal mechanism even at |P| = 1, and any
proof of the both-endpoint balance must handle asymmetric door words.

## 6. Tube strata and the door-word reflection identity

For tubes (one cycle Z_m, door chain of length 1, door set S, internal
difference families Dint), reversal stays inside the family:
Gamma(S, Dint)^rev iso Gamma(-S-1, Dint) via z_i -> z_{-i}.  Combined
with rotation invariance, TQ-OP on tubes is the door-word reflection
identity B_k(S, Dint) = B_k(-S, Dint).

- Dint empty: deletability is the one-step rule T subset S+1, so
  B_k = C(|S|, k-1) and the identity is trivial (this explains why the
  plain tube census carries no information).
- Dint nonempty: the ladder genuinely walks the cycle with mesh
  subtractions.  Census: all S up to rotation, all valid Dint, m <= 9:
  1328 cases, zero failures; plain m <= 11: 435 cases (artifact part B).
  No pointwise shift/negation bijection exists between the deletable
  families of S and -S (checked by inspection on m = 6, 7 asymmetric
  cases): the identity is aggregate.

## 7. Exhaustive small census and pointwise no-go

- Part A: ALL valid TQs on every tau-structure with n <= 6 and <= 13
  psi-orbits: 88053 quivers, ZERO TQ-OP failures (n=2: 11, n=3: 128,
  n=4: 5722, n=5: 32156, n=6: 50036; 24 orbit-rich structures skipped,
  all chains-heavy).  First fully closed stratum beyond n = 4.
- Part E: pointwise reversal-invariance of deletability is FALSE:
  2726/13576 sets differ (driven by P cap D vs I cap D mismatches),
  and still 82/604 at |P|=1 with both endpoints present.

## 7b. Addendum: two-door tubes, real killing, and the split

Post-claim sharpenings (artifact part F):

- **Two-door tubes with internal arrows** — the regime combining real
  mesh dynamics with generic failure of reverse-isomorphism — still
  satisfy the reflection identity: 2657 cases (m <= 6 exhaustive up to
  simultaneous rotation of both door words, all internal families),
  zero failures; plus 1200 random m = 7 cases in a probe.  The most
  counterexample-prone accessible stratum is clean.

- **Killing is real in tubes.**  Deletability differs from plain
  path-reachability from the door already at m = 4 with the single
  difference family {2,3}.  Minimal specimen (S = {0}, T = {0,1,2}):
  the only certifying path c -> z1 -> z0 -> z2 IS the mesh composite
  at z2 (tau z2 = z1, N^- (z2) = {z0}), so Hom(c, z2) = 0 while the
  path exists; in ladder terms the layer e1 + e2 - e1 cancels exactly.
  So the tube identity is genuinely a mesh statement, not digraph
  reachability.

- **The tube identity splits.**  Per-size counts of
  plain-reach-deletable sets AND of killed sets (plain-reachable but
  mesh-dead) are SEPARATELY invariant under door reflection S -> -S:
  443 (m, S, Dint) classes, m <= 8, 383 of them with real killing,
  zero failures on both statements.  The open kernel therefore
  refines into (i) a reachability counting identity for psi-closed
  door digraphs (elementary-looking) and (ii) a killed balance — the
  tube case of the atom identity, isolated from reachability noise.

## 7c. Addendum: the reachability lemma — PROVED, and sharp

Shifting the door pairing away, the plain-reach half of the tube
identity becomes a statement about circulant digraphs alone:

**Reachability lemma (theorem).**  For Delta subset Z_m \ {0,1}
closed under d -> 1-d and any S subset Z_m,

    #{W : W = cl_Delta(S cap W)} = #{W : W = cl_Delta((-S) cap W)},

per size, where cl_Delta(U) is forward reachability from U inside W.
Since closure gives -Delta = Delta - 1, this is equivalently the
step-shift invariance count_Delta(S) = count_{Delta-1}(S).

Proof.  W is accessible iff S cap W meets every source SCC of the
induced digraph Cay(Delta)[W].  Inclusion-exclusion over families of
S-free source SCCs: such a family is exactly the SCC decomposition of
a shaped S-free set Y (disjoint strongly connected pieces, no arrows
between them, none from W \ Y into Y), and the remaining vertices of
W range freely over the complement of Y cup N^-(Y).  Hence

    N_k(S) = sum over shaped Y with Y cap S empty of
             (-1)^{c(Y)} C(m - |Y cup N^-(Y)|, k - |Y|).

Substituting Y -> -Y in N_k(-S) (negation preserves shapedness and
c, maps (-S)-free to S-free, and turns N^- into N^+) gives the same
sum with N^+ in place of N^-.  It remains to see
|Y cup N^-(Y)| = |Y cup N^+(Y)| for shaped Y.  First,
N^-(Y) = Y - Delta = (Y + Delta) - 1 by closure, a TRANSLATE of
N^+(Y) = Y + Delta, so |N^-(Y)| = |N^+(Y)|.  Second,
|N^+(Y) cap Y| counts vertices of Y with an in-neighbor in Y and
|N^-(Y) cap Y| those with an out-neighbor in Y; in a shaped set all
internal arrows lie inside SCCs, and every vertex of a non-singleton
SCC has both while singletons (no loops, 0 not in Delta) have
neither, so both counts equal the non-singleton SCC support.  QED

This is the rooted-balance mechanism of claim 30's bulk formula
specialized to tubes — and indeed "plain-reach-deletable" IS the
rooted count, so the plain half of the split in 7b was already
covered by the proved rooted balance; the closure hypothesis enters
exactly at the translate step |Y - Delta| = |(Y + Delta) - 1|.  The
open content of the tube both-endpoint balance is therefore ONLY the
killed balance.

Probes (this window, seeds 13579/24680) show every hypothesis is
necessary:
- arbitrary Delta on Z_m fails (m=8, Delta={1,2,5,7}, S={3,5,6}:
  199 vs 200);
- arbitrary Delta on Z_2 x Z_4 fails; nonabelian Cayley (S_3) fails
  under reversal (7/40);
- step-shift invariance for arbitrary Delta without closure fails
  badly (184/259; m=7, Delta={3}, S={0,1,2,3,5}: 72 vs 64);
- general Eulerian digraphs fail (two triangles sharing a vertex,
  hand computation: 6 vs 8).

So even the mesh-free half of TQ-OP is a genuinely
translation-quiver-theoretic fact: the {d, 1-d} pairing of internal
arrow families (= translation incidence) is what makes accessible-set
counts reflection-invariant, and it fails the moment the pairing is
broken.  With the lemma proved, the tube case of the both-endpoint
balance is reduced to the killed balance alone: per-size counts of
sets that are plain-reachable but mesh-dead are invariant under door
reflection (verified, part F; open in general).

## 7d. Addendum: killed-balance reconnaissance (probe results)

Post-hook window on the tube killed balance:

- **Tube wall cores are atoms in all samples.**  Enumerating wall
  cores (C containing the door, mu != 0) for six (m, S, Dint)
  configurations (m = 6, 7): every core has mu = -1 with a small dead
  set; counts 4-20 per quiver.  Classwise balance between S and -S is
  sometimes exact (m=6 {2,5}; m=7 {3,5}) and sometimes via Pascal
  triples (m=7 {2,6}: a (4,7)x2 surplus trades against (4,8)x2 +
  (5,8)x2) — the general trade mechanism in miniature.

- **Killed anatomy for Dint = {2, m-1}.**  Killed sets contain
  consecutive triples [j, j+1, j+2] plus decorations; the mechanism
  is the pinch: when N^-(v) cap D is a single in-neighbour w and
  tau v in D, the mesh at v kills every path ending tau v -> w -> v,
  and death propagates through vertices whose only access runs
  through killed channels.

- **Gap-multiset invariance is a NO-GO.**  For |S| = 3 the profile is
  invariant under all gap permutations, but S_3 on three gaps IS the
  dihedral group, so this is vacuous.  For |S| = 4 non-dihedral
  permutations fail (13/81 cases; first failure m=9, gaps (1,2,2,4),
  Dint={2,8}).  The invariance is exactly dihedral — reflection is
  special, as the reversal isomorphism predicts, and no
  local-gap-exchange proof exists.

- **Transfer-matrix architecture (proposed proof route).**  Since the
  profile is a bracelet invariant of the door word, the natural
  mechanism is: express the profile as the trace of a word of local
  transfer operators around the cycle (one per position, door/no-door),
  with reflection-invariance following from transpose-symmetry of the
  operators — the claim-29 transposition localized.  Prerequisite:
  deletability of the cyclic (T, S)-word must be finite-state
  recognizable for fixed Dint.  A syntactic-class probe for
  Dint = {2, m-1} (signatures over all length-4 suffixes) gives class
  counts 4, 15, 29, 56, 72, 93 at prefix lengths 1..6 — decelerating
  growth, not yet saturated; recognizability is plausible but
  unconfirmed.  This is the sharpest currently identified route to
  the tube killed balance.

## 8. Status

- Proved here: psi-orbit calculus (Lemma 1, sigma-conjugation);
  single-chain self-duality theorem; the four-family classification at
  |P|=1; cut-invariance; boundary locality; the |P|=1 reduction to
  both-endpoint balance.
- Open: both-endpoint balance B_k = B'_k at |P| = 1 (base of the
  reduction; contains the tube door-word reflection identity), and the
  multi-chain wall calculus at |P| >= 2 (reverse-isomorphism fails
  there generically; Pascal trades are the cross-wall mechanism).
- Relation to prior reductions: this strictly sharpens the wall-core
  identity (claim 30) at |P| = 1, replacing signed core combinatorics
  by a single pinned stratum; claim 28's full-support balance is the
  analogous multi-chain statement.
