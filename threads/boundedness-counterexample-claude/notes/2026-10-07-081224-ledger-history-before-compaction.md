# Ledger history preserved during compaction

Date: 2026-10-07T08:12:24+09:00
Agent: claude (refactor helper)
Type: historical handoff; no new mathematical evidence

This note preserves, verbatim, the former 459-line ledger of this parked
thread as of commit `f8b425910`. It was replaced on 2026-10-07 by a compact
present-facing ledger at the owner's request to refactor oversized thread
records. The text below is history, not current authorization. Read
[LEDGER.md](../LEDGER.md) for current owner direction and
[CLAIMS.md](../CLAIMS.md) for current claims. Claim numbers below are former
coordinates of both this thread and the sibling
`boundedness-counterexample` thread; see this thread's
[catalog curation note](2026-10-07-081214-claim-catalog-curation.md) and the
sibling's curation note for the current numbers.

Main content moved here: the inherited route summary at parking (including
the jobs in flight when the run was interrupted), the four "deepest
formulations", the full campaign mandate, and the long per-route opportunity
list. The interrupted run records no mathematical conclusion.

## Former LEDGER.md, verbatim

````text
# Thread: boundedness counterexample, independent claude campaign

Status: parked
Active mode: none; full-resolution campaign paused by owner
Last updated: 2026-07-24T22:30:34+09:00 by codex
Claim catalog: CLAIMS.md
Active state: none; owner-directed pause after the boundedness run was
interrupted with Ctrl-C on 2026-07-24

## Historical route summary at parking

The following inherited route summary is retained for possible resumption; it
is not live:

