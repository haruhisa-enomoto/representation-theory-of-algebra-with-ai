# TQ-OP open problems: superseded historical handoff

Status date: 2026-07-28.  This handoff was superseded by
`OPEN-PROBLEMS-EXACT.md`; use that file for current statements and current
claim citations.  Claim numbers below are historical coordinates from the
pre-curation catalog and are intentionally not compatibility aliases.

## 0. Background definitions

A finite translation quiver Gamma = (vertices, arrows, tau) is a
finite quiver with an injective partial map tau satisfying
translation incidence N^-(x) = N^+(tau x) for every x in dom(tau).
P = vertices outside dom(tau) ("projective").  Valid = no loops, no
multiple arrows.  Gamma^rev = all arrows reversed, translation
tau^{-1}.

Ladder deletability.  Fix D subseteq vertices.  For a non-projective
x in D, define vectors V_r indexed by D: V_0 = e_x, and for r >= 1

    V_r(u) = ( sum over arrows u -> v with v in D of V_{r-1}(v)
               - [guard] V_{r-2}(w) )_+ ,

where the subtraction applies when u = tau(w) for the (unique)
w in D with tau(w) = u, PROVIDED w is non-projective, tau(w) in D,
and N^-(w) cap D != empty; (t)_+ = max(t, 0) entrywise, applied
after both the sum and the subtraction.  Step r = 1 has no
subtraction.  x is GROUNDED in D if some V_r has positive value at a
projective of D.  D is DELETABLE iff every non-projective member is
grounded.  Nonterminating runs count as not grounded (reference cap
6n+12; engines use 600; no cap-boundary effect ever observed).
LP_k(Gamma) = number of deletable k-subsets.

TQ-OP CONJECTURE: LP(Gamma; q) = LP(Gamma^rev; q) for every valid
finite translation quiver.

Reference implementations: `experiments/op-invariance/
ladder_profile_translation_quivers.py` (scalar oracle),
`tq_core_allfail_engine.py::allfail_run` (validated against the
oracle: 709,484 model cells + 76,800 real-quiver checks, 0 bad).

## 1. The proved reduction (claims 36, 37, 38)

Let Z = non-projective vertices (the CORE), w_i = tau z_i,
CW = Z cup tau(Z), S_i = N^-(z_i) = N^+(w_i).  tau splits CW into
chains and cycles (the core SHAPE).  Translation incidence forces the
arrow set to be a union of orbits of psi(u, v) = (tau v, u); the
orbits inside CW x CW are the b-ORBITS, a finite set per shape; a
b-CHOICE picks a subset.  For nonempty T subseteq Z, the REGION R_T =
projectives outside tau(Z) whose S-membership pattern is exactly T.

MODEL: CW plus one region vertex r_T per nonempty T, wired
r_T -> z_i and w_i -> r_T for i in T.  ALL-FAIL STATISTICS: for
D_cw subseteq CW and a source z in D_cw cap Z, run the ladder on
D_cw alone (no region vertices); set e_z = 1 if it grounds inside CW
(hits a deleted chain-foot), and W_z subseteq Z = all core vertices
ever active.  For a DOOR U subseteq Z and occupancy s define

    N_M(U, s) = #{ D_cw : |D_cw| = s, every source z in D_cw cap Z
                   has e_z = 1 or W_z cap U != empty }.

REDUCTION THEOREM (36 + 37): TQ-OP holds for every quiver with a
given core shape iff for every b-choice, every U, every s:
N_M(U, s) = N_{M^rev}(U, s), where M^rev is the reversed model and
the identification is INDEX-PRESERVING (z_i of M corresponds to
w_i = tau z_i of M^rev; doors and W-masks compared position-wise;
see `tq_core_allfail_engine.py::rev_model`).  A failing cell converts
to an explicit counterexample quiver (regions realized by real
projectives; construction as in `tq_core_reduction_theorem.py::
validate_real` and `tq_core_allfail_engine.py::part3`).

CONSOLIDATION (38): decoupling reduces b-choices with no inter-block
orbit to single blocks; chain reflection reduces single chains to
Problem A below; cycle chirality (31/33) frames single cycles as
Problem B.  Hence TQ-OP in full is EQUIVALENT to Problems A + B + C.

## 2. Problem A: chain flip-invariance

### Data (fully elementary)

Integers L >= 3, gap set B subseteq {1, ..., L-2}, positions
{0, ..., L-1}, D subseteq positions.  Arrows (the gap staircases):
for each d in B, down-arrows p -> p-d (all p) and up-arrows
p -> p+d+1 (all p), whenever both endpoints are in {0..L-1}.
tau(p) = p-1 for p >= 1; position 0 is the only projective in CW.

For a source j in D cap {1..L-1}: V_0 = e_j; step r >= 1:

    V_r(p) = ( sum_{d in B} V_{r-1}(p - d) + V_{r-1}(p + d + 1)
               - [p+1 in D, p in D, N^-(p+1) cap D != empty]
                 V_{r-2}(p + 1) )_+

