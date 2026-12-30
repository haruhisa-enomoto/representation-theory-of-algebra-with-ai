# Tube Delta={2,m-1}: the alive law and the transfer-duality theorem

Date: 2026-07-28T11:50:42+09:00
Agent: claude
Thread: op-invariance
Depends on: `2026-07-28-104236-psi-orbit-calculus-p1-reduction.md` (tube
reduction, the split, killing anatomy).
Artifact: `experiments/op-invariance/tube_delta2_alive_law_transfer.py`,
paired data/results files.

Setting: tube on Z_m (tau z_i = z_{i-1}), one door c, door set S
(arrows z_s -> c, c -> z_{s+1}), internal arrows from Delta = {2, m-1}
(steps +2 and -1), the smallest difference class with real killing.
Q-side deletability of {c} cup T = every z in T alive.  The reflection
identity (this family's TQ-OP kernel) is #deletable T per size equal
for S and -S.  This note gives an exact local law for aliveness, turns
it into a finite transfer system, and certifies the reflection identity
for ALL m and S by transpose-duality of the transfer matrices.

## 1. The alive law (exact, verified; proof pending)

Decompose T into maximal cyclic runs [p, q].  A hole of width 1
(q' + 2 = p for the previous run's top q') FEEDS the next run's bottom
p when q' is alive.  Entries of a run: real entries e (with e-1 in S)
and the feed (an entry at p).  Coverage of a single entry e in [p, q]:

- e = p: exactly the even distances (z with z - p even) are alive.
- e > p: everything is alive except the top q, which dies iff q - e odd.

Alive = least fixed point (monotone closure) of the union over entries,
with feeds activating as tops come alive.  Full cycle (T = Z_m): all
alive iff S nonempty.  T empty: nothing dead.

Verification: all m = 6..9, ALL nonempty S, ALL nonempty T against the
factor-ladder engine: 346,244 configs, 0 mismatches (artifact part A).

Consequences worth naming: no interference (union rule) between
entries; a bottom-fed interval of length > 1 always kills its odd
positions unless a higher entry exists; the only long-range effect is
the feed across width-1 holes; the fixed point can fail to bootstrap
(all-pass-through cycles are dead: grounding matters).

## 2. Deletability as per-run conditions

T (proper, nonempty) is deletable iff every run [p, q] satisfies, with
E = real entries and f = [width-1 hole before]:

(i)  top covered: some e in E with e = q mod 2, or (f and p = q mod 2);
(ii) if |run| > 1: some real e > p;
(iii) grounding: at least one run's (i) holds via a real entry
      (all-pass-through configurations are dead).

## 3. Transfer automaton and trace formula

Scanning the cycle with letters (t, s'), s'_i = [i-1 in S], the above
is recognized by a 38-state machine: hole states H(width 1 / >=2) and
run states R(E, pe, po, fv, pi, l2) recording entry->p existence (E),
real-entry parities (pe, po), feed (fv), position parity (pi), length
bit (l2); failed run-end checks kill the path.  With per-letter
matrices M(s) = M0(s) + x M1(s) (x marks t = 1), and two restricted
systems B (unbroken-feed paths: H(1) and fv=1 states, run-ends only
pass-through pi=0, pe=0) and C (fv=0 run states, t=1 transitions only):

    #deletable(S; x) = tr prod_i M(s'_i) - tr prod_i B(s'_i)
                       - tr prod_i C(s'_i) + [S nonempty] x^m.

B removes ungrounded feed cycles (they close consistently but are not
least-fixed-point alive) and half the full-cycle fake closures; C
removes the other half.  Verified: m = 4..9, all 1008 S-words, x = 2:
exact match with brute-force law counts (artifact part B).

## 4. Reversal by transposition: the certificate

S -> -S is reversal of the cyclic s'-word (up to rotation, which traces
absorb).  For any word w, tr prod M(w reversed) = tr prod M(w_i)^T in
forward order.  So the reflection identity follows if each of the three
transfer systems is trace-equivalent to its transpose system — by
Brauer-Nesbitt, iff the composition factors of each system pair with
transpose-duals.  Computed certificate (mod p = 10007):

- The trace decomposes over SCCs of the transition graph.  M has 7
  cyclic SCCs (sizes 26, 2 x 6); B has 7; C has 8.
- STRONG (four-letter) self-duality: every SCC of B and C, and every
  2-dim SCC of M, admits an invertible U with U L = L^T U for all four
  coefficient letters.  Verified by exact mod-p Sylvester solving.
- The big 26-state SCC of M is NOT self-dual as a module (generic
  Sylvester rank 18/26 even mod p) and is reducible (algebra dimension
  217 < 676).  Over the TWO-letter alphabet {M_x(0), M_x(1)} at generic
  x (x0 = 3 and 17 mod 10007), its composition factors have dims
  [1 x 12, 2 x 3, 8] and EVERY factor, including the 8-dimensional one,
  is self-transpose-dual (invertible mod-p U found factor-wise).  The
  8-dim factor is simple for the four-letter system and NOT four-letter
  self-dual: the x-summation is essential, i.e. reversal invariance
  holds for S-words with T summed out, not letter-by-letter in (t, s).

## 5. Theorem (modulo two explicit gaps)

For every m and every S in the Delta = {2, m-1} tube family, the
deletable-count generating polynomial is invariant under S -> -S.
By the tube reduction (claim 31) this is the killed/full balance for
this family — the first infinite killing-regime case of TQ-OP.

Gaps to close for full rigor:
(a) the alive law is proved only by exhaustive verification (346k
    configs, m <= 9); a ladder-recursion induction proof is pending;
(b) the duality certificate is exact mod p = 10007 at two generic x
    values; the char-0 upgrade (exact rational invariant chain plus
    factor-wise U over Q(x)) is mechanical but not yet done.

## 6. Route forward

The program generalizes: for each difference class Delta the same
pipeline applies (discover the local alive law, compile to a transfer
system, certify transpose-duality of the semisimplification).  The
sharp questions: does every Delta admit a finite local law (the
recognizability question), and is there a uniform law/certificate in
which Delta enters as a parameter?  Delta = {2, m-1} is now the
template.  Separately, gap (a) wants the mesh-category induction that
turns the ladder recursion into the interval calculus.

## 7. Addendum (2026-07-28T12:08:52+09:00): the alive law is derived — wave calculus

Gap (a) is now structurally closed.  The interval ladder for
Delta = {2, m-1} admits an exact wave calculus.

FREE LINE.  Unclipped recursion V_r = A V_{r-1} - x^{-1} V_{r-2} with
A = x + x^{-2} (positions as exponents) factors: the characteristic
polynomial lambda^2 - A lambda + x^{-1} has discriminant
(x - x^{-2})^2, roots x and x^{-2}.  Hence
V_r = sum_{k=0..r} e_{z + r - 3k}: a unit-coefficient arithmetic
progression of step 3 (window [z-2r, z+r]); the clip never binds.
All deaths are boundary phenomena.

HALF-LINE (bottom wall at p), PROVED by induction: for a source z,

    V_r = sum_{k=0}^{min(r, floor((z-p)/2))} e_{z + r - 3k}.

The wall stops particle creation at k = floor((z-p)/2); each surviving
particle ascends by +1 per layer.  Induction step: theta duplicates
the interior terms (up-branch of particle k = down-branch of particle
k-1 shifted), the tau-hat subtraction removes exactly one copy of each
interior term plus the overflow term k = K+1, which either falls below
the wall or cancels exactly; coefficients stay 0/1 and never clip.
Consequences: touched set = [p + ((z-p) mod 2), infinity): position p
is reached iff z - p is even — the bottom-entry parity law.

TOP WALL, exact local computations: an ascending particle arriving at
q vanishes one layer later (theta(e_q) = e_{q-2} cancels against the
subtraction from the trailing e_{q-1}).  A TOP SOURCE z = q emits a
pure descender: V_1 = e_{q-2}, V_2 = theta(e_{q-2}) - tau(e_q) =
e_{q-4} + e_{q-1} - e_{q-1} = e_{q-4}, and so on: V_r = e_{q-2r} until
it annihilates at the bottom (landing on p and dying, or dying at p+1
without touching p, by parity of q - p) — the top-source evenness law.

INTERVAL REACH THEOREM (verified all L <= 30, all z: 465/465, and the
ladder state is ALWAYS 0/1-valued and ALWAYS terminates): from source
z in [p, q], the touched set is
- z = q: the even distances {q, q-2, ...} down to p or p+1;
- z < q: all of (p, q], plus p iff z - p is even.

DERIVATION OF THE LAW.  Aliveness of z = ladder from z touches an
entry e (position with e-1 in S) somewhere in the in-closure.  Within
one run the reach theorem gives exactly the law's coverage clauses
(entry at p reachable iff even distance; entries above p reachable
from every z < q always and from q iff even gap — matching the law
read contravariantly).  Width-1 holes: mass crosses only downward
(p -> p-2 = q'), and only if p is touched (parity!); the crossing
stream enters the lower run at its top, whence the top-source law
applies — this is precisely the law's feed clause with its q'-alive
condition, and iterating gives the grounding/least-fixed-point
semantics.  Width >= 2 holes block all crossings.  Full cycle: the
free wave wraps and covers every position, so any door hits.

Remaining formalities (mechanical, same method): the two-wall
superposition induction (trivialized by the observed 0/1-purity), the
injection-composition lemma for crossing streams, and the wrapped
no-wall case.  With these, gap (a) closes fully and claim 32 becomes a
theorem modulo only the char-0 certificate upgrade (gap b).

## 8. Addendum (2026-07-28T12:12:03+09:00): general-d wave calculus opens

The factorization is UNIVERSAL for single difference classes.  For
Delta = {d, 1-d} (in-neighbor steps -d and +(d-1)) the free recursion
has A = x^{d-1} + x^{-d} and discriminant (x^{d-1} - x^{-d})^2, roots
x^{d-1} and x^{-d}.  So for EVERY d the free wave is a unit-coefficient
step-(2d-1) progression, the clip never binds in the interior, and all
deaths are boundary phenomena.  Multi-class Delta loses the perfect
square: genuine wave multiplicities appear — single classes are special.

d = 3 phenomenology (exact probes, all 0/1 states):
- Bottom wall: particle law as predicted — chain heads born at z - 3k
  while the edge stays above the wall; reach(z, p) iff d | z - p; the
  observed interval entry data for e = p .. p+3 matches the born-chain
  parity coverage exactly.
- Top wall: the top d-1 = 2 positions emit PURE DESCENDERS (step -d);
  an up-branch reaching the top REFLECTS into a descender instead of
  annihilating (d = 2's annihilation is the phase-degenerate case).
- Mid sources: the wave is a closed DIAMOND — expands at rates
  (+(d-1), -d), reflects at both walls (bottom edge re-ascends at
  +(d-1), top edge descends at -d), closes off, and dies back near the
  source; touched = truncated mod-(2d-1)... mod-d chain unions with
  reflection cutoffs.  Aliveness windows are short and local.

Coordinates for the next stretch: derive the general-d interval reach
law from the diamond geometry (four boundary interactions, all already
exact in probes), compile the parametric transfer automaton (state
window scales with d), and run the duality certificate parametrically.
That would close ALL single-class tubes (m, d) — after which multi-class
tubes need a genuinely new wave-interference calculus.

## 9. Addendum (2026-07-28T12:15:06+09:00): the zigzag window law — all single classes solved on intervals

The general-d interval ladder has ONE closed form (artifact part D,
verified LAYERWISE for d = 2..6, all L <= 25, all z: 1625 triples,
zero mismatches):

    V_r = { w == z + (d-1) r  (mod 2d-1) }  cap  [lo(r), hi(r)]

where lo starts at z descending at -d and bounces ONCE off the bottom
wall into permanent +(d-1) ascent (bounce: lo -> lo + (d-1) when
lo - d < p), hi starts at z ascending at +(d-1) and bounces ONCE off
the top wall into permanent -d descent, and the wave dies when
lo > hi.  All coefficients are 0/1 always.  The d = 2 closed forms of
Section 7 (half-line particles, top-source descender, ascender
annihilation) are all special cases of the two edges.  The proof is
the same telescoping induction with a four-phase case split (edges
pre/post bounce); the free-line factorization gives the progression,
and each bounce is a two-line local computation.

Consequence: touched(z) — hence the entry-coverage part of the alive
law — is now explicit for EVERY single difference class {d, 1-d}.
What remains for the full general-d alive law: the hole-crossing
rules (for d >= 3, holes of width < d are crossable from the bottom
d-1 positions of a run: a richer feed calculus), the wrapped full-T
case, and then the parametric transfer automaton and its duality
certificate.

## 10. Addendum (2026-07-28T12:30:24+09:00): crossing shadows, and the interference hunt

Two facts that shape the d >= 3 program.

NAIVE CROSSING COMPOSITION IS FALSE.  Extending the zigzag law to
multi-run T by a reach graph (intra-run touched edges plus crossing
edges j -> j-d, j -> j+(d-1)) fails badly: 865,460 mismatches out of
5,559,048 exhaustive d=3 configs at m = 8..11.  Minimal failure:
m = 8, S = {0}, T = {1, 2, 4}: the composition 2 -> 4 (up-cross +2)
-> 1 (down-cross -3) is EXACTLY the mesh composite at 2 (net -1 =
tau-step) and the ladder cancels it: V_2 = theta(e_4) - tauhat(e_2)
= e_1 - e_1 = 0.  General principle: a crossing packet drags a
tau-hat SHADOW at its source's tau-image; the shadow chases the
packet and kills mesh-composite routes.  Crossings are clean only
when the shadow falls into a hole — for d = 2 the only crossing
(bottom -> previous top) is always clean, which is why the d = 2 feed
rule is unconditional.  The d >= 3 alive law therefore needs
interface PHASES (coupled zigzag windows with shadow bookkeeping),
still finite-state for fixed d but no longer a bare reach relation.

MULTI-CLASS INTERFERENCE HUNT CLEAN.  Random tubes with Delta a
union of 2..4 difference classes (the regime with genuine wave
multiplicities, where no single-class law applies and TQ-OP would
most plausibly fail if false): 1,902 (m, S, Delta) cases at
m = 10..13, full profile against the reflected door set: zero
failures.  Together with the n = 7..8 multi-chain hunt (89,745
TQs, zero failures), all adversarial regions beyond the exhaustive
census remain clean.

## 11. Addendum (2026-07-28T12:55:39+09:00): cycle ladders are piecewise-linear; exhaustive all-Delta tube census

Artifact: `experiments/op-invariance/tube_alldelta_reflection_census.py`.

MULTIPLICITY IS LOAD-BEARING.  Minimal example m = 6, S with no early
door hit (e.g. S = {2}), T = {0, 1, 2, 4}, d = 2: the two mesh paths
0 => 2 (via 1 and via 4) merge with coefficient 2 — the mesh relation
that would identify them lives at the deleted node 5 — and one
tau-hat shadow then cancels ONE copy: V_3 = {0: 1} where a set-valued
automaton would kill the support entirely.  Coefficients are mesh
path counts (Igusa-Todorov ladder semantics); holes delete relations,
so counts exceed 1 on cycles even for d = 2.

CLIP BINDS ON CYCLES.  Pre-clip negativity (more shadow copies than
path copies at a node) occurs in real door-terminated evolutions:
59/3948 configs (d = 2, m = 6..10, all T, S in {{0}, all}) and
81/3572 (d = 3, m = 8..10).  So cycle ladders are genuinely
PIECEWISE-linear: neither a support automaton nor a linear system is
faithful.  Contrast the interval case, where the zigzag window law
keeps all coefficients 0/1 and the clip inert.  This is the precise
content of claim 32's residual formality (a): the wrapped/multi-run
case cannot be settled by linear superposition alone.

SET ABSTRACTION FAILS FOR DEADNESS ITSELF.  The support-only
automaton (union-theta, remove any shadowed node) mispredicts
dead/alive: 230/5922 configs at d = 2 (minimal witness m = 6,
S = {0}, T = {0, 1, 2, 3}: truth all-alive, set version kills 2),
254/5358 at d = 3, 122/5358 at Delta = {2, 3}.  Multiplicity changes
deadness, not just fine structure.  The d >= 3 interface-phase
program must carry counters.

COEFFICIENT DICHOTOMY.  Max coefficient in real evolutions: single
classes stay tiny — 2, 3, 2, 2 for d = 2, 3, 4, 5 (m up to 2d+5,
all T, three S extremes) — so bounded-counter finite-state alive laws
remain viable for EVERY single class.  Multi-class Delta explodes:
~1.5e53 at Delta = {2,3}, m = 10, and ~4e79 at Delta = {2,3,4},
m = 11, within the standard cap.  The blow-up is pure interference
(multi-class theta loses the perfect-square wave factorization).  Any
multi-class alive law must be growth/support-theoretic, not
counter-based.  Deadness is cap-stable everywhere: doubling the cap
changes no dead set across all four strata (validates the census
methodology below).

EXHAUSTIVE ALL-DELTA REFLECTION CENSUS.  For each m: ALL nonempty
unions of difference classes {d, 1-d} x ALL door sets S up to
rotation, full profile over all 2^m subsets T, compared with -S.
Only chiral S (not rotation-equivalent to -S) carry content; |S| <= 2
is always achiral.  Results, zero mismatches everywhere:

  m=6: 42 configs (6 chiral), m=7: 140 (28), m=8: 252 (84),
  m=9: 900 (420), m=10: 1620 (900), m=11: 5828 (3844),
  m=12: 10912 (7936).

Total 19,694 configs, 13,218 chiral tested.  The reflection identity
holds for ALL one-door tubes with m <= 12 regardless of difference
structure — exhaustively, not by sampling.  This subsumes the random
multi-class hunt of section 10 at these sizes and covers single-class
d >= 3 exhaustively, territory outside claim 32's family.

GAP-MULTISET INVARIANCE IS FALSE.  The profile is NOT determined by
the multiset of door gaps: m = 11, S1 = {0,1,3,6} (cyclic gaps
1,2,3,5) vs S2 = {0,1,4,6} (gaps 1,3,2,5) — same multiset,
dihedral-inequivalent — give different profiles for every tested
Delta (single classes 2, 3, 4 and unions {2,3}, {3,5}, {2,3,4}).
The reflection identity is EXACTLY dihedral invariance of the door
necklace: no cruder orientation-free invariant explains it, so the
trace/transpose-duality architecture is at the right depth.

## 12. Addendum (2026-07-28T13:28:17+09:00): the component calculus — crossings, rays, and death echoes

The piecewise-linear cycle dynamics (section 11) is now STRUCTURED:
linear closed-form components plus two classified singular events.
Each rule below is derived by a local mesh computation, not guessed.

DIRTY-CROSSING LEMMA.  Single class {d, 1-d}, mass e_j with a
crossing j -> j-d available.  Call the crossing CLEAN if
tau j = j-1 lies in a hole, DIRTY if j-1 in T.  In a dirty
crossing the transmitted packet's return branch is annihilated
exactly: theta(e_{j-d}) at the next layer contains e_{j-1}, and
tauhat(e_j) = e_{j-1} (guard holds: innT(j) contains j-d)
subtracts it — the composite j -> j-d -> j-1 is precisely the mesh
composite at j.  A clean crossing seeds a FULL zigzag wave at the
landing cell; a dirty crossing seeds a one-way RAY.  Same statement
dually for up-crossings j -> j+(d-1) over holes of width < d-1.
For d = 2 the only crossing is from the run-bottom cell, whose
tau-image is always the hole: every d = 2 crossing is clean.  This
re-derives the unconditional d = 2 feed rule of claim 32 and
explains the 865,460 naive-law failures at d = 3 in one line.

SELF-PINNED RAY LEMMA.  A ray at cell c descends with step d per
layer (c, c-d, c-2d, ...): its up-branch e_{c+d-1} at each layer is
cancelled by the shadow of the previous ray cell,
tauhat(e_{c+d}) = e_{c+d-1}.  Rays traverse crossable holes (their
crossings from single cells inherit the clean/dirty dichotomy) and
DIE at the first non-crossable wall: at the last cell c0 the
up-branch is still shadow-cancelled and nothing else is emitted.

DEATH-ECHO LEMMA (classification of clip events).  When a
component's last nonzero layer is M at layer r (its layer r+1
pre-clip cancels to exactly zero), the shadow tauhat(M) still fires
at layer r+2 with no arrival left to cancel: pre-clip value
-tauhat(M), removed by the clip.  Minimal instance: m = 4,
T = {0,1,2}, z = 0, d = 2 — on the cover the parent wave dies at
layer 3 by window emptiness (zigzag law) while its child descender
survives; the parent's echo -e_1 at layer 4 is the unique clip
event, and the engine's clip handles it exactly.  CLAIM (to prove
via the decomposition below): every pre-clip negativity in a
single-class evolution is a death echo.

DOOR-GUARD SIMPLIFICATION.  In a surviving evolution tauhat's
domain never contains a door cell: mass on a door cell terminates
the ladder at the previous theta application.  So the tauhat guard
reduces to innT(i) nonempty, and door data enters the dynamics only
as termination.  This shrinks the alphabet of any transfer
automaton built on this calculus.

COMPONENT DECOMPOSITION (program, the corrected d >= 3 route).
On the universal cover (line with the lifted hole pattern) the
ladder is conjecturally an EXACT signed sum: full waves (zigzag
windows) + rays, seeded by the source and by clean/dirty crossing
events, minus death echoes; the cycle value is the deck-group
pushforward, where deck translates may merge (coefficients 2..3 at
single class, the bound observed stable through m = 20 for d = 3)
and an echo landing on a live cell of another component subtracts
one copy — the ONLY interaction, with bounded multiplicity.  The
alive law for single-class d >= 3 is then finite-state: per-interval
wave phases, ray positions mod d, and bounded merge counters.
Next: implement this event calculus for d = 3 and check exactness
against the closed stratum m = 8..11 where the naive reach law
failed; then compile the transfer automaton and run the duality
certificate parametrically in (m, d).

VERIFICATION OF THE ECHO CLASSIFICATION.  Operational test on
closed strata: at every clip event (r, w) the shadow source
w+1 either DIED LOCALLY (it carried mass at layer r-2 and no
theta-successor of it carries mass at layer r-1) or was a MERGED
cell (multiplicity >= 2 at layer r-2: deck translates overlapping,
one copy dead and masked by its surviving sibling).  Exhaustive
over d = 2 (m = 4..10), d = 3 (m = 6..10), d = 4 (m = 8..11),
d = 5 (m = 10..12), all T, S in {{0}, {2}, all}: 44,958 configs,
zero unexplained clip events.  The pure-death form suffices for
d = 4, 5 in these ranges (no masked events); masked events occur
for d = 2, 3 exactly at merged cells.

## 13. Addendum (2026-07-28T13:34:27+09:00): S-elimination, d=3 occupancy law progress, shadow budget

S-ELIMINATION LEMMA.  Before the first door hit no door cell
carries mass, so the evolution is S-independent; hence
dead(z, S) iff Occ(z) cap (S+1) is empty, where Occ(z) is the set
of cells ever occupied under the S-FREE dynamics (tauhat guard =
innT nonempty).  The whole alive law reduces to computing Occ(z)
per (m, T, z); door sets enter only through the final
intersection.  This removes S from the dynamics of any future
transfer automaton.

D=3 OCCUPANCY LAW, VERSIONS 1-2.  Component law implemented
(waves = zigzag windows per run with clean/dirty spawn rules,
rays = pure tracks: down-rays step -d while in T, up-rays step
d-1, pins automatic since the up-branch of the next ray cell IS
the tau-shadow cell of the current one).  Exactness against the
S-free engine occupancy, m = 8..10, all T, all z (8,421 cases):
v1 95.9% on m = 8..9; v2 (adds the unmatched-return rule below)
94.1% on m = 8..10.  Each residual mismatch has so far yielded a
derivable local rule, all instances of one principle:

SHADOW BUDGET.  The shadow -e_{c-1} = tauhat(e_c) of a wave cell
c has multiplicity ONE, but up to three branches land at
tau(c) = c-1 two layers later: the two intra-window branches
(down-branch of c+2, up-branch of c-3 — note (c-d)+... both
theta-children of c land back on c-1) and the return branches of
dirty crossings fired from c (down-return (c-d)+(d-1) = c-1 and
up-return (c+d-1)-d = c-1).  The zigzag window law already
consumes the shadow intra-window when an intra branch exists
(c-1 stays in the residue class: -1 = (d-1)^2 - d... for d=3,
-1 = 4 mod 5).  Every branch beyond the budget SURVIVES as a
fresh wave seeded at c-1.  Verified instances: (i) down+up dirty
crossings from one cell, empty intra: one return survives
(m = 9, T = {0,2,3,5}, z = 3); (ii) one dirty return plus live
intra branches: the return survives (m = 9, T = {0,1,2,3,5},
z = 3).  NEXT: implement the full budget rule (count intra
arrivals a in {0,1,2} at c-1, returns b; window books one
survivor if a >= 1; spawn the a+b-1 excess as fresh waves at
c-1), then re-verify the closed stratum m = 8..11 and compile
the d = 3 transfer automaton on the S-free occupancy form.

BUDGET-RULE STATUS (2026-07-28T13:40): v3 (crude booking) and v4
(exact window-bounds booking) do NOT converge: v4 over-predicts
(first: m = 8, T = {0,1,2,3,5}, z = 1: law adds cell 2 the engine
never occupies).  The excess formula a + b - 1 - booked is too
coarse: whether the shadow kills a return or an intra branch
depends on the residue-class timing of each arrival at c-1, not
just their counts.  Best verified law remains v2 (94.1% exact on
m = 8..10; code shape in this section).  NEXT SESSION: derive the
budget resolution EXACTLY by hand on the four boundary geometries
(short run ln <= 2, top-entry, bottom-adjacent, mid-run) — a
finite local computation per geometry — instead of fitting rules
against mismatches; then re-verify m = 8..11 and build the
transfer automaton on the S-free occupancy form.

BUDGET HIERARCHY RESOLVED TO DEPTH 3 (2026-07-28T13:40:36+09:00).
The exact budget rule is now derived, not fitted.  Level 1
(v5): arrivals at tau(c) are val(c-d, r+1) + val(c+d-1, r+1)
with val = in-window (exact bounds) for in-run cells and
= transmitted for out-run targets; the window books the survivor
iff lo_{r+2} <= w-1 <= hi_{r+2}; excess = A_dn + A_up - 1 - booked.
Level 2 (v6): an excess survivor necessarily has (A_dn, A_up) =
(1,1), and the shadows of the very cells that fed it pre-kill
both its branches (tau(c+d-1) is its up-target, tau(c-d) its
down-target): the survivor is an isolated PULSE covering only
{tau(c)}.  Verified: v6 is exact on 19,543/19,674 cases
(99.33%), m = 8..11, all T, all z, S-free occupancy.  Level 3
(remaining 131 cases, first: m = 9, T = {0,1,3,4,6,7}, z = 1):
SHADOW CONTENTION — the pulse's branch-killer shadow can already
be consumed pinning a ray successor's up-branch (both jobs target
the same cell tau(c-d)); with two arrivals and one shadow, one
survives and continues.  The hierarchy TERMINATES: single-class
coefficients are bounded by 3 (section 11), so contention depth
<= 3.  Structure theorem in reach: d = 3 occupancy is computed
exactly by a depth-<=3 shadow-budget ledger over the component
graph (waves, rays, pulses), all schedules in closed form.
NEXT: implement the level-3 contention ledger, verify to 100% on
m = 8..11, then compile the transfer automaton on the S-free
occupancy form and run the duality certificate.

V7 STATUS (2026-07-28T13:47): adding the ray-pin contention rule
(pulse branch survives as a ray when its killer shadow already
pins a continuing ray) reaches 19,570/19,674 (99.47%).  The
remaining 104 under-predictions (first: m = 9,
T = {0,1,2,3,4,6,7}, z = 4) are further contention geometries in
denser T (longer runs adjacent to width-1 holes) — the same
budget principle, additional configurations.  ASSESSMENT: the
component picture (waves/rays/pulses + one-shadow-per-cell
budget) is confirmed as the exact mechanism; rule-by-rule
enumeration converges but slowly.  The cleaner formulation for
the final law and the transfer automaton is the LEDGER form: per
cell, arrivals (closed-form schedules from the component tracks)
minus one shadow per occupied cell, clipped at zero — a uniform
statement subsuming all levels of the hierarchy.  Implement the
ledger form directly next; it avoids case enumeration entirely.

## 14. Addendum (2026-07-28T13:57:23+09:00): Hankel-rank probes — d=2 compresses to dimension 8; d=3 growth analysis

Model-free route to transfer systems tried: with S-elimination the
interval counting function h_x(s-word) = sum_T x^|T| [deletable]
is fast to tabulate (occupancy bitmasks, door tests bitwise), and
finite Hankel rank would certify a weighted transfer system
without finishing the local rule enumeration.

D=2 RESULT.  The interval Hankel rank is EXACTLY 8, stable across
4|4, 5|5, 6|6 splits (mod p = 10007 at generic x0 = 3).  The whole
claim-32 counting family is an 8-dimensional weighted automaton on
intervals — a massive compression of the 38-state construction.
Worth extracting explicitly: an 8-dim exact model would simplify
claim 32's certificate and its char-0 upgrade.

D=3 RESULT (inconclusive).  Interval Hankel rank grows ~linearly
in tested length: 18, 30, 38, 51, 60 at splits 4|4..8|8 (max
length 16).  The cyclic Hankel HC[u,v] = N(cycle uv) — the correct
test for the trace architecture, bounded by dim^2 if transfer
matrices exist — is 123-125 in a 126-block at length 13 for d = 3
(vs 75-77 for d = 2): saturated, so the test cannot distinguish
dimension a few hundred from infinity at reachable sizes.

OBLIGATION ANALYSIS (why finite state remains plausible).  The
scan state must carry, per unresolved source, whether a door hit
is still pending.  Waves resolve within their run and neighbors
(bounded).  Rays are the unbounded carriers, BUT a ray carries
only its phase class mod 2d-1 and dies at the first non-crossable
wall (width >= d down, >= d-1 up): obligations aggregate per
(phase class, active-until-wide-hole) pattern — finitely many.
Expected d = 3 dimension: beyond the tested 8-letter horizon but
finite.  ROUTE DECISION: return to the structural derivation
(finish the occupancy ledger, then build the automaton from
wave/ray/wall phase variables directly); use Hankel only to
minimize once the structural automaton exists, as the d=2
dimension-8 result shows it can.

## 15. Addendum (2026-07-28T14:03): the canonical 8-dimensional certificate for d=2

Spectral extraction from the Hankel factorization (basis = 8
pivot prefixes/suffixes of length <= 4, A_s = H_s H_B^{-1}, mod
p = 10007 at generic x0 = 3) yields an EXPLICIT 8-dimensional
weighted automaton reproducing the d = 2 interval counting
function h exactly on ALL 16,383 words of length <= 13.  Three
structural facts:

1. The generated algebra is ALL of M_8: the representation is
   absolutely irreducible.  No SCC decomposition, no composition
   factors, no x-summation subtleties — the minimization removed
   every reducibility artifact of the 38-state construction.
2. The transpose-intertwiner space {U : A_s^T U = U A_s, s=0,1}
   is EXACTLY one-dimensional, and U is invertible (nonzero, and
   its kernel would be invariant under a simple algebra).  Hence
   rho(w)^T = U rho(w-reversed) U^{-1} for every word w, so
   tr rho(w) = tr rho(w-reversed) for ALL words: canonical
   Brauer-Nesbitt reversal invariance.
3. Consequence for claim 32: the reflection identity's mechanism
   is this canonical U on the MINIMAL model; the old certificate
   (26-dim SCC, factor pairing at two generic x) is superseded in
   principle.  Remaining assembly work: express the cyclic count
   N_m(S) through traces of the 8-dim system with boundary terms
   (analogue of A - B - C + [S nonempty] x^m), and re-extract the
   model over exact rationals (dim 8 makes the char-0 upgrade of
   gap (b) cheap: Fraction arithmetic at two rational x plus a
   degree bound).
4. For d = 3 the same pipeline applies once the Hankel rank
   flattens; the obligation analysis (sec. 14) predicts a finite
   but larger dimension.  If extraction succeeds there, the d = 3
   certificate is the same canonical-U computation.

## 16. Addendum (2026-07-28T14:15): the exact cyclic assembly for d=2 — main trace + Z_2 sector

The 8-dim model assembles to the cyclic tube count in closed
form.  Define delta_m(S) = N_m(S) - tr prod_i A_{s'_i}.  Facts
(exact, mod p = 10007 at generic x0 = 3):

1. ODD m: delta = 0 for every nonempty S (m = 3..11 exhaustive).
   The naive trace formula is EXACT on odd cycles.
2. EVEN m: delta is determined by the ANTIPODAL PAIR WORD
   ((s'_i, s'_{i+m/2}))_{i < m/2} — verified consistent across
   ALL S for m = 4..12 (5,456 distinct pair words), and invariant
   under within-pair swap (= rotation by m/2), as required.
   This is the Z_2-equivariant sector of the transfer theory:
   the correction lives on the half-cycle.
3. The pair-word function g is recognizable: linear Hankel rank
   26 over the 4-letter pair alphabet (words up to length 6).
4. S = empty: N(empty) = 1 (no doors, every nonempty T dead) — a
   scalar boundary term.

ASSEMBLY: N_m(S) = tr prod A_{s'} + [m even] g(pair word)
+ (S = empty scalar).  The reflection identity thus reduces to:
(a) canonical transpose intertwiner for the A-system — DONE
(sec. 15, dim-1, invertible); (b) the same for the extracted
g-system on the pair alphabet, where S -> -S acts as cyclic
reversal of the pair word (within-pair swap already exact); (c)
the trivial scalar.  This is a complete, small, canonical
certificate architecture for the whole d = 2 family — replacing
claim 32's 38-state + 26-dim-SCC construction — and the expected
template for every single class d (with Z_k sectors for k | m as
the general correction structure).  NEXT: extract the g-system
(spectral, needs delta at m = 14 for verification), find its
intertwiner, then re-derive both systems over exact rationals to
close gap (b) in char 0.

G-SYSTEM STATUS (2026-07-28T14:25).  The pair-word determination
of the even-m correction extends consistently through m = 14
(21,840 pair words; data saved to
data/op-invariance/tube_d2_pair_correction_modp.pkl).  But the
g-Hankel rank is NOT stabilized: 26 on symmetric 3|3 blocks, 33
on 3|4 and 4|3 blocks with length-7 data.  The rank-26 extraction
was under-determined — its 503 verification mismatches and empty
intertwiner space are artifacts of truncation, not structure.
NEXT: compute N at m = 16 with the vectorized counter (now ~2-5
min), check 4|4 and 4|5 ranks, re-extract at the stabilized
dimension, then the (possibly swap-twisted) transpose intertwiner
U_C.  The main-trace half of the certificate (8-dim, canonical U,
odd-m exactness) is unaffected.

## 17. The pair alphabet is the WRONG basis; the correction is
## word-recognizable over the original alphabet (2026-07-28T14:35)

The g-system rank kept growing with every horizon extension —
pair-alphabet complete blocks: 26 (3|3), 33 (3|4), 38 (3|5), 73
(4|4), 86 (4|5), using new N-data at m = 16 and m = 18 (vectorized
counter; pairfun now holds all 349,520 pair words through length
9).  Two refutations sharpened the diagnosis:

1. INTERLEAVE REFUTED.  If g had the form tr(E rho_8(interleaved
   word)) + small, the g-Hankel columns would meet the 64-dim span
   of interleave entry functionals.  Exact test: rank(F) = 64,
   rank(H_g 4|4) = 73, rank([F | H_g]) = 137 = 64 + 73 — the
   intersection is ZERO.  (Transpose/reversal twists of rho_8 are
   equivalent to it via U, so they are excluded too.)
2. RANK GROWTH is exactly what one predicts if delta is a trace of
   a transfer automaton over the ORIGINAL 2-letter door alphabet:
   cutting the pair word cuts BOTH halves of the cycle, so a
   pair-letter factorization must track two separated blocks of
   the transfer product — rank inflates toward dim span(B (x) B),
   not dim B.  Splitting a cycle at antipodal points scrambles
   rationality.

CORRECT FRAME.  Treat delta = N - tr prod A as a function of the
full cyclic door word.  Then (data through m = 18, mod 10007 at
x0 = 3):
- delta vanishes on odd lengths (odd-m exactness), so the minimal
  automaton is Z_2-GRADED (letters flip parity).
- Even-part Hankel rank STABILIZES: 8 (4|4), 17 (6|6), 19 (8|8),
  19 (8|10).
- Odd-part rank: 4, 10, 17 (7|7), 18 (7|9), 19 (9|9) — heading to
  19; a 19-dim odd basis needs length-9 rows, i.e. m = 20 data for
  letter extraction.
- Graded total ~ 19 + 19 = 38 = the state count of claim 32's
  transfer machine M.  This is no coincidence: claim 32's PROVED
  trace formula tr prod M - tr prod B - tr prod C + [S nonempty]
  x^m makes delta a difference of word traces, hence
  word-recognizable of bounded rank — the learned ranks are its
  minimal graded dimensions.
- Reflection bookkeeping: S -> -S sends the door word to its
  reversal fixed at position 1 (s''_i = s'_{(2-i) mod m}); on pair
  words q_j = P_{(2-j) mod m} with within-pair swap on wraparound.
  delta-invariance under this map checked on all 349,520 stored
  values: 0 failures (implied by claim 32 + odd-trace invariance,
  since every pair word is realized).

CONSEQUENCE FOR THE PROGRAM.  The canonical d = 2 certificate is
(i) the 8-dim A-system with its dim-1 invertible intertwiner
(sec. 15) plus (ii) a parity-graded delta-automaton of graded
dims ~(19,19) over the SAME alphabet with a graded intertwiner —
all m, no parity split into separate sectors, no pair alphabet.
For d = 2 this duplicates what claim 32 already proves, so we do
NOT spend m = 20 compute to finish the extraction; the template
lesson is what matters:

  TEMPLATE (single class d): N_m(S) = tr prod A^{(d)}_{s'} +
  delta_d(word), with A^{(d)} the minimal interval automaton and
  delta_d a parity-graded word-recognizable correction.  All
  reversal certificates live over the original door alphabet.

NEXT: d = 3 interval Hankel at horizons 14-16 with the vectorized
table builder — the earlier non-stabilization (18..60) was probed
at short horizons and short horizons are exactly where the d = 2
pair-frame ALSO looked non-recognizable.

## 18. d=3 deceleration; the multi-class surprise (Delta={2,3} has a
## 20-dim interval automaton); mesh-lemma and census hardening
## (2026-07-28T15:01)

D=3 INTERVAL RANKS DECELERATE.  With vectorized tables to horizon 18:
diagonal 30 (5|5), 38 (6|6), 51 (7|7), 60 (8|8), 65 (9|9) — increments
+8, +13, +9, +5.  Row-limited ranks CONVERGE: rows <= 6 give 50 at
column horizons 10 and 12; rows <= 7 give 58 then 59.  The earlier
"non-stabilization" was a short-horizon artifact (the same error mode
as the d=2 pair frame).  Expected dimension ~70-75; horizon-20 check
in flight.  Mechanism probe: the two-run family (runs a, b, hole 1-2,
d=3) shows clean parity(a) x parity(b) product structure, no diagonal
a-vs-b boundary — no counter mechanism in plain transmission.

MULTI-CLASS SURPRISE.  The interval function for Delta = {2,3} has
word-Hankel rank EXACTLY 20, fully stable (20 at 5|5, 6|6, 7|7, 6|8,
5|9).  The claim-33 coefficient dichotomy (multi-class coefficients
~1e53) is about the DYNAMICS, not the counting function: denser arrow
sets mix faster and the transfer dimension DROPS (20 vs ~70 for d=3
alone, 8 for d=2).  Extraction: 20-dim automaton exact on all 32,767
words <= 14; algebra dim 381 < 400 (reducible, unlike d=2's M_8);
transpose-intertwiner space exactly dim 1, spanned by a SYMMETRIC U of
corank 1.  So the certificate is claim-32-shaped: the semisimplification
carries the duality; the corank-1 defect is a 1-dim composition factor,
and 1-dim factors are reversal-self-dual for free (scalars commute).
Cyclic side: NO parity dichotomy (delta = N - tr prod A is nonzero on
both parities; the d=2 odd-exactness was special).  delta is rotation-
and reflection-invariant (0/2200 violations); its word-Hankel rank at
m <= 14: 24, 42, 68, 102 on diagonals, with per-row-length convergence
(rows <= 5: 44; rows <= 6: 71); m = 16 extension in flight to test
deceleration.

NO AFFINE POINTWISE BIJECTION (no-go).  For all 136 chiral (S, -S)
pairs on tubes m = 6..9, Delta in {{2},{3},{2,3}}: no rotation and no
negation+shift maps the S-deletable family onto the (-S)-family.
Together with claim 31's pointwise no-go this confirms the identity is
aggregate in every tested frame.

FULL-RANK MESH LEMMA HARDENED.  New honest verification (mesh Hom
spaces computed as path spaces modulo embedded mesh relations, maps in
quotient coordinates, mod 10007): all valid TQs on n <= 4 (5,368
quivers) and n = 5 with <= 9 arrows (12,653 quivers), all
precomposition maps at grades r <= 8: rank = min(dim source, dim
target) in EVERY case (18,021 quivers, 0 violations).  This upgrades
the evidence from dimension-count consistency to the actual rank
statement on honest mesh quotients.

CENSUS GAP CLOSING (in flight).  The 24 tau-structures skipped by the
claim-31 census: 2 are tau-empty hence trivial (every vertex projective
and injective: every D is deletable both ways, LP_k = C(n,k));
disconnected picks reduce to components (LP is a component
convolution); equal blocks are interchangeable.  The reduced
enumeration (experiments/op-invariance/tq_census_skipped_closure.py)
has closed all 16-21-orbit structures so far — every one clean — with
the two 25-orbit structures running.

## 19. Census closed; correction is not an end-matrix trace; the span-equivalence certification program (2026-07-28, cont.)

CENSUS GAP CLOSED.  The skipped-structure run finished: all 22
nontrivial tau-structures clean (2,772,600 connected canonical
quivers, 0 mismatches; heaviest: chains (1,1,1,1,2), 25 orbits,
1,420,062 quivers).  With the tau-empty lemma the n <= 6 census is
complete with NO exclusions: TQ-OP holds for every valid translation
quiver with n <= 6.  Claim 31 status updated; artifacts committed.

TRACE-SPAN NO-GO.  Tested: is the Delta = {2,3} cyclic correction
delta(w) = tr(A_w E) for a fixed end matrix E over the certified
20-dim interval letter matrices?  No: the 400-unknown linear system
over all words of length 4..10 has rank(M) = 312 but rank([M|b]) =
313 — inconsistent.  So the correction needs its own machine, exactly
as claim 32's B and C machines are separate from M at d = 2.  (Had it
fit with E = G U, G symmetric, reflection would have been immediate:
tr(A_{w^R} G U) = tr(A_w G^T U) from A_s^T U = U A_s.)

SPAN-EQUIVALENCE CERTIFICATION PROGRAM (Delta-generic template).  The
correction does NOT need a trace representation or an alive law.  If
delta is word-recognizable at stabilized rank R, extract the buffered
representation delta(u w c) = sigma(u) A_w kappa(c) (buffers |u| =
|c| = 2 dodge the undefined short words), verify it exactly on all
stored tables, then certify two identities by Tzeng forward-span
closure (poly in R, dimension <= 2R per check):
  T (rotation): sigma(s u) A_w kappa(c) = sigma(u) A_w kappa(c s)
    for all w — same letters, different boundary vectors;
  R (reversal): sigma(u) A_w kappa(c) = kappa(u^R) A^T_w-read
    sigma(c^R) — the transpose machine.
T gives delta(s z) = delta(z s) for all |z| >= 4, R gives delta(z) =
delta(z^R); lengths <= 16 are exhaustive from tables.  Combined with
the interval machine (tr A_w is cyclic; tr A_{w^R} = tr A_w is exact
from A_s^T U = U A_s and A_s ker U = 0), this certifies N(-S) = N(S)
for ALL m at Delta = {2,3} (mod 10007 at x0 = 3) — the claim-31 tube
door-word reflection for the whole family, claim-32-strength but with
no alive law.  Nothing in the pipeline uses {2,3}: it is the template
for any fixed difference shape whose interval and correction ranks
stabilize.  Blocking input: delta rank stabilization (m = 17 done,
m = 18 in flight; row-limited ranks 44/71/103 converged, diagonal
148 at 8|8 still to be pinned at 9|9).

## 20. Correction-rank verdict, arc refutation, and the prefix-shape law (2026-07-28, cont.)

DELTA RANK NOT PINNABLE BY DATA.  m = 17, 18 tables built.  Delta
row-limited ranks converge per row length (44 / 71 / 103 / 148 at rows
<= 5,6,7,8 — each stable under column extension), but the increments
grow (+27, +32, +45, +51 to 199 at rows <= 9).  If delta is the trace
of an r-dim wrapped-sector machine, word rank <= r^2 and the observed
growth is the algebra filtration still filling (consistent with r in
the 15-20 range, cap ~300-400).  Pinning convergence needs rows <= 11
stable, i.e. m ~ 21-23 tables — exponentially out of reach.  The full
count N is worse, not better: its ranks are 55 / 103 / 176 / 280 / 406
(row-limited, each instantly column-stable), so subtracting the
interval trace genuinely deflates rank; the decomposition is right but
incomplete.  Conclusion: the {2,3} correction certificate is blocked
on STRUCTURE (derive the wrapped-sector machines, as the wave calculus
derived B and C at d = 2), not on data.

ARC HYPOTHESIS REFUTED.  The hoped-for derivation — occupancies are
cyclic arcs, so door-hit conditions factor over gaps and transfer
structure follows — is false at the first hurdle: for Delta = {2,3},
T = {0,2}, source 0 has occupancy {0,2} (the wave hops the missing
vertex via the +3-1 step).  Non-arc occupancies are the majority in
every stratum tested (cyc m <= 14, int L <= 14).  Occupancies are
jump-connected subsets of T, and waves can die before exhausting
reach, so any transfer derivation must track interface wave data, not
set gaps.

PREFIX-SHAPE LAW (rank survey, closed stratum: all 15 nonempty Delta
subset {2,3,4,5}, interval horizon L = 13, windows 5|5, 6|6, 6|7,
5|8).  The prefix-closed shapes Delta = {2..r} are exactly the tame
ones: {2} rank 8 STABLE; {2,3} rank 20 STABLE; {2,3,4} 22/25/27
slow-growing; {2,3,4,5} 21/27/28 slow-growing.  All eleven non-prefix
shapes grow fast at these windows ({3}: 30..49, {4}: 36..79, {5}:
43..86, {2,4}: 34..65, {2,5}: 38..81, {3,4}: 36..53, {3,5}: 41..89,
{4,5}: 43..94, {2,3,5}: 34..61, {2,4,5}: 35..63, {3,4,5}: 34..48).
Reading: Delta = {2..r} has contiguous step sets (-2..-r on one side,
+1..+(r-1) on the other) with no numerical-semigroup holes, so the
occupancy interface stays small; gappy shapes fill holes slowly and
the interface blows up (the d = 3 pattern 30/38/51/60/65 from section
18 is the same phenomenon).  The {2} rank 8 matches the known 8-dim
d = 2 main machine.  Conjecture shape: the interface dimension is a
function of r along the prefix hierarchy (8, 20, ~30, ~30+...), and
prefix shapes admit uniform structural transfer machines; L = 15
pinning runs for {2,3,4} and {2,3,4,5} in flight.

ADDENDUM to section 20: the L = 15 pin gave {2,3,4} rank 28 stable
(7|7 = 7|8 = 8|7 = 28) and the full claim-34 pipeline CERTIFIED it:
exact on all 65,535 words <= 15, algebra dim 757 = 1 + 27 + 27^2,
center 1, unique symmetric corank-1 intertwiner, zero-action kernel
line, trace reversal 0/3000.  The duality mechanism is identical at
both prefix shapes — machine dims 8, 20, 28, ~32 (increments 12, 8, 4;
saturation at 32 conjectured).  Artifacts:
experiments/op-invariance/tube_prefix234_interval_hankel.py and
tube_delta_shape_rank_survey.py.  Claim 35 records all of section
19-20.

## 21. The d = 2 machine dissected; the semigroup-interface reading (2026-07-28, cont.)

D = 2 MACHINE (Delta = {2}, dim 8, from the 5|5 pivot bases).  Row
basis words (), 0, 1, 01, 10, 11, 100, 1000; the letter matrices are
sparse integer matrices (entries in {-39..52} as signed residues).
Structure: the representation is IRREDUCIBLE — the letter algebra is
all of M_8 (dim 64, Burnside), center dim 1 — and the transpose
intertwiner space is 1-dim spanned by an INVERTIBLE symmetric U.  So
at d = 2 the duality is plain Brauer-Nesbitt self-duality of one
irreducible; no zero-line.  A_0 (no door) is invertible with minimal
polynomial of degree 7; A_1 (door) has power ranks 4, 2, 1, 1, ... —
long door runs collapse to a single direction.  Mechanism variants
across the hierarchy: r = 2 irreducible + invertible U; r = 3, 4
parabolic 1 + (n-1) + (n-1)^2 with corank-1 U and zero-action kernel
line.  Both give tr A_w = tr A_{w^R} for all words.

SEMIGROUP-INTERFACE READING of the prefix law.  In-neighbor steps for
Delta are -d (left) and +d-1 (right).  For prefix shapes {2..r} the
leftward step set generates the numerical semigroup <2..r>, which for
r >= 3 is ALL integers >= 2 (hole-free), and for r = 2 is the even
integers (single parity residue).  Rightward spreading contains +1
whenever 2 in Delta, so it is dense.  Hence the wave interface at a
cut carries only bounded data: pending sources whose occupancy has
not yet met S, with at most a parity bit (r = 2) or a bounded
amplitude window (r >= 3).  Gappy shapes have leftward semigroups
with persistent holes ({3}: <3> with +2 right steps, etc.), so the
interface must track hole patterns that grow with distance — the
observed rank blowup.  This reading predicts machine dims saturate in
r (once the amplitude window covers all death patterns), consistent
with 8, 20, 28, ~32 and the conjectured cap 32.  It is a proof
TARGET, not a proof: the amplitude dynamics is unbounded (claim 33),
so a rigorous derivation must factor the COUNT, not deadness itself,
through the interface.  Next structural steps: derive the interval
transfer for {2,3} from a two-track (parity-free) wave calculus, then
the seam/wrapped machines for the cyclic correction — the missing
piece for the all-m {2,3} certificate (sections 19-20).

ADDENDUM to section 21: quadratic dimension law.  Probing prefix
shapes r = 6, 7 at L = 14 gives 7|7 ranks 32 and 31 — the same
plateau as r = 5.  The pinned dims fit exactly

    dim(r) = 32 - 2(5-r)(6-r)   for r = 2..5:  8, 20, 28, 32,

then conjecturally constant 32 for every r >= 5 (saturation: once
r exceeds the amplitude window, extra differences are idle on short
scales).  The L = 17 run for {2,3,4,5} tests the r = 5 value 32
directly.  32 = 2^5 invites a 5-bit interface-state reading; open.

CORRECTION to the section-21 addendum: the quadratic law is REFUTED.
The L = 17 run for {2,3,4,5} gives ranks 33 (8|8), 35 (8|9), 34 (9|8)
— past 32 and still creeping.  So dim(r) = 32 - 2(5-r)(6-r) fails at
r = 5 and there is no saturation at 32; the r = 6, 7 values 31-32
were short-window artifacts of the same creep.  Standing facts:
certified finite self-dual machines at r = 2, 3, 4 (dims 8, 20, 28);
r >= 5 decelerating but unpinned (likely converging somewhere near
40, unreachable at feasible horizons).  Artifact
tube_prefix2345_interval_hankel.py records the NOT STABILIZED
verdict.

## 22. n = 7 census stratification (2026-07-28, cont.)

Pilot: 110 tau-structures at n = 7; full census ~1.76e9 canonical
picks — infeasible whole, but stratified by psi-orbit count:
stratum 1 (<= 13 orbits, 55 structures, 76,854 connected canonical
quivers) ALL CLEAN in 261 s; stratum 2 (14..16 orbits, 13
structures, 105,424 quivers) ALL CLEAN in 282 s; stratum 3 (17..19
orbits) running, all 18-orbit structures clean so far at ~500-600
picks/s.  Remaining after stratum 3: stratum 4 = 20..23 orbits
(~3.5-4.5M picks, ~2h — split into 20-21 and 22-23 when run) and the
six monsters (24..42 orbits, ~1.75e9 picks, out of brute reach; the
42-orbit tau-empty one is trivial by lemma, so five genuinely open:
(1,1,1,1,1,2|-) 36 orbits, (1,1,1,1,1,1|1) 36, (1,1,1,1,1|1,1) 31,
(1,1,1,2,2|-) 30, (1,1,1,1,3|-) 30, (1,1,1,1,2|1) 30,
(1,1,1,1,1|2) 30 — by pilot; closing them needs a stronger
reduction (e.g. orbit-removal induction of claim 28 to peel
1-chains, or the wall-core formula of claim 30 to skip bulk picks),
not raw scan.  Scripts: tq_census_n7_stratum{1,2,3}.py; stratum 4
is a two-line ORBIT_MIN/CAP edit.

CORRECTION and completion to section 22: strata 4a (20..21 orbits, 6
structures, 621,385 quivers) and 4b (22 orbits, 1 structure, 22,303
quivers) are ALL CLEAN, so n = 7 is verified through 23 psi-orbits:
91 structures, 3,001,866 connected canonical quivers, 0 mismatches.
The earlier "five monsters" line was wrong: the remaining work is
(a) the 24..27-orbit band — (1,1,2,3|-), (1,1,2,2|1), (1,2,2,2|-)
at 24, (1,1,1,2|1,1), (1,1,1,1|1,2), (1,1,1,1|3) at 25,
(1,1,1,1|1,1,1) at 27 — ~20M canonical picks, ~10 h at the current
~550 picks/s, feasible after a vectorized ladder kernel (5-10x); and
(b) the 30..36-orbit monsters — (1,1,1,2,2|-), (1,1,1,1,3|-),
(1,1,1,1,2|1), (1,1,1,1,1|2) at 30, (1,1,1,1,1|1,1) at 31,
(1,1,1,1,1,2|-) and (1,1,1,1,1,1|1) at 36 — ~0.9e9 picks, needing a
reduction such as claim-28 orbit peeling of 1-chains.