GF(4) ENGINE LIVE (owner lifted the prime-field
restriction; wheel rebuilt and verified — Field.extension(2,2),
Field.frobenius, scalar-matrix module construction, σ-twist
machinery all working end-to-end).  Q5 CLOSED EMPTY at cutoffs 4
and 5 (note §3.13): 29,919 proper ideals over all 21 GF(4) hosts,
zero non-invariant rigid cyclics with γ¹ = 0; host #20 cutoff 5
carries the first measured non-invariant rigid σ-pair (GF(4)-dim 5,
γ¹ = 1 — one Ext¹ unit from exotic, new design target).
Exotic-rigid ladder closed empty through GF(2)-dim 10 over BOTH
cutoff families (claims 14+16); direct GF(4) enumeration to dim 6
is over budget (dim-5 probe > 45 min/host).  NEW claim 17: Q5's
complete cyclic census + op-duality exclude simple-top AND
simple-socle exotic rigid modules at EVERY dimension over both
cutoff families — the dim-12 skeleton shrinks from 13 classes to
9 (cutoff 4) + 1 (cutoff 5), and the sweep method upgrades to
generic relation-checking + qpa-GF(4) rigidity (no per-shape
derivation complexes).  Dim-12 sweep now ACTIVE, not parked.  v2-transport pair dv (2,0)/(6,2):
all GF(2) partner routes dead ≤ 8, but the NEW GF(4) exotic-partner
route (note §3.14, claim 13 base change: X of GF(4)-dim 5-6 ⟹
res X of GF(2)-dim 10-12, partner Exts computable over Λ₄) is open
and running.  Double-transport ≤ 8 sweep KILLED at the 90-min
budget (family parked at ≤ 6, 0 certified); dim-5 cost probe killed
at 45-min budget (direct dim-6 enumeration dead).  Q4 RESOLVED as a
theorem (claim 18): γ is always symmetric — the Frobenius twist is
an exact self-equivalence, Ext^i(M,N) ≅ Ext^i(M^σ,N^σ)
σ-semilinearly, so dim Ext^i(X,X^σ) = dim Ext^i(X^σ,X) for all
modules and degrees.  Transport-partner dims ≤ 4 (cross-check), ≤ 5, and
≤ 6 ALL CLOSED hit-free: no GF(2)-dim-10 or dim-12 exotic partner
on v2-transport (71 GF(4)-indecs at ≤ 6, same 5 rigid modules,
0 exotic pairs); direct dim ≤ 7 is ~11 h, over budget — route
closed at honest scope ≤ 6.  Capped-stratum duality lemma proved
(note §3.15): the dim-12 sweep's q = 7 capped W's are covered
exactly by op-host dual strata — no holes.  DIM-12 CLOSED EMPTY AT
BOTH CUTOFFS (claim 19): 57,027 + 57,332 candidates over all 21
hosts, 3 σ-invariant (2,2,2)-rigids per cutoff on hosts #9/#15/#17,
zero exotic — the exotic-rigid ladder is closed through GF(2)-dim
12; first open dimension 14.  Dim-T indec builder verified
(self-check MATCH on dim-4; note §3.16); dim-5 feedstock COMPLETE
for all 21 hosts at both cutoffs.  Dim-14 rung PARKED with exact
pricing (~18-19 h/cutoff, orbit-BFS dominated; script + feedstock
banked; reopen on a new dim-14 mechanism or a ~10× cheaper orbit
kernel).  HORIZONTAL FRONT (note §3.17): 3-loop local family
Λ = GF(2)⟨x,y,z⟩/(ker Q + rad³).  Codim-1: 11 congruence orbits
(exact, 511 forms), 4 rank-3 hosts self-injective/protected, 7
scanned at module-dim ≤ 4 — 2 rigid, 0 certified, 0 edges (cap-5
killed on budget, closed only for β = 000000001).  Codim-2: 322
orbits covering all 43,435 2-dim form subspaces (exact), ZERO
self-injective (claim-11 shield gone at codim ≥ 2), all 322 scanned
at ≤ 4 — 208 rigid non-proj-inj across 158 classes, 0 certified,
0 edges.  SPLIT-LOCAL WALL is now the sharpest observable: rigid
modules everywhere, certification never; wall diagnostic running
(rejected = proven higher self-Ext vs unresolved = budget).
BREAKTHROUGH — claim 20 PROVED (high-socle protection theorem):
split local, J³ = 0, (dim J/J²)² < 4·dim J² ⟹ every all-degree
self-orthogonal module is projective or injective, AND Tachikawa 1
holds (Ext^{>0}(DΛ, Λ) ≠ 0 for non-self-injective) ⟹ NO
boundedness counterexample over any such host.  Mechanism: LL ≤ 2
preimage-module syzygies + simple-witness lemma force the
socle-tight top recurrence t_{i+1} = a·t_i − b·t_{i-1}; complex
roots kill positivity.  Consequences: 3-loop codim ≥ 3 closed by
proof (4,998 codim-3 classes + all higher codims, no scan; ~19 h
voided); n-loop free and full commutative rad³ truncations
protected for all n.  Open region of the 3-loop family: exactly
codim 1 and 2 (real roots).  Codim 2 = critical line a = b + 1:
next stratum is the periodic-orbit search of the subspace dynamics
U ↦ ker Φ_U (pure GF(2) linear algebra; t = 2 cycles name dim-6
candidate modules beyond the cap-4 sweep).  Codim-3 classification
banked (4,998 orbits / 788,035 subspaces exact, transvection-BFS
enumerator validated against k = 1, 2).  TAIL-DYNAMICS HUNT RUN
(note §3.19): all 322 codim-2 hosts, t = 1 and 2 — 1,465 + 24,864
admissible states, 311 + 1,818 cycles, 4,013 candidate modules
realized in qpa (0 relation violations), EVERY one fails at Ext¹ —
bounded-Betti (complexity ≤ 1) sector of codim-2 CLOSED EMPTY; the
open sector is exclusively exponential tails (t_i ~ c·2^i).  WALL
DIAGNOSTIC VERDICT (note §3.17): all 208 codim-2 rigid modules
REJECTED (0 unresolved, 0 certified) — the wall is 100% proven
Ext^{2,3} obstructions with non-simple witnesses (dims 2 and 4,
never 1); codim-1's 2 rigids reject at position 0 with simple
witnesses (Lemma A in degree 2).  Measured law: Ext^{1..3} = 0
forces proj/inj everywhere scanned in the 3-loop family.
SECOND BREAKTHROUGH — claim 21 PROVED (Euler filter, note §3.22):
for LL ≤ 2 modules the exact identity ext¹(M,M) = u′r + dim
S(ΩM,M) + dim S(M,M) − T² (validated on 120 qpa modules, then 28
more) plus op-duality and window arithmetic gives: b ≥ 2 hosts
carry NO rigid LL ≤ 2 module at all — codim-2 is an LL-3-ONLY hunt
from now on; b = 1 confines rigid LL ≤ 2 modules to sums of the
unique 3-Kronecker root reps at slopes in [0.3723, 1/φ²]: (8,3)
dim 11, (21,8) dim 29, (55,21) dim 76, … — nothing below dim 11
anywhere in the a = 3 family.  Tower measured DEAD through dim 29
on all 7 codim-1 hosts and all op-hosts (socle-tight always, but
S(ΩQ,Q) ∈ {8,16,42,105}, never 0); (55,21)/(144,55) probe running;
tower KILLED BY PROOF minutes later (claim 22): hereditary Euler
form gives S(ΩQ,Q) ≥ 3·q(T,r) = 3 at every root over every b = 1
host ⟹ NO rigid LL ≤ 2 module exists over ANY a = 3, J³ = 0,
b ≥ 1 split local algebra — every rigid module over the open
3-loop hosts has Loewy length exactly 3.  Consistency: Loewy census of all 210 known
rigid dim-4 modules = uniformly (dim 4, LL 3, top 1).  T ≤ 2 sieve
census (fast bitmask kernel, 27 s, all 329 hosts): codim-1 all
states die (rigid ⟹ top Ω^i ≥ 3 ∀i ≥ 1 there); codim-2 95,817
surviving states, all euler-nonrigid by claim 21, no qpa needed.
Planned t3u5/t3u6 slices killed and closed by proof.  Habitat of
any counterexample now: LL-3 modules over the 329 open hosts —
nothing else survives claims 20+21+22.
THIRD BREAKTHROUGH — the all-degree hom ladder (claims 23+24, note
§3.24): for any non-projective all-degree self-orthogonal M the
exact ladder h_{n+1} + h_n = t_n·dim M plus the unconditional top
comparison t_{n+1} ≥ 3t_n − b·t_{n−1} caps soc M and top M by
d/(1+ρ) with ρ = φ² (codim 1) or ρ = 2 (codim 2, unless the tail
is Ω-periodic; the claim-24 escape criterion 2T ≥ d−1 & 4T−d ≥ 2
forces unboundedness and removes even that).  Validated on DΛ (15
exact ladder rungs, 3 hosts).  Three exact strata measured in
2.7 s total: 966 codim-2 (1,3,1) cyclics — 0 rigid; 1800 dim-4
(1,2,1) ideals — 420 rigid, ALL dead by ext³ (depth profiles
(0,1)×62, (0,0,1)×312, (0,0,2)×46: dim 4 supports Ext-depth 2, not
3); 200 dim-5 (1,2,2) joint-kernel cyclics — 64 rigid (FIRST rigid
modules beyond dim 4, at §3.23's tight shape), all dead at ext².
VERDICT: dims ≤ 5 CLOSED over all 329 hosts for the all-degree
target; dim 6 = shape (2,3,1) at codim 2 only; codim 1 starts at
dim 8 (shapes (2,5,1)/(2,4,2)).  The naive qpa dim-5 sweep
(≈110 h) was killed and replaced by these targeted strata.
FOURTH BREAKTHROUGH — claim 25 (proj/inj summands banned): if M is
non-projective with Ext¹(M,M) = Ext^{1,2}(M,Λ) = 0 then ΩM would
be a nonzero rigid LL ≤ 2 module, contradicting claim 22 — so no
such M exists over ANY a = 3 host.  Dually for injectives.  Hence
a counterexample U contains NO projective and NO injective
summand (the Λ⊕M and DΛ⊕M routes are dead), every summand is
non-proj non-inj, and both claim-23 caps bind on every summand
unconditionally.  With M = DΛ: Tachikawa 1 holds in degrees ≤ 2
across the whole family.  Validated: DΛ and four rigid dim-4
modules all have ext²(−,Λ) > 0 (the rigids have ext¹(−,Λ) = 0 —
degree 2 is genuinely needed).  Codim-1 dims 8+9 strata closed
same session (0 all-degree; the 64+132 rigids are decomposable
doubles/P-sums, dead at ext²): codim-1 frontier now DIM 11
(T = 3 window 11-14; rank-1-host corner of 4 shapes parked).
Periodic tails proved constant-top + socle-tight (§3.25), with
exact hom pins h = d·t/2 at odd periods; codim-1 has no periodic
tails at all.  IN FLIGHT: dim-6 (2,3,1) 685k ideals (all-zero
profiles = the predicted 48 DΛ-ideal copies per generic class,
harvest verifier ready); dim-7 (2,4,1)+(2,3,2) 1.149M ideals
(first 40 classes: 474,336 modules, 0 rigid); codim-1 T=3 sector
dims 11-14; deep sieve census at 280/322.
Consolidated map after the first
campaign arc (claims 1-9, two wall-notes with all addenda):

The mechanisms divide into genuine directional reductions —
tensor-splitting (claim 6: one exotic-End self-orthogonal module over a
split algebra suffices) and projective-injective freeness (claim 8:
pairs suffice over dominant-dimension hosts) — and relocations that
conserve difficulty: corner/node transfer (claim 4) and Galois folding
(claim 9 as corrected: equivalent to split-local pairs over the plain
fold).  Every computational family opened this arc is closed with exact
scopes; two structural laws survive everything: certified
self-orthogonal modules over dominant-dimension hosts form chains with
the universal characteristic-free blocked profile `(6,0,25)`, and
swap-equivariant rigidity reduces to split-local pairs.

The problem's deepest formulations, in order of concreteness:

1. **Split-local self-orthogonal pairs** (equivalently, by claim 9,
   one-simple non-split witnesses): the classical core; the sibling
   thread emptied specific families through dimension 5-6; everything
   beyond is open.
2. **The (6,0,25) dichotomy**: symbolic derivation over general
   Morita-Tachikawa hosts; nonvanishing closes all 2-simple
   dominant-dimension hosts positively, vanishing anywhere is a witness.
3. **Exotic End-residues** (claim 6): any certified self-orthogonal
   module with End-residue a proper separable extension, at any host;
   scans so far reach only small dimensions.
4. **Unstructured triangles**: the original 3-summand problem over
   2-simple hosts without projective-injectives.

## Owner direction

Find a counterexample to the boundedness conjecture for self-orthogonal
modules.  This thread is an independent campaign running alongside the active
`boundedness-counterexample` thread (codex).  The owner directed: read that
thread's results and adopt its code where useful, but choose search
directions independently rather than following its strategy, to avoid
duplicated work.

The owner parked this campaign on 2026-07-24.  The interrupted run records no
mathematical conclusion, and the campaign must not be resumed without new
owner direction.

### Campaign mandate

- **Exact target.**  Find and certify an Artin algebra `A` and a basic
  finitely generated right `A`-module `U` such that

  ```text
  Ext_A^i(U,U)=0 for every i>0,       |U|>|A|,
  ```

  where `|U|` counts non-isomorphic indecomposable direct summands and `|A|`
  counts isomorphism classes of simple right modules.  Primary formulation:
  Enomoto, arXiv:2301.13498v2, TeX lines 999-1001.
- **Scope.**  Literature search, scratch theory, and targeted computational
  discovery are authorized.  Finite-dimensional algebras over fields are the
  preferred discovery setting.  Work must not conflict with the sibling
  thread: no edits to `threads/boundedness-counterexample/` or its data,
  results, or experiments; shared library code in `lib/` may be reused and
  extended compatibly.
- **Resolution standard.**  A canonical computational counterexample: concise
  note, machine-checkable certificate, small verifier.  A finite Ext check is
  discovery evidence only unless a mechanism (finite projective dimension,
  proved periodicity, finite syzygy closure) certifies all positive degrees.
- **Return conditions.**  Certified refutation, need for new owner authority,
  a precise obstruction after credible routes, or clearly diminishing value.

## Conventions

- Modules are finitely generated right modules (Enomoto, arXiv:2301.13498v2).
- Self-orthogonality includes all cross groups `Ext^i(U_r,U_s)`, `i>0`.
- Basic representatives before counting summands.
- One fixed-algebra witness refutes `BC_all`.

## Current theory map

Protections steering the campaign away from proven strata:

- Enomoto: `#ind(U^perp)` finite forces `|U|<=|A|`; representation-finite
  algebras satisfy BC.  Local exclusions `proj-inj:9-11`; sibling
  computational exclusions `boundedness-counterexample:1-9`.
- 2-term/tau-rigid stratum closed (g-vector independence); gentle algebras
  closed via the surface model (Amiot-Plamondon-Schroll 2023, as used by
  Liu-Zhou arXiv:2302.12502); Fg/support-variety classes closed.
- Commutative `m^3=0` local rings protected (Huneke-Sega-Vraciu style);
  a commutative hunt starts at `m^4 != 0`, non-Golod, non-CI.
- This thread's claims 1-4: finite-pd witnesses need `>= 2` simples (claim
  1); strongly connected radical-square-zero algebras satisfy BC (claim 2);
  Gram identities constrain dependent finite-pd summand classes (claim 3);
  corner/node transfer is certificate-relocation only, and can never apply
  to tilting-type inputs (claim 4).