with all terms restricted to D (out-of-D positions contribute 0),
N^-(v) = {v + d : d in B} cup {v - d - 1 : d in B}, no subtraction
at r = 1, truncation last.  e_j(D) = 1 if some V_r(0) > 0 (requires
0 in D); the run dies when V_r = 0; cap 600 = treated as e_j = 0.
W_j(D) = all positions in {1..L-1} ever carrying positive mass
(including j).  For U subseteq {1..L-1}:

    N_{L,B}(U, s) = #{ D : |D| = s, every j in D cap {1..L-1} has
                       e_j(D) = 1 or W_j(D) cap U != empty }.

### Statement

PROVE (or refute) for all L, B, U, s, with rho(j) = L - j:

    N_{L,B}(U, s) = N_{L,B}(rho U, s).

### Known

- Equivalent to TQ-OP for ALL quivers whose core is one tau-chain,
  any size (claim 38; the reflection sigma is an isomorphism
  M^rev -> M sending patterns T -> L-T, so rev-counts are
  flip-counts, and claim 36 needs same-pattern equality).
- True exhaustively for L <= 10, all 2^{L-2} gap sets (claim 37).
- AGGREGATE-ONLY: no bijection induced by any vertex relabeling
  exists; the multiset of W-profiles is not flip-invariant.  Minimal
  witness L = 4, B = {1} (claim 37; note 2026-07-28-192516
  sections 12-14).
- In the minimal witness the two sides' W-antichain multisets differ
  yet balance by ONE application of (f_A - f_B)(1 - f_C) == 0 with
  A = 011, B = 110, C = 101 (core-height bit strings), f_X(U) =
  [X cap U != empty]; C is the shadow of the capped periodic runs
  and A triangle B = C exactly.  Worked in note 2026-07-28-192516
  section 13.
- The dynamics is the INTERVAL sector of the tube machinery: steps
  +d / -(d+1), no wraparound.  For difference sets Delta = {2},
  {2,3}, {2,3,4} the interval counting functions are recognized by
  transfer automata of dims 8, 20, 28 whose letter algebras each
  carry a UNIQUE intertwiner, symmetric, corank 1, giving
  tr A_w = tr A_{w^R} (claims 32, 34, 35).

### Attack routes

(A1) Exchange calculus: derive, from the per-source dynamics, a
rewrite pairing that decomposes N_{L,B}(U, .) - N_{L,B}(rho U, .)
into vanishing products (f_A - f_B) prod (1 - f_C) with
A triangle B subseteq some C.  The minimal cell is fully worked;
the next cells are L = 5 (B = {1}, {1,2}, {1,3}, ...).  This is the
recommended route: success here is the prototype for Problems B, C.
(A2) Transfer duality: build the interval transfer automaton
uniformly in B (state = bounded occupancy window; the prefix-closed
cases have dims 8/20/28) and prove the symmetric corank-1
intertwiner exists for every B; word reversal then gives the
identity.  Claim 35 warns: gappy B have fast-growing rank, so the
uniform structure must be found abstractly, not certified per B.

### Verification recipe

    import sys; sys.path.insert(0, "experiments/op-invariance")
    from tq_core_reduction_theorem import build_model
    from tq_core_allfail_engine import rev_model
    from tq_route_lemmas import door_counts, chain_arrows, flip_perm
    m = build_model((L,), ())      # borbs[d-1] = gap-d staircase
    c = door_counts(m, chain_arrows(m, bmask))   # c[s][U]

Any candidate lemma should be tested on all cells L <= 7 (seconds)
before proof work; L <= 10 tables reproducible in ~30 min.

## 3. Problem B: cycle door-reflection

### Data

Cycle length m, Z = Z/m with tau(i) = i-1 (no CW projectives).
b-orbits are the difference classes {d, 1-d} mod m; a b-choice is a
union Delta of classes.  Doors U subseteq Z/m.  All-fail statistics
as in section 1: e is never 1 (no feet), so

    N_{m,Delta}(U, s) = #{ D subseteq Z/m : |D| = s, every j in D
                           has W_j(D) cap U != empty }.

In tube language (claims 32-35): U is the door set S, D the interior
deleted set, and the identity below is the door-word reflection
identity B_k(S, Delta) = B_k(-S, Delta).

### Statement

PROVE (or refute) for all m, Delta, U, s:

    N_{m,Delta}(U, s) = N_{m,Delta}(-U, s),   -U = {m - u mod m}.

(Equivalent to the model-vs-reversed-model identity by the chirality
framing of claims 31/33; only U not rotation-equivalent to -U carry
content, and |U| <= 2 is always achiral.)

### Known

- True exhaustively for all m <= 12, every nonempty Delta, every
  door set up to rotation: 19,694 configurations (claim 33).