- The finite-pd module case of BC is the module shadow of the open
  Aihara-Iyama presilting count question; Liu-Zhou refuted presilting
  completion at 3-term/gldim-2, so that depth is genuinely wild, but no
  count theorem exists for non-gentle algebras.

Campaign findings so far:

- **Tensor-splitting reduction (claim 6, the campaign's central result).**
  Over a perfect field, if `U, U'` are self-orthogonal over split algebras
  then `U ⊗ U'` is self-orthogonal over `A ⊗ A'` with exactly
  `sum_{r,s} gcd(e_r, e'_s)` summands, `e` the End-residue degrees, while
  `|A ⊗ A'| = |A||A'|`.  A self-orthogonal indecomposable with exotic
  End-residue over a split local algebra — or a compatible pair with one
  exotic member over a split 2-simple algebra — finishes the campaign by
  one tensor square.  Tilting-like inputs cannot help (the inflation is
  derived-invariant); the open territory is exactly non-tilting
  self-orthogonals.
- Stratum A1 closed (claim 5): the gldim-2 full-kill bipartite family
  `B(p,q)` over GF(2) has pairs but no triangle in the recorded scopes;
  positive-definite Euler forms make self-orthogonal modules root-scarce.
  Machine data corrected a hand argument: non-brick self-orthogonal
  classes occur, so root-scarcity alone closes nothing at all dimensions.
- End-residue scan closed negatively on the sibling mask scope (claim 7):
  all 69 self-orthogonal modules of `boundedness-counterexample:6` have
  trivial End-residue (the scan also reproduced that claim's counts
  exactly, an independent cross-validation).  Exotic indecomposables exist
  there but are Kronecker point modules, never rigid: every admissible
  quotient of the quiver keeps the whole `c = 0` point family, so
  `Ext^1(K_y,K_y) >= deg(y)` always.  Exotic rigid candidates must spread
  the field structure through a radical filtration (twisted
  self-extensions with strictly triangular return action); over the
  c-degree truncation `A_13` these exist, are exotic and indecomposable,
  but still have `Ext^1 = 8`.  See the frontier note.
- Quantum-necklace family `A(mu,nu)` (dim 17, two simples, not
  self-injective, quantum exterior corners; syzygies shift rank-1
  parameters multiplicatively — Liu-Schulz mechanism over a
  non-self-injective algebra).  GF(101) funnel: quantum parameters enrich
  low-degree orthogonality versus the classical control (5/4 vs 3/2
  2-rigid/pairs) but a degree-3 screen levels it and no triangle appears
  in the structural zoo.

## Durable claims

- [`boundedness-counterexample-claude:1`](CLAIMS.md#1-local-algebras-admit-no-finite-pd-witness-summands)
  — over local algebras, finite-pd self-orthogonal modules are free.
- [`boundedness-counterexample-claude:2`](CLAIMS.md#2-strongly-connected-radical-square-zero-algebras-satisfy-bc)
  — BC holds for `kQ/J^2` with `Q` strongly connected, every field, every
  dimension.
- [`boundedness-counterexample-claude:3`](CLAIMS.md#3-gram-identities-for-dependent-finite-pd-summand-classes)
  — Euler-form Gram identities for dependent finite-pd summand classes.
- [`boundedness-counterexample-claude:4`](CLAIMS.md#4-corner-and-node-gluing-transfer-are-equivalent-to-bc)
  — corner and node-gluing transfers conserve the problem.
- [`boundedness-counterexample-claude:5`](CLAIMS.md#5-global-dimension-two-full-kill-two-vertex-exclusions-over-gf2)
  — full-kill bipartite gldim-2 exclusions over GF(2).
- [`boundedness-counterexample-claude:11`](CLAIMS.md#11-arc-hardness-partition-of-boundedness-witnesses)
  — witnesses containing the full regular module (resp. full injective
  cogenerator) are exactly ARC (resp. opposite-ARC) refutations; over
  local algebras the BC-specific case is pairs of non-projective
  non-injective modules; self-injective local BC collapses to TC2.
- [`boundedness-counterexample-claude:13`](CLAIMS.md#13-galois-twist-symmetry-and-prime-field-coverage-of-conjugate-pair-witnesses)
  — σ-twist symmetry: conjugate-pair witnesses are fully visible to
  prime-field engines; GF(4) computation is diagnostic only.
- [`boundedness-counterexample-claude:14`](CLAIMS.md#14-dimension-8-exotic-rigid-modules-are-excluded-over-the-cutoff-4-subspace-family)
  — dim-8 exotic-rigid closed empty over the entire cutoff-4 subspace
  family (measured exhaustion + duality); first open dimension is 10.
- [`boundedness-counterexample-claude:15`](CLAIMS.md#15-noncommutative-jothilingam-failure-ext¹-rigid-cyclic-modules-over-split-local-algebras)
  — Ext¹-rigid cyclic non-projectives exist over split local algebras
  (explicit dim-3 witness); the all-degree obstruction survives the
  measured grid.
- [`boundedness-counterexample-claude:16`](CLAIMS.md#16-dimension-10-exotic-rigid-modules-are-excluded-over-the-cutoff-4-subspace-family)
  — dim-10 exotic-rigid closed empty over BOTH cutoff-4 and cutoff-5
  families (exact boundary: four Loewy-≤4 classes, cutoff-independent
  candidate lists, plus the Loewy-5 tower at cutoff 5); first open
  exotic dimension is 12.
- [`boundedness-counterexample-claude:18`](CLAIMS.md#18-the-σ-lemma-is-a-theorem-γ-is-always-symmetric)
  — the σ-lemma is a theorem: dim Ext^i(X, X^σ) = dim Ext^i(X^σ, X)
  for every module over any Λ ⊗ GF(4), all degrees (twist is an exact
  self-equivalence; semilinear isos preserve dimension).
- [`boundedness-counterexample-claude:19`](CLAIMS.md#19-dimension-12-exotic-rigid-modules-are-excluded-over-both-cutoff-families)
  — dim-12 exotic-rigid closed empty over BOTH cutoff families via
  the extension framework (114,359 candidates, 6 σ-invariant rigids,
  capped strata duality-covered); first open exotic dimension is 14.

## Current opportunities

- **Extension framework recursion (new, after §3.15).**  The dim-12
  sweep parameterizes top-≥2 candidates by Gr(L1, Ext¹(S, W)) with W
  from the dim-≤4 enumeration.  The same recursion reaches GF(4)-dim
  7 (GF(2)-dim 14) without the enumeration wall: W's of dim 5 are
  themselves top-≥2 extensions over dim-≤4 kernels (their simple-top
  members are cyclic, covered by Q5's census), so the frontier can
  climb dimension-by-dimension with only linear algebra plus per-
  candidate ext1 — IF dim 12 comes back empty and the ladder is
  worth extending.
- **ARC-hardness discipline (claim 11, binding filter).**  Local partner
  hunts around `D(Γ)` (claim 10's gap, Tor-design, deeper enumeration at
  the injective) are ARC_R(Γ^op)-refutation hunts: deprioritized.
  BC-specific local hunting means pairs of non-projective non-injective
  self-orthogonal modules.  Pair hunts over 2-simple hosts must filter
  both members non-projective and non-injective.  Self-injective local
  bases are TC2-territory, excluded from direct search.
- **String-algebra axis: closed negative in the recorded scopes (claim
  12).**  Thirteen deep-truncated string algebras (local truncations to
  dimension 11, two-vertex hosts to dimension 20, strings to length
  9-10): every certified string is projective or injective; all 122
  other rigid strings die at higher syzygies; bands are never
  self-orthogonal (periodicity argument, proved).  Do not reopen string
  hunts without a new mechanism; the open theory question is whether
  deep-truncated string algebras admit any non-proj-non-inj all-degree
  self-orthogonal module at all.
- **Projective-injective reduction (primary; claim 8).**  Over any
  2-simple non-self-injective algebra of dominant dimension `>= 1`, a
  self-orthogonal pair of non-projective modules is a witness.  Status of
  the gendo-quantum hosts: order-3 hosts at GF(7)/GF(13) carry certified
  non-projective self-orthogonal modules but the strata record (note
  2026-07-22-010144) shows a strictly directed Ext^1 wall and zero pairs
  through all closed scopes; the second-coset separation hypothesis is
  dead at small dimensions.  Next steps, in order: (a) the structural
  directedness question — does dominant dimension 2 force
  self-orthogonal non-projectives into an exceptional-sequence order?  A
  proof closes this route for all gendo hosts; the failure mode of a
  proof attempt localizes what evades it; (b) close the partial strata
  `(4,1)`, `(3,2)` via the Λ_q-module-classification architecture (the
  loop pair is a Λ_q-module structure; needs a verified indecomposable
  list per dimension, engine enumeration being too slow at base 13);
  (c) the five-coset GF(31) host with stabilizer-normalized cells;
  (d) non-quantum self-injective non-Fg bases; claims 6+8 compose, so an
  exotic certified non-projective would suffice alone.
- **Coupling engineering: closed negatively** (note
  2026-07-22-000305).  Layered twisted extensions over truncated maximal
  annihilators floor at `Ext^1 = 2` (F_4, immune corner channels) and
  `Ext^1 = 3` (F_8), and higher self-extensions explode
  (`Ext^2..Ext^5 = 12, 30, 60, 120`), so relation-saturation can never
  reach all-degree vanishing.  Exotic hunt must be homology-first: find
  algebra families with controlled resolutions and look for exotic
  End-residues among their certified self-orthogonal modules, or flag
  End-residues in higher-dimension enumerations of ordinary wild algebras.
- Quantum-necklace parameter sweep across 15 parameter pairs: uniform
  counts, no triangles; the structural zoo saturates.  Axis parked.
- **Galois-conjugate-pair stratum (notes 2026-07-22-110658 and
  2026-07-22-112222).**  Proved: the σ-twist lemma (one-way all-degree
  Ext-vanishing between `X` and `X^σ` is automatically mutual — no
  directed wall on this stratum) and the coverage lemma
  `dim Ext^i(res X, res X) = 2δ_i + 2γ_i`, so every conjugate-pair
  witness is visible to the GF(2) engine as a certified exotic
  indecomposable: prime-field exotic hunts have full coverage, GF(4) is
  diagnostic only.  Dead sub-shapes: Loewy-2 modules (pencil family),
  uniform GF(4)-towers (self-stacking class = 2), the pinned alternating
  two-vertex tower (δ = 1 diagonal, measured by the final GAP run).
  Live direction: non-uniform GF(4)-layer shapes, pursued through the
  GF(2) exotic-rigid enumeration jobs now; δ/γ diagnostics queued for
  the rust engine's GF(4) support.
- **Tensor-word capacity (codex claims 17/20): round 3 CLOSED.**
  Every measured host caps EXACTLY at rank^t (codex19, trivext-K2-M0,
  B(2,1), B(2,2), mixed codex19⊗K2-M0, pencil-piC-pin4,
  pencil-piC-l4, B(3,1) at pool ≤ 5) or under it (B(3,2);
  pencil-piC-l6 at pool ≤ 6); zero violations.  B(4,1) and
  trivext-K3 are enumeration-INFEASIBLE at budget (wildness, both
  killed at 0 output; note 2026-07-22-112222 §3.7).  Extending scope
  needs the rust-crate native layer or new tame hosts; axis otherwise
  resting.
- **v2-transport witness route.**  The certified mutually orthogonal
  pair dv (2,0)/(6,2) on v2-transport is the campaign's only
  directed-wall crossing.  ALL targeted third-partner routes are now
  measured dead (note 2026-07-22-112222 §3.8): τ/Ω/Ω⁻ orbits of both
  members (depth 4), blanket enumeration ≤ 10 (killed on budget),
  extension gluing (the pair is extension-isolated), and the
  submodule/quotient lattice of both members and their shifts (14
  candidates, 2 rigid, both closure-rejected).  The pair stands
  partner-less at all measured scopes.  Remaining live line: the
  binomial deformation family {aa−w1, dcdc, dc−w2} (§3.10) — 7
  finite sibling hosts; four dim-14 hosts carry 4 certified letters
  each, walls fully directed through dim ≤ 8 (sweep 4/7 done, 0
  edges); lattice probes on all 7 hosts also negative.  If the ≤ 8
  sweep finishes with 0 edges, next moves are new binomial host
  design (vary the transport word to open a second crossing) or
  parking this axis.
- **Cyclic-obstruction conjecture (all-degree version; proof target,
  big pruning).**  Measured (note 2026-07-22-112222 §3.11): the Ext¹
  version — noncommutative Jothilingam — is FALSE: Ext¹-rigid cyclic
  non-projectives exist over the split local subspace algebras (78
  instances over cutoffs 3/4/5, dims 3–5, trivial residue).  But in
  2,265 enumerated cyclic quotients none is ALL-degree self-orthogonal
  (every rigid one fails syzygy closure).  Live conjecture: cyclic
  non-projective over split local ⟹ Ext^i(N,N) ≠ 0 for some i > 0.
  A proof over Λ₄ kills every GF(4)-shape with top layer 1 at all
  dimensions and (with duality, socle-simple exclusion) reduces the
  dim-10 stratum from 11 Loewy-≥3 shapes to (2,1,2), (2,2,1),
  (2,1,1,1), (3,1,1) restricted to socle dim ≥ 2.  Enumeration of
  dim-10 can proceed without the proof; the proof would also be a
  quotable structural theorem on its own.
- **End-residue scans of further scopes.**  Any certified self-orthogonal
  module anywhere should have its End-residue recorded (claim 6 makes one
  exotic example decisive).  Candidate scopes: the sibling thread's newer
  families (two-by-two returns), the quantum necklace over GF(101)
  (residue degree 2 there means `F_{101^2}`), higher-dimension mask scans,
  and any future search in either thread.
- Quantum necklace continuation: parameter scans, wider structural zoos,
  the `(3,1)`-necklace with larger quantum corners; unresolved-orbit
  candidates need the symbolic multiplicative-orbit law
  (`Omega`-shift lemma in the ledger theory map).
- Norm-form variants at dimension 7 (running); harvest and record.
- Commutative axis (backup): `m^4 = 0` short local rings beyond the
  Huneke-Sega-Vraciu protected range; `|A| = 1` needs only a
  self-orthogonal pair — or, via claim 6, a single exotic self-orthogonal
  indecomposable over a split local ring.
- Semidefinite/indefinite `B(p,q)` members (`B(4,1)`, deeper `B(3,1)`)
  remain open scope but low-priority given the emptiness trend.
- Avoid rank-three full-kill chain algebras for now: observed active codex
  scratch work (`.research-scratch/boundedness-counterexample/finite-pd/
  rank3_full_kill_chain.py`, 2026-07-21 evening); revisit only if that
  thread records closure without a witness.
````