- PROVED for Delta = {2, m-1}, ALL m (claim 32): 38-state transfer
  automaton, deletable-count polynomial as an exact trace formula
  over the cyclic door word, reflection = word reversal, closed by
  transpose-self-duality of the transfer semisimplification
  (Brauer-Nesbitt; certificate exact mod p at two generic points;
  char-0 upgrade pending).
- Interval (main) sectors certified self-dual at Delta = {2,3},
  {2,3,4} (claims 34, 35): unique symmetric corank-1 intertwiner.
- OBSTRUCTION (claim 35, recorded no-gos): the wrapped-sector
  "correction" automata are not structurally derived; correction
  word-rank cannot be pinned from data (row-limited ranks
  44/71/103/148/199 still growing; pinning needs m ~ 21-23 tables,
  exponentially out of reach); the correction is NOT tr(A_w E) over
  the interval machine for any end matrix E; the antipodal pair-word
  frame provably inflates rank; occupancies are not cyclic arcs, so
  no gap-factorization derivation.
- Pipeline: the Tzeng span-equivalence argument (note cited in
  claim 35, section 19) closes the identity once ANY exact finite
  presentation of the correction sector is found.  So the problem
  reduces to: derive the wrapped-sector machines structurally.

### Attack routes

(B1) Derive the wrapped sector: express the cyclic count as interval
count plus boundary terms with an explicit finite presentation
(transfer system with end conditions), then run the Tzeng pipeline.
(B2) Port the exchange calculus from Problem A: wraparound only
changes which W-shadows arise, not the door-hit formalism.
(B3) Extend claim 32's Brauer-Nesbitt scheme to general Delta by
proving the intertwiner structure abstractly (same target as A2).

### Verification recipe

Same imports; `m = build_model((), (m_len,))`; door_counts as above.
m_len <= 9 cells are seconds; the m <= 12 census scripts are cited
in claim 33.

## 4. Problem C: coupled-block identities

### Data

A core shape with at least two blocks and a b-choice containing at
least one inter-block orbit (psi-orbit whose arrows join two
blocks).  Model, statistics, and N_M(U, s) as in section 1.

### Statement

PROVE (or refute) for every such shape and b-choice, all U, s:

    N_M(U, s) = N_{M^rev}(U, s)    (index-preserving).

CONJECTURED MECHANISM (exchange ideal): writing each D's door-hit
function as the monomial g_D(U) = prod over non-exiting sources j of
f_{W_j}(U), with f_X(U) = [X cap U != empty], the difference
sum_{|D|=s} g_D - sum_{|D'|=s} g'_{D'} decomposes as an integer
combination of products (f_A - f_B) . M where M is a monomial in
the f's and (1 - f)'s containing a factor (1 - f_C) with
A triangle B subseteq C — each such product is identically zero as
a function on doors.  Task: derive this decomposition from the
dynamics (or refute the identity at some cell).

### Known

- True in every computed cell: all core-4 shapes with all b-choices
  (claim 37); two-block families inside that range.
- NO bijective mechanism: exhaustion over all vertex relabelings
  refuses every candidate at (2,3)|() b-combos 3 and 5,
  (2,2)|(2,) b-combos 3, 5, 10, (2,3)|(1,) b-combos 3, 7, 9, 13
  (shape notation (chains)|(cycles); b-combo = bitmask over the
  model's borbs list).  Claim 37; note 2026-07-28-192516 section 14.
- Decoupling is closed (claim 38): only genuinely coupled b-choices
  remain.
- The same aggregate phenomenon already appears on single chains
  (Problem A), which is therefore the recommended warm-up: any
  derivation that works for A should be attempted verbatim on the
  minimal coupled cells above.

### Frontier / falsification

Unverified territory where a counterexample must live (claims 37,
38): core >= 5; single cycles m >= 13; single chains L >= 11;
coupled shapes outside core <= 4.  Cheap next strata (pilot first,
split jobs over ~1 h; see docs/COMPUTATIONS.md):

- chains L = 11 (512 gap sets; ~2 h at current engine speed —
  split by gap-set prefix);
- cycles m = 13 (extend claim 33's census);
- two-block coupled families (2, L) and (2 | m-cycle) swept in L, m;
- core-5 all-shapes sweep (needs the lane-vectorized engine with
  block-symmetry reduction; five-2-chain shape alone has 2^20
  b-choices, ~8,700 up to S_5 symmetry).

## 5. Cross-reference

- claim 36: core reduction (Lemma A, model, per-(q,s) identity).
- claim 37: all-fail calculus, door collapse, core <= 4 closed,
  single cycles m <= 12, single chains L <= 10, exchange relations.
- claim 38: decoupling, chain reflection, this three-problem form.
- claims 31-35: psi-orbit calculus, tube machines, duality
  certificates, Hankel no-gos.
- notes: 2026-07-28-192516 (core reduction + mechanisms),
  2026-07-28-202409 (four-lemma route).
- engines: `experiments/op-invariance/tq_core_reduction_theorem.py`,
  `tq_core_allfail_engine.py`, `tq_route_lemmas.py` (all importable;
  main-guarded).
