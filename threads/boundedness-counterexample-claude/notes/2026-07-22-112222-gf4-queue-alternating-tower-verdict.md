# Alternating-tower verdict and the GF(4) experiment queue

Date: 2026-07-22
Agent: claude

## 0. Engine policy change (owner directive, this session)

Original GAP/QPA is retired as a live backend: it is too slow, and
extension-field support (GF(4) etc.) is being added to the rust engine.
Until it lands, all computation is prime-field rust `qpa`; non-prime-field
experiments are QUEUED here (section 3) instead of run.
`docs/COMPUTATIONS.md` was updated accordingly.  One GAP computation ran
BEFORE this directive; its result is recorded in section 1 and is the
last GAP data point of the campaign.

## 1. Alternating two-vertex ω-tower: δ = 1, the dead diagonal case

Host (GF(4) for the measurement; same presentation over GF(2) for the
rust build): quiver `v1 ⇉(a,c) v2`, `b: v2 → v1`; relations
`aba+abc+cbc`, `aba+cba+cbc`, `bab`, `bcb`, all length-4 paths.
dim = 11 (GAP and rust engine agree).  No indecomposable projective is
injective: P1 has dv (3,4), P2 has dv (1,3).

`X` = the 4-layer GF(4)-tower with dv (2,2): `a` acts as identity
shifts, `c` as ω-shifts, `b` glues layer 1 → layer 2.  The two pinning
relations have transversal resultant `t²+t+1`, forcing the slope pair
(ω, ω) discretely; `X^σ` is the (ω², ω²) twist.

Measured (GAP 4.11.1 + QPA, script `conjugate_split.g`, scratchpad,
disposable; run 2026-07-22 before the directive):

```text
X ≅ X^σ : false          dim Hom(X, X)   = 2
dim Hom(X, X^σ) = 0      dim Ext¹(X, X)  = 1
dim Ext¹(X, X^σ) = 0     dim Ext¹(X^σ, X) = 0
```

So in the dichotomy `dim_GF2 Ext¹(M, M) = 2δ + 2γ` (M = res X, engine-
measured Ext¹(M,M) = 2): **δ = 1, γ = 0** — the DIAGONAL case.  The
conjugate pair is fully Hom- and Ext¹-orthogonal both ways, exactly as
the σ-lemma predicts, but X itself still deforms.

What the surviving diagonal class is NOT (hand checks, GF(4) linear
algebra on the relation actions):

- Not a slope tangent: slopes are pinned to a discrete conjugate set.
- Not a tower continuation: a 5th layer via `b` needs `B·A·B' = 0` and
  `B·C·B' = 0` with `B = A = I`, forcing `B' = 0` — the ray is capped.
- Not the b-glue self-stacking `0 → X → E → X → 0` (socle layer 3 → top
  layer 0′ via `b`): the `bab` relation forces the glue map to vanish on
  the image of `ba`, which is all of layer 3 — blocked.

So the 1-dimensional deformation lives in a direction the layer ansatz
does not parameterize (likely a filtered/skip deformation: an `a`- or
`c`-component jumping layers 0 → 3 inside the same dv).  Identifying it
is queued as experiment Q1.

## 2. No coverage is lost by staying prime-field (lemma)

For `M = res_{GF(4)/GF(2)} X` (X exotic, i.e. `X ≇ X^σ`):
`ind res X = X ⊕ X^σ`, so by adjunction, for every degree i

```text
dim_GF2 Ext^i_Λ(M, M) = 2·dim Ext^i(X, X) + 2·dim Ext^i(X, X^σ).
```

Hence `M` is rigid over GF(2) **iff** X is rigid AND the pair is
cross-orthogonal.  Every counterexample reachable through a GF(4)
conjugate pair is therefore ALREADY visible to the GF(2) engine as a
certified exotic indecomposable — the running exotic-rigid hunts have
full coverage.  GF(4) computation adds only DIAGNOSTIC power: when a
candidate fails, it says whether the failure is diagonal (δ, redesign
the shape) or cross (γ, impossible to fix by σ-symmetry — discard).

## 3. Queued GF(4) experiments (run when rust engine gains GF(4))

- **Q1 — diagnose the diagonal class of the alternating tower.**  On
  the host above, compute the extension middle term of the generator of
  Ext¹(X, X) (pushout of `ΩX ↪ P₀(X)` along the cocycle), decompose it,
  and identify which structure map deforms.  The answer tells which
  relation to add/steepen in the next host design.
- **Q2 — non-uniform GF(4)-layer shapes.**  Towers with GF(4)-layer
  dims (1,2,1), (2,1), (1,2) over the pinned two-vertex hosts and over
  2-loop locals with pinning relations; measure Ext¹(X, X) (want 0) and
  the full δᵢ/γᵢ split.  Motivation: uniform towers are structurally
  non-rigid (note 2026-07-22-120000, §3); the top/socle type mismatch
  should obstruct diagonal deformations.
- **Q3 — δ/γ split of every near-miss exotic.**  For each engine-
  certified-exotic-but-non-rigid M from the local and nonmonomial
  hunts, split `M ⊗ GF(4) = X ⊕ X^σ` and compute the per-degree δᵢ, γᵢ.
  Pure-δ failures are design targets; any γ > 0 instance would be a
  counterexample TO the σ-lemma and must be investigated as a bug.
- **Q4 — σ-lemma battery.  RESOLVED (claim 18): proved in full
  generality.**  The twist is restriction along the ring automorphism
  σ, an exact self-equivalence of mod Λ₄ preserving projectives; it
  induces σ-semilinear isomorphisms Ext^i(M, N) ≅ Ext^i(M^σ, N^σ),
  and semilinear isos preserve dimension.  With (M, N) = (X, X^σ) and
  σ² = id this gives dim Ext^i(X, X^σ) = dim Ext^i(X^σ, X) for ALL
  modules, all degrees, no battery needed.  The two measured
  instances (section 1 tower, host-20 σ-pair) are confirmations.
- **Q5 — GF(4) cyclic-rigidity scan with σ-twist filter (targeted
  exotic hunt).**  Rerun the claim-15 cyclic grid over the GF(4)
  subspace algebras: enumerate cyclic quotients N = Λ₄/I, keep those
  with Ext¹(N,N) = 0, I NOT σ-invariant (else N descends and is
  non-exotic — the claim-15 witness has σ-invariant ideal (x+y)Λ,
  which is why it contradicts nothing), AND Ext¹(N,N^σ) = 0.  By the
  claim-13 coverage lemma such an N restricts to an exotic Ext¹-rigid
  GF(2)-module — the object the shape sweeps (claims 14/16) show does
  not exist at GF(2)-dims ≤ 10.  Any hit therefore has GF(2)-dim
  ≥ 12, and its all-degree closure is the direct claim-6 target.

## 3.5. Dim ≤ 6 exotic-rigid stratum: CLOSED empty (measured)

The cutoff-4 local hunt finished all 21 canonical quadratic-subspace
algebras at module-dims ≤ 6
(`data/boundedness-counterexample-claude/exotic-rigid-local-cutoff4-d6.json`):
33-189 indecomposables per algebra, 3-7 exotic (End-residue GF(4))
modules each, 85 exotic in total, and ZERO rigid among them.  This
matches the shape argument exactly: a dim-6 exotic has GF(4)-dim 3, so
its GF(4)-Loewy shape is (1,2)/(2,1) — dead by the Loewy-2 pencil lemma
(§2 of note 2026-07-22-120000) — or uniserial (1,1,1) — dead by the
tower measurements.  First open dim is 8, where the non-uniform shapes
(1,2,1), (2,1,1), (1,1,2) appear; the dim-8 round is running as three
shards.

## 3.6. Dim-8 shape strata: (1,2,1) and (1,1,1,1) CLOSED empty (measured)

Blanket dim-8 enumeration proved infeasible (the fastest host's
enumeration alone exceeded 40 minutes; three 2-hour shards closed zero
algebras and were killed — honest partial scope: nothing).  Replacement:
`gf4-shape-121-ansatz-python-qpa.py` enumerates each GF(4)-Loewy shape
COMPLETELY per host by normalized parameterization; the engine's checked
constructor `module_from_integer_matrices` re-validates every candidate
(a convention probe confirmed word `uv` acts by the matrix product
`U·V`; zero candidates were rejected, so the Python-side linear solve
is exact).

- Shape (1,2,1) (cyclic): the invertible top pencil normalizes to I2
  and the two quadratic relations are linear in (x21, y21); 256
  candidates per host.  All 21 hosts: exactly ONE distinct
  indecomposable each, never Ext1-rigid.  Closed empty in 66 s.
- Shape (1,1,1,1) (uniserial towers, now over the WHOLE family, not
  just the earlier ansatz hosts): slope pencils solve the (0,2)/(1,3)
  components, skips solve the (0,3) component (linear).  All 21 hosts,
  0-5120 candidates each: 46 distinct towers total, never Ext1-rigid.
  The self-stacking law is family-wide.

Shape (1,1,2) CLOSED (full sweep, orbit-reduced): 39,936 candidates
across all 21 hosts, 8 distinct indecomposables, 0 rigid.  Shape
(2,1,1) follows by duality: `op` permutes the 21 canonical classes (it
maps a quadratic subspace to a quadratic subspace and the family
contains all of them up to swap), and `D` carries exotic rigid
(2,1,1)-modules over a host to exotic rigid (1,1,2)-modules over its
opposite.  With the Loewy-2 pencil lemma this closes dim-8
exotic-rigidity over the entire cutoff-4 family — registered as
claim 14.  First open exotic-rigid dimension on this family: 10.

## 3.7. Pencil proj-inj hosts: exact rank^t caps again (measured)

The pencil-piC family (2-simple, arrows a: 1→2, b: 2→1, c: 1→2;
binomials ab+cb and ba+bc; length-kill at 4 or 6; pin4 adds the cubic
aba+abc+cbc) makes P2 projective-injective, so these are claim-8-shaped
hosts.  Tensor-word capacity scan over the complete certified letter
pool at dim ≤ 8:

- pencil-piC-pin4 (host dim 8, rank 2): 3 letters (I15d4, P14d4,
  P16d4).  Max family sizes at word length t = 1, 2, 3: exactly 2, 4, 8
  = rank^t.  Cap met exactly, never exceeded — no witness.
- pencil-piC-l4 (host dim 9, rank 2): 5 letters (I21d5, M42d7, M46d7,
  P18d4, P22d5).  Same exact caps 2/4/8 at t = 1, 2, 3.

That is now five hosts (B(2,1), B(2,2), pin4, l4, plus B(3,2)
under-cap) where the max tensor-word family equals rank^t exactly and
never exceeds it.  The exact-cap law entry in LEDGER current
opportunities gains two data points.

- pencil-piC-l6 (host dim 13): pool cap 8 was infeasible — the pool
  enumeration ran ~2 h without finishing and was killed per search
  discipline.  Shrunk rerun at pool cap 6 closed in seconds: only one
  certified letter (P43d6, projective), families 1/1/1 at t = 1, 2, 3 —
  under-cap, no witness.  Honest scope: letters of dim ≤ 6 only;
  dim 7–8 letters unmeasured on this host.

Data: `data/boundedness-counterexample-claude/tensor-word-scan-pencil-l6.json`
(the combined pencil-pi json was not written — job killed mid-l6; the
pin4/l4 numbers above are from the streamed log).

Round-3 addendum (b31): the original round-3 job (b31/b41/trivext-K3
at pool caps 7/6/–) produced ZERO output in 77 minutes — the b31 pool
enumeration at dim ≤ 7 never finished once — and was killed per
discipline.  Pool caps shrunk to 5 for both b31 and b41.  The b31
rerun closed in ~4 min: host dim 9, rank 2, four certified letters
(I9d2, M1d1, P158d4, P861d5), families exactly 2/4/8 at t = 1, 2, 3 —
the SIXTH exact-rank^t-cap host.  Honest scope: letters of dim ≤ 5.
Data: `tensor-word-scan-round3-b31.json`; trivext-K3 rerun in flight.

b41 verdict: INFEASIBLE at this budget.  B(4,1) is only dim 11, but
its four parallel arrows make the module enumeration explode from
wildness, not size — the pool enumeration produced zero output in
66 min even at cap 5 (vs 4 min for B(3,1) at the same cap) and was
killed.  Host closed as unmeasured; the B(p,q) exact-cap program
retains B(2,1), B(2,2), B(3,1), B(3,2) as its measured members.

trivext-K3 verdict: also INFEASIBLE at this budget — the two-host
rerun (trivext-K3-simple, trivext-K3-point) produced zero output in
53 min (its first stage never completed once) and was killed with
the same signature as b41.  ROUND 3 IS CLOSED: b31 measured (sixth
exact-cap host, pool ≤ 5), b41 and trivext-K3 recorded as
enumeration-infeasible.  The tensor-word capacity program stands at
six exact-cap hosts + two under-cap, zero violations; extending the
scope now requires either the rust-crate native layer for wild-host
enumeration or new tame host designs.

## 3.8. v2-transport: the τ/Ω-orbit of M1 = (2,0) is certification-dead

Targeted probe (`v2-transport-orbit-probe-python-qpa.py`): starting
from the certified pair member M1 (dv (2,0), the k[a]/(a²)-module at
v1), apply d_tr (= τ), tr_d (= τ⁻¹), and first_syzygy to depth 4,
decompose, dedup, then certify every orbit member.  Exact scope: 21
distinct indecomposables reached, dims 2–26.

- Ω(M1) is projective (dv (4,2), dim 6), so **pd M1 = 1**.  M1's
  certification is trivially finite.
- 16 orbit members are ext1-rigid non-proj-inj — but every single one
  fails syzygy-closure certification (a closure member carries
  self-Ext).  0 new certified modules.
- The dv (6,2) module reached at depth 2 has self-Ext¹ — it is NOT the
  certified partner M2 (same dv, different module).

Verdict: the third partner is not τ/Ω-linked to M1 within depth 4 and
dim ≤ 30.  The rigid-but-uncertified wall (rigid everywhere, certified
nowhere) is the same phenomenon the blanket sweeps see: closure
certification, not ext1-rigidity, is the scarce resource on this host.

M2-seeded probe (same ops + cosyzygy, depth 4, dim ≤ 30): M2 = the
unique rigid non-proj-inj (6,2) among the 133 indecs of dim ≤ 8.  Its
orbit reaches 23 new indecomposables; 15 are ext1-rigid and ALL fail
closure; the only certified members are M2 itself and — notably — M1
(2,0), so the pair IS orbit-linked from the M2 side (the edge
re-confirms).  Conclusion: no third partner in either member's
τ/Ω/Ω⁻-orbit to depth 4, dim ≤ 30.

Blanket hunt verdict: the dim ≤ 10 blanket enumeration over the
dim-20 host was KILLED after ~3 h with zero progress output — brute
enumeration does not fit the budget; no third-partner verdict at
≤ 10 from that route (honest partial).

Replacement (`v2-transport-lattice-partner-python-qpa.py`): the pair
is extension-isolated (Ext¹ vanishes in all four directions), so a
third partner cannot be glued from the pair; the targeted remainder
is the submodule/quotient lattice of M1, M2, and their Ω/Ω⁻ shifts —
every submodule inclusion and cokernel, decomposed, certified, and
tested against BOTH members.  VERDICT: NEGATIVE.  Exact scope: 133
indecs of dim ≤ 8 enumerated (31 min); pair edge reconfirmed; lattice
hosts M1 (2 pieces), M2 (14), Ω(M2) and Ω⁻(M2) (10 each), Ω(M1)/
Ω⁻(M1) dim 12 taken by summands only; 14 distinct candidate
indecomposables, 2 rigid ((2,2) and (0,1)) — both closure-REJECTED,
zero new certified.  Every targeted third-partner route on
v2-transport is now dead: orbit (depth 4), blanket (≤ 10, killed on
budget), extension gluing (isolated), lattice (this).  The remaining
live line for a triple is the deformation family (§3.10) or new host
design; the v2-transport pair itself stands as a maximal-known
structure: certified, mutually orthogonal, partner-less at all
measured scopes.

## 3.9. The M42/M46 wall on pencil-piC-l4 is fundamental

Measured Ext profile of the two certified dim-7 non-proj-inj modules
(dv (4,3) and (3,4), both trivial residue) on pencil-piC-l4:

- (4,3) → (3,4): Hom 4, Ext^1..6 = [4, 0, 9, 0, 18, 0] — alternating
  zeros in even degrees, odd-degree dimensions growing.
- (3,4) → (4,3): Hom 6, Ext^1..6 = [1, 1, 1, 1, 1, 1] — constant 1 in
  every degree.

Neither direction vanishes in all positive degrees, so the missing
mutual edge is a genuine homological wall, not a certification
artifact.  These two can never form a claim-8 pair.  The asymmetry
(periodic-growth one way, flat period-1 the other) mirrors the
directed-wall phenomenon seen on other 2-simple hosts; v2-transport
remains the only host where the wall is crossed.

## 3.10. Binomial deformation family around v2-transport (opened)

v2-transport sits inside the exact family {aa−w1, dcdc, dc−w2}, w1 a
v1-cycle of length ≤ 4 (0, cd, acd, cda, acda), w2 the length-3
v2-cycle (0, dac): 10 combos, 2 infinite-dimensional ((0,0) and
(acda,0)), one = v2-transport.  Sweep script
`v2-deformation-family-python-qpa.py` covers the other 7 finite hosts
(dims 10, 10, 14, 14, 14, 14, 20).  Pilot at module-dim ≤ 6: the four
dim-14 hosts each carry FOUR certified modules (two dv (3,1), two
(3,2), all trivial residue) but zero edges so far; acda:dac carries a
certified (2,0) like v2-transport.  Full ≤ 8 sweep queued.

Lattice-partner probe verdict
(`deformation-lattice-partner-python-qpa.py`, all 7 hosts, seed-dim 6,
lattice cap 10): submodule/quotient lattices of every certified letter
and its Ω/Ω⁻ shifts yield 24 new candidate indecomposables per dim-14
host (1 on acda:dac) — every rigid one is closure-REJECTED; zero new
certified letters, zero edges, walls stay directed.  The four dim-14
hosts behave identically (49 indecs at ≤ 6, same letter/candidate
counts) — the a-cycle words acd/cda and the w2 toggle act as
symmetries at this depth.

**≤ 8 sweep verdict (complete, `v2-deformation-family-d8.json`):**

- cd:0 and cd:dac (dim 10): 20 modules, 6 rigid, 0 certified.
- acd:0, acd:dac, cda:0, cda:dac (dim 14): 105 modules, 24 rigid,
  4 certified each (two (3,1), two (3,2)), 0 edges — the directed
  walls persist through dim ≤ 8 on all four hosts.
- **acda:dac (dim 20): 133 modules, 8 rigid, 2 certified — dv (2,0)
  and (6,2) — with an EDGE between them.**  A second certified
  mutually orthogonal pair, with the same dvs as v2-transport's.
  Invariant comparison: dim 20 = 20, indec counts by dim ≤ 4 both
  {1:2, 2:3, 3:6, 4:8}, both 133 indecs at ≤ 8, same pair dvs — the
  two algebras are LIKELY ISOMORPHIC (a unipotent change of
  generators a ↦ a + higher-order correction turns aa − acda into
  aa), not proved.  A seed-dim-8 lattice probe on acda:dac is
  running; if the hosts are isomorphic it will reproduce the
  v2-transport negative, and a divergence would disprove the
  isomorphism.

Family verdict so far: one pair-carrying host up to probable
isomorphism; four symmetric dim-14 hosts locked behind directed
walls; two dim-10 hosts sterile.  No triple anywhere at ≤ 8.

Seed-dim-8 lattice probe on acda:dac: reproduces the v2-transport
negative EXACTLY — 133 indecs (23 min), 2 certified seeds, identical
lattice-host profile (L0: 2 pieces; Ω/Ω⁻(L0) dim 12 over cap; L1: 14
pieces; Ω/Ω⁻(L1) dim 6: 10 pieces each), 14 candidates, the same two
rigid closure-rejects ((2,2) and (0,1)), pair edge reconfirmed, no
third partner.  Behavioral identity at every measured level.  The
deformation family {aa−w1, dcdc, dc−w2} is CLOSED at module dim ≤ 8
with lattice probes on all hosts: no triple, no second independent
pair.  Next transport stratum: the double-transport quiver (loop at
each vertex, both cycles transported) — see §3.12.

## 3.10b. Dim-10 stratum plan (next exotic frontier, exact boundary)

Claim 14 makes 10 the first open exotic-rigid dimension.  A dim-10
exotic candidate is a GF(4)-structure of GF(4)-dim 5; its Loewy shape
is a composition of 5.  Discipline facts fixing the exact case list:

- Over cutoff-4 hosts rad⁴ = 0, so Loewy length ≤ 4: compositions of 5
  into ≤ 4 parts only — (1,1,1,1,1) is impossible there (it lives only
  over cutoff-5 hosts, where it is the straightforward tower
  generalization: slope pencils + skip conditions, length-5 words
  vanish automatically on 5×5 strictly-upper matrices).
- Layer-growth bound: with two arrows, layer i+1 is generated by two
  maps out of layer i, so dim L_{i+1} ≤ 2·dim L_i.  This kills (1,1,3)
  and (1,3,1) outright.
- Loewy-2 shapes die by the pencil lemma (claim 13(c)).
- Dual reduction (op permutes the host family): 4 classes remain over
  cutoff 4: (2,2,1), (2,1,2), (2,1,1,1), (1,2,1,1).
- If the all-degree cyclic obstruction (§3.11) is proved over Λ₄, the
  top-layer-1 class (1,2,1,1) dies and socle-simple modules die by
  duality, cutting the case list further.

Duality precision (applies to claim 14's (2,1,1) step and to any
future dual-coverage argument): D sends radical shape to SOCLE shape
(ascending), not to the reversed radical shape.  The dim-8 case is
still complete: a rad-shape (2,1,1) module cannot be middle-dead (if
the middle layer were socle, the socle series would have length 2 ≠ 3),
so its socle shape is (1,2,1) or (1,1,2) — and both duals land in
measured sweeps.  Future dual-coverage steps must include this
socle-shape case check.

Each class needs its own normalized parameterization (GL₂-orbit
reduction per layer, following the shape-112 pattern).  Progress:

- **(2,1,2) CLOSED EMPTY (measured).**  L2-generation normalizes the
  middle-to-bottom rows to I₂, forcing the top block to rank 1 and the
  slope point to satisfy αc_x+γc_y = 0 = βc_x+δc_y for every relation:
  only hosts 0 and 16 admit a solution (one pencil point each).  Skips
  reduce to 4^6 reps by the shared L0→L1 transvection.  Sweep: 8192
  candidates, 26 distinct indecomposables, 0 rigid
  (`gf4-shape-212-ansatz-d10.json`).  This was the one class that
  survives all-degree cyclic pruning — it is dead by measurement.
- **(2,2,1) CLOSED EMPTY (measured).**  The top block pair (A,B) is
  classified by mechanical Kronecker-orbit computation (union-find over
  GL₂(GF4)² acting as (A,B) ↦ (gAh,gBh) on all 65,536 pairs): 34
  orbits, 27 generation-admissible reps (stacked [A;B] rank 2; sizes
  sum to 65,536 exactly).  Per rep the relation conditions
  αAp+βAq+γBp+δBq = 0 are brute-solved over the 255 nonzero column
  pairs (p,q); skips (s,t) ∈ GF4⁴ are reduced modulo the GF(2)-span of
  both transvection families (hp,hq) and (Am,Bm), one canonical rep
  per coset.  Sweep: 7,878 candidates over all 21 hosts (every host
  populated), 0 constructor rejections, 60 distinct indecomposables,
  0 rigid (`gf4-shape-221-ansatz-d10.json`).
- **(2,1,1,1) and (1,2,1,1) CLOSED EMPTY (measured).**
  Parameterizations: for (2,1,1,1), top data C ∈ {I₂} ∪ P¹ rank-1
  forms, (a,b) ∈ P¹×P¹ filtered by relation components R1 (L0→L2) and
  R2 (L1→L3); skips (S1,s3) ∈ GF4⁶ solve the 6-equation L0→L3 system;
  the relation-free L0→L3 skip S2 is coset-reduced mod u·b and c·m
  shifts.  For (1,2,1,1), R = I₂ by L1-generation, (d_x,d_y) ∈ P³ (85
  reps mod joint scalar), b ∈ P¹; skips (e,w) ∈ GF4⁶ solve 3
  equations; the L0→L3 skip is FULLY absorbed to 0 by the L1→L3
  transvection.  Sweeps: 2,112 + 85 candidates, 0 constructor
  rejections, 50 distinct indecomposables, 0 rigid
  (`gf4-shape-2111-ansatz-d10.json`, `gf4-shape-1211-ansatz-d10.json`).

**DIM-10 STRATUM VERDICT: closed EMPTY over BOTH the cutoff-4 and
cutoff-5 subspace families.**  All four boundary classes (2,2,1),
(2,1,2), (2,1,1,1), (1,2,1,1) are measured empty at cutoff 4
(claim 16) and again at cutoff 5 (the candidate lists are
cutoff-independent; 18,267 candidates, 136 indecomposables, 0 rigid).
The one new cutoff-5 class — the Loewy-5 tower (1,1,1,1,1),
parameterized by consecutive P¹ points with hierarchical skip solving
(t/u/w levels, transvection shifts kept jointly coupled) — is also
empty: 346 candidates, 40 indecomposables, 0 rigid.  Combined with
claim 14 (dim 8), the first open exotic-rigid GF(2)-dimension is 12
(GF(4)-dim 6) over both families.  Data:
`gf4-shape-{212,221,2111,1211}-ansatz-d10-cutoff5.json`,
`gf4-shape-11111-ansatz-d10-cutoff5.json`.

Dim-12 boundary skeleton — REDUCED by claim 17 (Q5's complete cyclic
census + op-duality): simple-top and simple-socle exotic rigid
modules are excluded at EVERY dimension over both cutoff families,
so the original 13-class list loses its four top-1 classes and the
open dim-12 list is nine cutoff-4 classes — Loewy 3: (2,2,2),
(2,3,1), (3,1,2), (3,2,1), (4,1,1); Loewy 4: (2,1,1,2), (2,1,2,1),
(2,2,1,1), (3,1,1,1) — plus the single cutoff-5 Loewy-5 class
(2,1,1,1,1).  Within every class, simple-socle candidates may be
discarded.  Sweep method upgrade now that qpa is GF(4)-native: hand
work shrinks to per-class symmetry reduction of the raw parameter
space; relation checking is generic 6×6 GF(4) matrix arithmetic, and
rigidity/σ-filtering runs through the checked qpa constructor + ext1
(no more per-shape derivation-complex derivations — the dim-10
error surface is gone).

## 3.11. Cyclic-obstruction scan: noncommutative Jothilingam FAILS at Ext¹, survives all-degrees

Motivation: every GF(4)-shape with top Loewy layer 1 is a CYCLIC module
over the split local algebra Λ₄.  If cyclic non-projective modules can
never be all-degree self-orthogonal, all such shapes die at every
dimension and the dim-10 stratum collapses to top-≥2 shapes (2,1,2),
(2,2,1), (2,1,1,1), (3,1,1) (socle-simple candidates die by duality).
Commutatively the Ext¹ version is Jothilingam's theorem (Ext¹(R/I,R/I)
= 0 forces I generated by a regular sequence; Artinian ⟹ I = 0).

Measurement (`cyclic-rigidity-scan-python-qpa.py`): over GF(2), ALL
right ideals of each of the 21 subspace algebras are enumerable
(all_submodules of the regular module, built from the canonical basis
via the checked constructor); each cyclic quotient N = Λ/I is the
cokernel of the inclusion.  Exact scope, cutoffs 3/4/5:

- cutoff 3: 250 proper cyclic quotients, 26 Ext¹-rigid (13 distinct,
  dims 3).
- cutoff 4: 538 quotients, 18 Ext¹-rigid (6 distinct, dims 3–4).
- cutoff 5: 1477 quotients, 34 Ext¹-rigid (10 distinct, dims 3–5).

Verdicts:

1. **Noncommutative Jothilingam is FALSE**: Ext¹-rigid cyclic
   non-projective modules exist over split local f.d. algebras (78
   instances, 29 distinct, all with trivial residue, none injective).
2. **The all-degree version survives**: every rigid cyclic fails
   syzygy-closure certification (a closure member carries self-Ext) —
   zero all-degree self-orthogonal cyclic non-projectives in 2,265
   quotients.  No certified pair, so no cheap |U| = 2 > 1 local
   witness here.
3. The pruning conjecture is REFORMULATED to all-degrees: cyclic
   non-projective over split local ⟹ Ext^i(N,N) ≠ 0 for some i > 0.
   A proof over Λ₄ still collapses the dim-10 stratum; the Ext¹-only
   route is dead.

Data: `data/boundedness-counterexample-claude/cyclic-rigidity-cutoff{3,4,5}.json`.

## 3.12. Double-transport family (opened)

Symmetrizing the v2-transport mechanism: quiver with loops a (v1) and
b (v2), arrows c: v1→v2, d: v2→v1; base relations
{aa, bb, dcdc, cdcd}; transports T1: cd − cbd and T2: dc − dac
toggled independently (`double-transport-family-python-qpa.py`).
Exact boundary: 4 combos; 00, 10, 01 are INFINITE-dimensional (one
transport alone cannot kill the alternating acbd-cycles); only 11
(both transports) is finite, dim 28.  At module dim ≤ 6: 133 indecs,
8 rigid, 0 certified — stingier than v2-transport, whose (2,0) letter
certifies at this depth.  ≤ 8 sweep KILLED at the 90-minute budget
(enumeration produced no output past the host-dim line; the dim-28
host with 4 arrows is past the ≤ 8 enumeration wall).  Honest scope:
family closed at ≤ 6 with 0 certified letters; the dim-8 pair-analog
question stays OPEN-UNMEASURED and the family is parked — v2-transport
remains the only certified-pair host.

## 3.13. GF(4) engine live: Q5 CLOSED empty at both cutoffs (measured)

The rebuilt qpa wheel exposes the full GF(4) surface and every piece
of the σ-machinery verifies end-to-end: `Field.extension(2, 2)`,
`Field.frobenius` (σ(z) = 1+z, σ² = id confirmed), quotient/
enumeration/ext1 over GF(4), and scalar-matrix module construction
via `right_module_over_path_algebra_with_dimensions` — so X^σ is
built by extracting `arrow_matrices` and applying Frobenius
entrywise, then `isomorphic_to` and `ext1` decide invariance and γ.
Smoke witness: a dv-[2] module over GF(4)[x,y]/(x², xy+yx, y²) with
slopes {1, z} has X ≇ X^σ, δ¹ = 2, γ¹ = 0.

**Q5 verdict (gf4-cyclic-sigma-scan-python-qpa.py): CLOSED EMPTY at
both cutoffs.**  All 21 canonical subspace hosts, every proper right
ideal of the regular module of Λ₄, every cyclic quotient tested for
rigidity; rigid ones twisted and split by σ-invariance:

- Cutoff 4: 2,082 proper ideals; 44 rigid quotients, 6 distinct
  (hosts #4, #5, #8, #10, #11, #13, one each) — ALL σ-invariant
  (descended; matches the claim-15 GF(2) picture exactly).  Zero
  non-invariant, zero exotic candidates.
- Cutoff 5: 27,837 proper ideals; 156 rigid quotients, 12 distinct —
  10 σ-invariant, and on host #20 (0111+1001+1110) exactly TWO
  non-invariant rigid cyclics at GF(4)-dim 5 (a σ-pair, GF(2)-dim
  10), both with γ¹ = 1.  Their restrictions have
  dim Ext¹ = 2δ¹+2γ¹ = 2 ≠ 0 — NOT exotic-rigid, independently
  cross-checking claim 16 (a γ¹ = 0 there would have contradicted
  the closed dim-10 stratum).  Zero hits with γ¹ = 0.

Data: gf4-cyclic-sigma-cutoff{4,5}.json.  The cyclic route to an
exotic hit is dead at cutoffs 4 and 5; Q5 is closed.

The host #20 σ-pair is the first measured NON-invariant rigid
object in the campaign — the mechanism claim 13 needs does occur in
nature, one Ext¹ unit away from exotic at degree 1.

**Diagnostic addendum (measured):** N is the dim-5 alternating-slope
Jordan tower — x acts as the full nilpotent shift, y as the shift
with slopes (z, 1+z, z, 1+z); the σ-alternation is visible in the
matrices, and the second distinct rigid quotient is exactly N^σ.
Per-degree profile (Ω-shift, degrees 1..6):
δ = (0, 0, 1, 3, 7, 15), γ = (1, 2, 3, 5, 9, 17).  δ³ = 1 and both
tails double, so N is NOT a viable steepening target for the
all-degree claim-6 goal — killing γ¹ would still leave the growing
δ-tail.  Verdict: existence proof for the non-invariant-rigid
mechanism, not a design seed.  (End(N) has dim 3, residue GF(4)
over Λ₄.)  Q4 side-product: dim Ext^i(N, N^σ) = dim Ext^i(N^σ, N)
verified for i = 1..6 (1, 2, 3, 5, 9, 17 both directions) — second
confirmed σ-lemma instance.

## 3.14. GF(4)-native frontier fronts (opened)

- **Dim ≤ 4 cross-check sweep CLOSED** (gf4-exotic-frontier-scan-
  python-qpa.py, cutoff 4): all 21 hosts at GF(4)-dim ≤ 4 (=
  GF(2)-dim ≤ 8), 802 indecs total, exactly 6 rigid non-proj-inj
  (hosts #4, #5, #8, #10, #11, #13 — one each, ALL σ-invariant),
  zero exotic pairs, zero γ¹ = 0.  Claim 14 (dim-8 exotic-rigid
  empty) confirmed by full GF(4) enumeration — an independent method
  from the hand ansatz.  The 6 rigid-carrying hosts coincide with
  the σ-invariant-rigid-cyclic hosts of Q5.  Data:
  gf4-frontier-d4-cutoff4.json.  Cutoff-5 companion sweep CLOSED
  with the identical picture (all 21 hosts, 6 σ-invariant rigids on
  hosts #4/#5/#8/#10/#11/#13, zero exotic pairs, zero γ¹ = 0;
  gf4-frontier-d4-cutoff5.json) — the claim-14 cross-check holds
  over BOTH cutoff families by full GF(4) enumeration.
- **Full-enumeration cost wall (measured)**: host #0 at GF(4)-dim
  ≤ 4 takes 92 s; the GF(4)-dim ≤ 5 probe was KILLED at its 45-min
  budget with no output — the per-length growth factor is ≥ 30×.
  Direct enumeration to GF(4)-dim 6 is dead; the dim-12 stratum
  goes through the extension framework instead (§3.15).
- **Exotic third partner for the v2-transport pair**
  (gf4-transport-exotic-partner-python-qpa.py): the partner-less
  verdict only measured GF(2)-modules of dim ≤ 8.  By claim 13 an
  indecomposable X over (v2-transport)₄ with X ≇ X^σ restricts to a
  GF(2)-indec of dim 2·dim X, and Ext_Λ(res X, Mj) ≅
  Ext_{Λ₄}(X, Mj ⊗ GF(4)) — so GF(4)-dims 5, 6 reach GF(2)-dims
  10, 12, NEW territory for the third-partner question.  Full hit
  ⟹ U = M1 ⊕ M2 ⊕ res X, |U| = 3 > 2 = |A| — counterexample
  without a local host.  Dim ≤ 4 pilot CLOSED hit-free: 21
  GF(4)-indecs on (v2-transport)₄, 5 rigid, 0 exotic pairs — all
  rigid modules σ-invariant, exactly matching the GF(2) ≤ 8
  partner-less verdict (cross-check passes;
  gf4-transport-partner-d4.json).  The GF(2) pair is cached
  (v2-transport-pair-cache.json; M1 = [2,0] a-shift, M2 = [6,2]),
  and this host enumerates ~12× faster than the local hosts (7 s at
  ≤ 4).  Dim ≤ 5 CLOSED clean (NEW territory, GF(2)-dim-10
  partners): 33 GF(4)-indecs of dim ≤ 5, the same 5 rigid modules,
  0 exotic pairs, 0 full Ext¹ hits [98.6 s] — NO GF(2)-dim-10
  exotic partner exists on v2-transport
  (gf4-transport-partner-d5.json).  Dim ≤ 6 CLOSED clean too: 71
  GF(4)-indecs of dim ≤ 6, still the same 5 rigid modules, 0 exotic
  pairs, 0 full Ext¹ hits [2,024 s] — NO GF(2)-dim-12 exotic
  partner either (gf4-transport-partner-d6.json).  Cost ladder
  7.3 s → 98.6 s → 2,023.6 s (~14×/20× per length): direct dim ≤ 7
  is ~11 h, over budget.  The transport-partner route is closed at
  honest scope GF(4)-dim ≤ 6 (GF(2)-dim ≤ 12); the only route past
  it is an extension-framework analogue on the 2-vertex host
  (2-simple tops S₁^a ⊕ S₂^b make the linear algebra blockier —
  parked as an opportunity, not opened).

## 3.15. Dim-12 extension framework (uniform, no shape case analysis)

Claim 17 (top ≥ 2) makes the whole dim-12 frontier reachable through
one uniform construction
(`gf4-dim12-extension-sweep-python-qpa.py`): every candidate X of
GF(4)-dim 6 is an extension 0 → W → X → S^{L1} → 0 with W = X·rad of
dim m = 6 − L1 ≤ 4, and W ranges over ALL iso classes of dim-m
modules — direct sums of the enumerated indecomposables of dim ≤ 4
(the 92 s/host enumeration, already closed).  In block form the top
rows of the arrow matrices are cocycle blocks (C_x, C_y), and every
defining relation (quadrics AND cutoff words) constrains them
LINEARLY and row-wise identically: word w acts as
M_{g₁}·M_{g₂}···M_{g_k} (convention verified against the engine's
checked constructor, which returns None on violation — measured on
xy- vs yx-killed test hosts), and the top block of w is
C_{first(w)}·W_{rest(w)}.  So valid row pairs form a linear space
V_sol ⊆ GF(4)^{2m} (the cocycles Z¹), solvable per (host, W) by
small Gaussian elimination.  Changing the lift of a top vector by
w ∈ W shifts its row by (w·W_x | w·W_y) — the coboundary space
B ⊆ V_sol — and a row inside B splits off a simple summand, so the
TRUE parameter space is Gr(L1, V_sol/B) = Gr(L1, Ext¹(S, W)) modulo
the top GL_{L1}, enumerated canonically by reduced row-echelon
forms.  (First dry run forgot the B-quotient and hit 93,093
subspaces per dim-4 W; with it, Ext¹-dims are 2-4 and per-W counts
drop to ≤ 357 — a ~300× exact reduction.)  No over/under-counting,
no bespoke Kronecker classifications, no per-shape derivation
complexes (the dim-10 error surface is gone).
Top-exactness (C-rows span top(W) mod W·rad) is a rank filter;
cutoff-impossible shapes die inside the linear system automatically
(e.g. uniserial-4 W over cutoff 4 forces C-rows into W·rad,
failing top-exactness — verified in design).  Semisimple W is
skipped (Loewy-2 is pencil-dead, claim 13(c)).  Survivors get qpa
ext1, indecomposability, and the claim-13 σ-filter; a γ¹ = 0 hit
goes to all-degree certification (claim 6).  Dry-run volume
measurement running.

**VERDICT — cutoff-4 dim-12 stratum CLOSED EMPTY (measured).**  All
21 hosts, 57,027 candidates total, 0 constructor rejects.  Exactly
3 Ext¹-rigid indecomposables in the whole stratum — hosts #9
(0010+1001+1011, W a dim-4 indec), #15 (0111+1011+1100), #17
(0101+1011+1110) — every one of shape (2,2,2) and σ-INVARIANT: zero
exotic modules, so no γ¹ even needed.  Measured shape distribution
(candidates): (2,2,2) 26,506; (2,2,1,1) 14,612; (2,3,1) 6,031;
(3,2,1) 3,492; (2,1,2,1) 3,360; (2,1,1,2) 2,688; (3,1,1,1) 170;
(3,1,2) 168; and (4,1,1) ZERO — that class admits no top-exact
cocycle at all, killed inside the linear system as designed.  Two
capped W's (hosts #1, #14, both q = 7) are covered exactly by the
duality lemma below.  Data: gf4-dim12-extension-cutoff4-{a,b}.json.
Together with claim 13 coverage this says: NO exotic Ext¹-rigid
module of GF(2)-dim 12 exists over the cutoff-4 family.  The
CUTOFF-5 companion CLOSED IDENTICALLY: all 21 hosts, 57,332
candidates, 0 constructor rejects, 3 rigid indecomposables on the
SAME hosts #9/#15/#17 with the same (2,2,2) shape, all σ-invariant,
the same two q = 7 capped strata duality-covered.  Zero exotic at
BOTH cutoffs — claim 19.  The exotic-rigid ladder now stands closed
through GF(2)-dim 12 over both families; first open dimension 14.

**Capped-stratum duality coverage (lemma, proved).**  The live runs
cap a handful of (host, W) strata at est = [7 choose 2]₄ =
1,490,853 > 200,000 (pattern: W ≅ S² ⊕ V, V a dim-2 indec).  These
are NOT holes: q = 7 forces dim V_sol = 8 and rank B = 1 (rank
B = 0 is semisimple W, skipped), so the action map
w ↦ (w·W_x | w·W_y) has 3-dimensional kernel ann(W) = soc W.  For
indecomposable X of dim > 1, soc X = soc W — a socle element
outside X·rad splits off a simple summand (lift a top complement;
same mechanism as the B-row splitting).  Hence every indec X in a
capped stratum has dim soc X = 3, so D(X) over the op-host is an
extension with top dim 3 and radical W' = D(X)·rad of dim 3,
non-semisimple (X has Loewy length 3, not 2).  Dim-3 W's are never
capped: q' ≤ dim V_sol − rank B' ≤ 6 − 1 = 5, est ≤ [5 choose 3]₄
= 5,797.  The family is op-closed up to the x↔y swap (claim 17
(iii)), D preserves rigidity, indecomposability, Ext¹-dims, and
commutes with σ — so any exotic rigid X in a capped stratum is
found by the sweep as D(X) on the op-host.  Audit rule for the
closure claim: every capped_W entry must have q = 7 with L1 = 2
(checked against the JSON); the duality then covers it exactly.

## 3.16. Dim-T indec builder: the framework is a verified enumerator

The extension framework doubles as a COMPLETE indec enumerator
(`gf4-dim5-indec-builder-python-qpa.py`), unlocking the dim-14 rung
without the > 45 min/host dim-5 enumeration wall: every indec X of
dim T has top t ∈ {1, ..., T−1}, so building Gr(t, Ext¹(S, W)) over
ALL iso classes of dim-(T−t) modules W — no rigidity filter, no
semisimple-W skip, t down to 1 — and letting the engine decide
indecomposability + iso classes reproduces the full dim-T list.
Completeness: an indec X's C-row space has full rank t mod
coboundaries (a drop splits off a simple summand); Aut(W)-orbit
reduction is a safe subgroup (over-enumeration only); dedupe is
engine iso testing.

- **Self-check (total correctness test), host #0 cutoff 4**: rebuilt
  the dim-4 stratum from the dim ≤ 3 list (16 indecs, 23 W's, 693
  candidates, 0 constructor rejects) — 36 dim-4 indecs, and the
  direct qpa enumeration has exactly 36, iso-matched 1:1.  MATCH.
  Framework time 12 s vs 92 s direct.
- **Dim-5 pilot, host #0 cutoff 4**: 52 indecs ≤ 4 feed 90 W's,
  3,824 candidates, 0 constructor rejects → **98 dim-5 indecs** in
  591 s (112 s of it the dim-≤4 enumeration).  Data:
  gf4-dim5-indecs-cutoff4-host0.json (matrices banked as dim-14
  feedstock).
- Feedstock campaign for the remaining 20 cutoff-4 hosts launched in
  two halves (est ~10 min/host); cutoff-5 feedstock staged after.
  The dim-14 sweep (X of GF(4)-dim 7, L1 ≥ 2 by claim 17, W of dim
  ≤ 5 from this feedstock) fires only if dim-12 closes empty.
- **Dim-14 rung PARKED with exact pricing (after claim 19).**  The
  cutoff-4 feedstock completed for all 21 hosts (dim-5 indec counts:
  hosts #0/#1/#14/#16 are wild at 98 each; the other 17 range 7-34;
  zero constructor rejects everywhere).  The dim-14 sweep script is
  written and ready (`gf4-dim14-extension-sweep-python-qpa.py`:
  partition-based W-lists, w-cap 600k, capped strata record
  annW = soc W so the duality audit can detect mutually-capped dual
  pairs).  Dry-run pricing on host #0: 300 W-modules, orbit-BFS
  dominated — ~73 s per q = 6 W (93,093-element Grassmannian BFS in
  pure Python), ~17k candidates by W 169/300 at 24 min, extrapolating
  to ~2.5-3 h per wild host and ~18-19 h per cutoff live.  Decision:
  dims 8, 10, 12 all closed empty with an identical σ-invariant
  picture and zero exotic ever measured — the vertical ladder only
  repeats known outcomes at rising cost, so the rung is PARKED, not
  run.  Reopen conditions: a new exotic mechanism pointing at dim 14
  specifically, or a compiled orbit kernel making the sweep ~10×
  cheaper.  The feedstock and script stay banked for that day.

## 3.17. Three-loop local family opened (horizontal move after claim 19)

With the vertical ladder parked (dims 8/10/12 all empty, dim 14
priced and banked), the campaign goes horizontal: the SAME verified
machinery over a new host family.  Λ_β = GF(2)⟨x,y,z⟩/I_β with all
degree-2 products collapsing to a 1-dim socle through a nonzero
bilinear form β on GF(2)³ (g_i g_j = β_ij·s) and rad³ = 0: local,
dim 5, layers (1,3,1).  Change of generators acts on β by
congruence, so the canonical case list is exactly the congruence
orbits of nonzero 3×3 GF(2) matrices — computed by full orbit
enumeration under GL₃(GF(2)) (order 168): **11 orbits**, sizes
7+42+7+21+14+84+168+28+42+42+56 = 511 = all nonzero forms, exact.
Rank/symmetry census: rank 1 (sym 7, nonsym 42), rank 2 (alternating
7, sym 21, nonsym 14/84/168), rank 3 (sym 28, nonsym 42/42/56).
Protections: β symmetric ⟺ Λ_β commutative = m³ = 0 commutative
local (HSV-protected; scanned anyway as a cheap bug-signal
cross-check); rank 3 ⟺ simple socle, expected self-injective
(claim 11, engine-checked per host).  The live targets are the four
noncommutative degenerate orbits.  Over these hosts |A| = 1: two
mutually orthogonal certified modules refute BC outright, one
exotic certified module suffices via claim 6.  Pilot at module-dim
≤ 4 running (`three-loop-codim1-local-hunt-python-qpa.py`).

**Codim-1 VERDICT (all 11 orbits, module-dim ≤ 4).**  The 4 rank-3
orbits are self-injective, protected (claim 11), exactly as
predicted by the simple-socle criterion.  The 7 remaining hosts were
scanned completely: 123–138 indecs each, **2 rigid non-proj-inj
modules total** (one each on the two nonsym rank-2 orbits
β = 000001100 and β = 000010100, orbit sizes 84 and 168), **0
certified, 0 pair edges** (`three-loop-codim1-d4.json`, 55.5 s).
Escalation to module-dim ≤ 5 was killed on budget: host #0 alone
took 26.7 min (656 indecs, 0 rigid), estimate 3.1 h for the 7 hosts.
Partial scope recorded honestly: cap-5 is closed only for host
β = 000000001 (empty), open elsewhere.

**Codim-2 stratum (general-codim tooling,
`three-loop-subspace-local-hunt-python-qpa.py`).**  For k
independent forms the host is Λ = GF(2)⟨x,y,z⟩/(ker Q + rad³),
layers (1,3,k), dim 4+k; the case list is the set of
GL₃(GF(2))-congruence orbits of k-dim subspaces of the 9-dim form
space.  k = 2: **322 orbits covering all 43,435 2-dim subspaces,
exact** (orbit-BFS on span keys; codim-1 run of the same code
reproduces the 11/511 classification).  Cap-4 VERDICT over all 322
classes (two halves, 2,686 s total, ~8.3 s/class): **0
self-injective** (a 2-dim socle is never simple — the claim-11
shield vanishes entirely at codim ≥ 2), **208 rigid non-proj-inj
modules across 158 classes, 0 certified, 0 pair edges**
(`three-loop-codim2-d4-{a,b}.json`).

**The split-local wall.**  This is now the campaign's sharpest
structural observable: rigid non-proj-inj modules exist in every
measured split-local family (2-loop: 78 rigid cyclics; 3-loop
codim-1: 2; codim-2: 208), yet not one has ever passed all-degree
syzygy-closure certification.  The certifier fails two ways —
"rejected" (a syzygy type T has Ext¹(T, M) ≠ 0, i.e. a PROVEN
Ext^{i>1}(M, M) ≠ 0) versus "unresolved" (type/dimension budget
exceeded, no obstruction proved).  The sweeps never recorded which.
A diagnostic pass
(`three-loop-codim2-wall-diagnostic-python-qpa.py`) replays the
certifier on the 208 rigid modules (158 rigid-carrying classes)
with full telemetry: status, failing syzygy position and witness
dimension for rejects, obstruction dimension / type count for
unresolved.  A pure-"rejected" population is measured evidence for
a split-local obstruction theorem (rad³ = 0 noncommutative local ⟹
no non-projective all-degree self-orthogonal; HSV covers the
commutative case) — a proved obstruction is a campaign return
condition.  An "unresolved" population would instead mark the wall
as a budget artifact and name the exact modules for a high-budget
recheck.

DIAGNOSTIC VERDICT (all 208 rigid modules, 1,298 s): **208
rejected, 0 unresolved, 0 certified** — the wall is 100% proven
higher self-Ext obstructions; no budget artifacts anywhere.
Profile: every rigid module has dim 4; rejection fires at closure
position 0 (29 modules) or 1 (179), i.e. within the first two
syzygy types — obstructions live in Ext² or Ext³; witness
dimensions are 2 (81 cases) and 4 (127 cases), NEVER 1.  So the
codim-2 wall runs on a different mechanism than codim-1's
simple-witness lemma: non-simple Loewy-length-≤2 witnesses.
Sharpened empirical law: over codim-2 hosts, Ext^i(M, M) = 0 for
i ≤ 3 already forces projective/injective throughout the measured
range (`three-loop-codim2-wall-diagnostic-d4.json`).

Cross-family check: the 2-loop record
(`cyclic-rigidity-cutoff{3,4,5}.json`) already stores closure
statuses for its certification-tested rigid cyclics — 13 + 6 + 10
= 29 tested (the 78 rigid quotients deduped by symmetry), ALL
"rejected", zero unresolved.  Campaign-wide wall census: 239
certification-tested rigid non-proj-inj modules across every
split-local family touched (2-loop cutoffs 3/4/5: 29; 3-loop
codim-1: 2; codim-2: 208) — 239 proven higher-self-Ext
obstructions, 0 unresolved, 0 certified.  The wall is a theorem
candidate, not a budget artifact, in every measured direction.

## 3.18. The high-socle protection theorem (claim 20): codim ≥ 3
is closed by proof

Attempting the obstruction theorem the wall pointed at, it closed —
and with a much wider blast radius than the conjecture asked for.
Full statement and proof in CLAIMS.md claim 20; the shape:

For split local Λ with J³ = 0, a = dim J/J², b = dim J², syzygies
have Loewy length ≤ 2 and are full preimages of subspaces
U ⊆ (J/J²)^t.  A simple summand in any syzygy kills all-degree
rigidity of a non-injective module (Ext¹(S, M) ≠ 0 always), so a
rigid module's syzygy tail must be socle-tight forever, which
forces the top-dimension recurrence t_{i+1} = a·t_i − b·t_{i-1}.
When a² < 4b the characteristic roots are complex, every real
solution goes negative, and the tail cannot exist.  Hence: rigid ⟹
projective or injective.  The same tail-break applied to DΛ gives
Ext^i(DΛ, Λ) ≠ 0 for non-self-injective Λ (Tachikawa 1), and the
two together close EVERY candidate U over such hosts.

Campaign consequences:
- 3-loop codim k ≥ 3 (b = k, a = 3, 9 < 4k): fully protected.  The
  4,998-orbit codim-3 stratum (classified this session, pilot
  scanned #0-#2: 0 rigid, consistent) and all higher codims never
  need scanning.  The ~19 h scan estimate is voided by proof.
- The 3-loop family's open region is exactly codim 1 (b = 1) and
  codim 2 (b = 2) — precisely where the sweeps found rigid modules,
  and precisely where the characteristic roots are real.
- Codim 2 is the critical line a = b + 1: constant-top socle-tight
  tails t_i ≡ t are dimensionally admissible for every t.  The
  remaining hunt object there is a periodic orbit of the explicit
  subspace dynamics U ↦ ker Φ_U inside the admissible set
  (U ∩ V₀^t = 0, U·V = W^t).  For t = 1 the candidate modules are
  dim-3 cyclics (already swept, all rejected); t = 2 names dim-6
  preimage modules — BEYOND the cap-4 sweep — as a small principled
  candidate list, far cheaper than a blind cap-6 escalation.
- The codim-1 diagnostic data is the theorem's mechanism made
  visible: both rigid modules reject at position 0 with witness
  dimension 1 — the simple-witness lemma firing in degree 2.

## 3.19. Codim-2 bounded-Betti sector closed empty (tail-dynamics
hunt, t = 1, 2)

The periodic-tail hunt
(`three-loop-codim2-tail-dynamics-python-qpa.py`) ran the claim-20
subspace dynamics U ↦ ker Φ_U on all 322 codim-2 hosts.  Exact
scope: t = 1 states = admissible lines in V (1,465 admissible
states across the family), t = 2 states = admissible 2-dim
U ⊆ V² up to the GL₂(GF(2)) cover-basis action (24,864 admissible
canonical states).  Cycles: 311 at t = 1, 1,818 at t = 2 — so
periodic socle-tight tails are COMMON at the linear-algebra level.
Every cycle state was realized as an explicit qpa module
M = preimage(U) (dim 3t; 4,013 candidate modules total, zero
relation violations — a strong mutual-consistency check between
the μ-coordinate model and the host construction): **every single
candidate has Ext¹(M, M) ≠ 0.**  Zero rigid, zero certified, zero
edges.

Consequence (with claim 20's dichotomy: positive solutions of
t_{i+1} = 3t_i − 2t_{i-1} are constant or exponential, and a
bounded socle-tight tail is eventually periodic since each
constant-t state space is finite): over every codim-2 host, an
all-degree self-orthogonal non-proj-inj module would need
syzygy tops growing exactly like c·2^i — unbounded complexity-2
Betti growth.  The bounded-Betti (complexity ≤ 1) sector of the
codim-2 stratum is CLOSED EMPTY at t ∈ {1, 2}; periodic tails
with t ≥ 3 (dim-9+ candidate modules) remain enumerable by the
same script if ever wanted, but a periodic tail must have SOME
constant t, so the t ≤ 2 closure already covers all cycles with
top ≤ 2.  The open sector is exclusively the exponential tails.

## 3.20. TC1 profile: the Λ ⊕ DΛ route is closed family-wide

Claim 20 Step 7 reduces every |U| = 2 candidate over a local
J³ = 0 host to U = Λ ⊕ DΛ, alive iff Ext^i(DΛ, Λ) = 0 for all
i > 0 (TC1 failure).  Claim 20(ii) proves TC1 for a² < 4b; the
open region was measured directly
(`three-loop-tc1-profile-python-qpa.py`, early exit at first
nonzero degree — the naive unconditional 6-degree profile was
killed after 7 idle minutes: syzygies of DΛ grow ~2.6×/degree and
are unaffordable, while one nonzero degree suffices).  VERDICT:
all 329 open hosts (7 non-self-injective codim-1 orbits + all 322
codim-2 orbits) have **Ext¹(DΛ, Λ) ≠ 0** — first-nonzero census
{1: 329}, no all-zero host, 0.8 s total
(`three-loop-tc1-profile.json`).  The 4 rank-3 codim-1 orbits are
self-injective (TC1 vacuous, claim 11).

Status of the whole 3-loop family after §3.18-§3.20: a boundedness
counterexample over ANY 3-loop host now requires an all-degree
self-orthogonal non-proj-inj module over a codim-1 or codim-2 host
whose syzygy tops grow exactly exponentially (~c·φ² ≈ 2.618 per
step at codim 1, ~c·2 at codim 2).  Every bounded-complexity,
periodic, Λ ⊕ DΛ, and codim ≥ 3 route is closed by proof or exact
measurement.  The uniform degree-1 TC1 wall also suggests a
provable statement (J³ = 0 local ⟹ Ext¹(DΛ, Λ) ≠ 0 whenever
non-self-injective) worth a future derivation pass.

## 3.21. Socle-tight forward-orbit sieve: tail levels of top ≤ 2

The exponential-tail sector attacks continue with a level sieve
(`three-loop-socle-tight-sieve-python-qpa.py`).  Key refinement of
the claim-20 machinery: Lemma A constrains only NON-INJECTIVE
rigid modules (Ext¹(S, DΛ) = 0, so DΛ's tail is exempt — DΛ is
always all-degree self-orthogonal, |U| = 1, harmless), and from
syzygy level 2 onward every tail is a preimage-module trajectory.
The sieve enumerates ALL states U ⊆ V^T at levels of top T ∈ {1,2}
(u = dim U up to 3T, GL₂-canonicalized at T = 2) over all 329 open
hosts and iterates each forward orbit to death or --max-steps.

Exact logic (stated carefully — the first draft of this paragraph
overclaimed): a state (T, U) is the level-(i+1) data of any rigid
candidate M with top Ω^i M = T and Ω^{i+1} M = preimage(U), i ≥ 1
(or i = 0 when M itself is LL ≤ 2 with top T).  If the state's
forward orbit DIES, every such upstream M is excluded by Lemma A.
If the orbit SURVIVES, nothing upstream is excluded — survival
only silences the tail obstruction; the canonical LL ≤ 2 module
M' = P^T/preimage(U) of the state is then tested directly (Ext¹,
closure), which closes M' itself but no other upstream module.
Hence an all-states-die verdict on a host is a THEOREM for that
host: every rigid non-proj-inj non-injective module M has
top Ω^i M ≥ 3 for EVERY i ≥ 1, and every LL ≤ 2 rigid module has
top ≥ 3, hence (via preimage form) dim ≥ 8.  Residual gap even
under the strongest verdict: LL-3 modules with top ≤ 2 whose first
syzygy already has top ≥ 3 (their level-2 states live in V^{≥3}
ambients); concrete-dimension closures at 5-7 therefore apply to
LL ≤ 2 modules and their op-host duals, not to every module of
those dimensions.

Validation: the sieve dynamics were cross-checked against the qpa
engine on 45 sampled states across 5 hosts (both codims,
degenerate and non-degenerate): syzygy dimensions must equal
u_i + b·u_{i-1} at every live level and the first dead level must
decompose with a simple summand — PASSED, 45 states across 5
hosts (2 codim-1, 3 codim-2 including a degenerate and a
cycle-rich class), every dimension and death signature exact.
Positive control: the §3.19 cycle states are forward-surviving
T ≤ 2 states, so the sieve must rediscover them (with their
basins) as survivors on the cycle-carrying classes; all of these
are already measured Ext¹-rejects.

Codim-1 arithmetic bonus: with b = 1 the tail recurrence
t_{i+1} = 3t_i − t_{i-1} has irrational roots φ^{±2}
(φ = golden ratio), so an integer solution bounded below by 1 must
have A > 0 and grows like A·φ^{2i} — there are NO bounded (in
particular no periodic) socle-tight tails over ANY codim-1 host,
by pure recurrence arithmetic.  The codim-1 bounded-Betti sector
is closed by proof; only φ²-exponential tails remain there.

SIEVE VERDICT (final, superseding the qpa harvest plan): the full
T ≤ 2 census ran over all 329 open hosts with the validated fast
bitmask kernel (max-steps 6, dim-cap 40 — survivor sets verified
identical to 10/900 on pilot hosts #40/#46/#49; 27 s total,
`three-loop-socle-tight-sieve-census.json`):

- codim-1: all 7 hosts, all 564 states die.  THEOREM: over every
  open codim-1 host, every rigid module has top Ω^i M ≥ 3 for every
  i ≥ 1.  (Independently verified by the killed first run at
  max-steps 10 / dim-cap 900, which printed the same seven zeros.)
- codim-2: 95,817 surviving states across the 322 hosts (per-host
  counts 0-516; some hosts, e.g. class #69, kill everything).  NO
  qpa testing of survivors was needed: by claim 21(iii) no LL ≤ 2
  module over a b = 2 host is rigid, so every survivor's canonical
  module M′ is non-rigid by proof (census label euler-nonrigid).
  The in-flight partial of the original qpa-testing run agreed:
  every tested survivor through host #39 was an ext1-reject.

The planned T = 3 slices (u = 6 full run, u = 5 shards) were
KILLED mid-flight and are closed by claim 21 instead: at codim-2
no LL ≤ 2 module of any top is rigid; at codim-1 the only LL ≤ 2
rigid candidates are the Kronecker tower roots (dim ≥ 11), which
the slices could never reach (they cover tops ≤ 3).  The t3u6 run
completed its codim-1 leg before being killed: all 7 × 788,035
raw states die — an independent measured confirmation of the
tower's absence below top 8 at codim-1.

## 3.22 Euler filter: LL ≤ 2 is closed at codim 2 and confined to the Kronecker tower at codim 1 (claim 21)

The decisive simplification of the day.  Applying Hom(−, M) to
0 → ΩM → P^T → M → 0 and counting the two free hom-families of
LL ≤ 2 modules (top-to-rad maps are always module maps) gives the
exact identity

    ext¹(M,M) = u′·r + dim S(ΩM,M) + dim S(M,M) − T²,

where (T, r) = (top, rad) dims, u′ = top ΩM = u + bT − dim(U·V),
and S(X,Y) = Hom of the underlying 3-Kronecker representations
(LL ≤ 2 Λ-modules = Λ/J²-modules = K3 reps).  Validated EXACTLY on
120 qpa modules across 5 hosts (0.2 s).  Rigidity forces
u′r ≤ T² − 1, its op-dual, no simple summands, and soc = rad;
window arithmetic then proves (claim 21):

- b ≥ 2: NO rigid LL ≤ 2 modules exist, full stop.  Codim-2 is an
  LL-3-only hunt from here on.
- b = 1: rigid LL ≤ 2 modules are direct sums of the unique
  3-Kronecker root reps with slope in [0.3723, 0.38197] (or duals):
  (8,3) dim 11, (21,8) dim 29, (55,21) dim 76, … — nothing below
  dim 11 anywhere in the a = 3 family.
- Consistency: the Loewy census of ALL 210 known rigid dim-4
  modules (2 codim-1 + 208 codim-2) returned uniformly
  (dim 4, LL 3, top 1) — cyclic LL-3, zero LL ≤ 2 rigids, exactly
  as the filter demands.

Tower verdict (BGP reflection construction, brick/kernel/image
asserted, `three-loop-kronecker-tower.json`): over all 7 codim-1
hosts AND their op-hosts, Q(8,3) and Q(21,8) are always
socle-tight but S(ΩQ, Q) = 8 or 16 (resp. 42 or 105) — never 0 —
so ext¹ = S(ΩQ,Q) > 0: both roots dead on all 14 host instances,
predictions matching qpa exactly in all 28 tests.

TOWER KILLED BY PROOF (claim 22): for a socle-tight root Q(T,r),
ΩQ is itself a 3-Kronecker representation of dimension vector
(3T−r, T), and the hereditary Euler form gives
S(ΩQ,Q) = Hom_{K3}(ΩQ, Q) ≥ ⟨(3T−r,T),(T,r)⟩ = 3·q(T,r) = 3 > 0
for EVERY root and EVERY b = 1 host; non-socle-tight roots die via
the (T−w)r term.  Hence NO rigid LL ≤ 2 module exists over ANY
a = 3, J³ = 0, b ≥ 1 split local algebra — b ≥ 2 by claim 21's
window, b = 1 by the tower kill.  The measured values 8/16/42/105
sit above the ≥ 3 bound exactly as demanded.

Campaign geometry after claims 20+21+22: EVERY rigid module over
the open 3-loop hosts has Loewy length exactly 3.  The ONLY
remaining habitat for a boundedness counterexample over split
local J³ = 0 hosts is LL-3 modules over the 329 open codim-1/2
hosts.  All LL ≤ 2 strata (t3u5, t3u6, dim slices, tower roots)
are closed by proof — three running jobs were killed and replaced
by a 27-second census plus two small validation scripts and a
half-page Euler-form argument.

## 3.23 The LL-3 Euler filter (first form): shape kills at dims 5-6

With LL ≤ 2 closed (claims 21-22), the same machinery extends to
the remaining habitat.  M with LL exactly 3, Loewy vector
(T, t₂, t₃) (all ≥ 1, t₂ ≤ 3T, t₃ ≤ bT and t₃ ≤ 3t₂), socle dim
s ≥ t₃, minimal cover P^T, K = ΩM ⊆ rad P^T (K is LL ≤ 2 with
top dim u′ = dim K − dim rad K).

Free families (image-in-socle maps are always module maps):
end(M) ≥ 1 + T·s and hom(ΩM, M) ≥ u′·s.  The Euler identity
ext¹(M,M) = hom(ΩM,M) − T·dim M + end(M) then forces, for rigid M:

    (u′ + T)·s ≤ T·dim M − 1.

Since dim K = (3+b)T − t₂ − t₃ and rad K ⊆ K ∩ W^T (dim bT − t₃),
u′ ≥ 3T − t₂, giving the weakest (shape-only, any b, s = t₃) form

    T² + T·t₂ + t₂·t₃ ≥ 3T·t₃ + 1.

First kills, by pure counting over EVERY a = 3 host:
- dim 5: shape (2,1,2) is dead (8 < 13).  Surviving dim-5 LL3
  shapes: (1,2,2) — TIGHT at 7 ≥ 7, the natural next target —
  (1,3,1), (2,2,1), (3,1,1); plus (1,1,3) only where b ≥ 3
  (protected hosts anyway).
- dim 6: shapes (2,1,3), (2,2,2), (3,1,2) are dead ((2,2,2)
  notably: 12 < 13).  Surviving: (1,3,2), (2,3,1), (3,2,1),
  (4,1,1); (1,2,3)/(1,1,4) need b ≥ 3.
- The dim-4 rigid population (1,2,1) passes (5 ≥ 4), as it must.

Sharpening program (flagged): (i) the dual filter via the socle
series (σ-increments = Loewy vector of DM over the op-host) will
cut the surviving list further; (ii) the S-terms are
Hom-spaces of layered representations — the LL-3 analogue of the
K3 Euler-form kill (claim 22) is the natural deep target; (iii)
u′ is exactly (3T − t₂) + (bT − t₃ − dim rad K)-slack, so
socle-tightness data from the census bounds it per host.

## 3.24 The all-degree hom ladder (claim 23): dims ≤ 5 closed, dim 6 reduced to one shape

The sharpening program of §3.23 was overtaken by a stronger tool.
For ANY non-projective M with Ext^i(M,M) = 0 for all i ≥ 1, applying
Hom(−, M) to the syzygy sequences gives the EXACT ladder

    h_{n+1} + h_n = t_n · d      (h_n = hom(Ω^n M, M),
                                  t_n = top Ω^n M, d = dim M)

together with the free floor h_n ≥ t_n·s (s = dim soc M) and the
UNCONDITIONAL top comparison t_{n+1} ≥ 3t_n − b·t_{n−1} (true for
every module: rad Ω^n M ⊆ J²P(t_{n−1})).  Chaining the three:
t_{n+1}·s ≤ t_n·(d − s) for all n, so the asymptotic growth ratio ρ
of the syzygy tops caps the socle: s·(1+ρ) ≤ d.  At codim 1
ρ = φ² = (3+√5)/2 always; at codim 2 either ρ = 2 or the tops stay
bounded and the tail is eventually Ω-periodic (finite field
pigeonhole), landing on the §3.19 cycle sector.  Dualizing (DM over
the op-host) gives the same caps for T = top M when M is also
non-injective.  This is claim 23, validated numerically on DΛ (the
one known all-degree self-orthogonal non-projective): 15 ladder
rungs exact over hosts 001, 00b, class #98
(`three-loop-hom-ladder-validation.json`).

PERIODIC-ESCAPE CRITERION (claim 24): at codim 2, if 2T ≥ d − 1 and
4T − d ≥ 2 then y_n = t_{n+1} − 2t_n is non-decreasing with
y₁ ≥ 2T − d ≥ −1 and t₁ ≥ 4T − d ≥ 2, so t_{n+1} − 1 ≥ 2(t_n − 1)
forces unbounded tops: the periodic branch is unavailable and the
growth caps T ≤ d/3, s ≤ d/3 apply with no escape.

Shape collapse + three measured strata (all closed, exact counts):

- Codim 1: T, s ≤ d(5−√5)/10 ≈ 0.2764 d.  Dims 5–7 have NO
  non-projective candidate shape at all ((1,3,1) at d = 5 is P
  itself); the codim-1 all-degree hunt starts at dim 8 with shapes
  (2,5,1), (2,4,2).
- Codim-2 dim-5 (1,3,1) stratum = all cyclic quotients Λ/K, K a
  line in J²: all 3 × 322 = 966 modules measured, ZERO rigid, 0.7 s
  (`three-loop-dim5-cyclic-stratum.json`).
- Dim-4 (1,2,1) stratum = ALL right ideals of the right rank type
  over all 329 hosts: 1800 ideals, 420 with ext¹ = 0 (= 2 unit-orbit
  representatives per iso class of the census's 210; codim-1: 4
  ideals on 00c/014 = the census's 2), and EVERY one dies by ext³:
  profiles (0,1) × 62, (0,0,1) × 312, (0,0,2) × 46.  Dim 4 supports
  Ext-depth 2 but not depth 3 — and is CLOSED for all-degree.
- Dim-5 (1,2,2) stratum = Λ/span(v+w) with v in the joint kernel of
  the pencil: 200 modules over the 16 joint-kernel hosts (#41-43,
  #55-57, #81-83, #151-155, #247-248), 64 rigid — THE FIRST RIGID
  MODULES BEYOND DIM 4, at exactly the shape §3.23 flagged as tight
  (7 ≥ 7) — all dying at ext² ∈ {4,5,7}
  (`three-loop-dim4-cyclic-ext-profile.json`).

Combined verdict: every LL-3 shape at d ≤ 5 is now dead for the
all-degree target — measured for (1,2,1), (1,3,1), (1,2,2);
claim-24-forced-unbounded + growth-cap for (2,1,1), (2,2,1),
(3,1,1); first-form filter (§3.23) for the rest; claim 22 for
LL ≤ 2; (1,1,1) dies by the first form.  DIMENSIONS ≤ 5 ARE CLOSED
OVER ALL 329 OPEN HOSTS.  At dim 6 the only open shape is (2,3,1)
at codim 2 ((3,2,1) and (4,1,1) die by claim 24 + growth cap,
(2,2,2) by the first form, (1,3,2) is P, codim 1 is empty).

Bookkeeping: the naive qpa dim-5 pilot (all_indec ≤ 5) burned
19 CPU-minutes without finishing ONE host — priced at ≳20 min/host,
≈110 h for the family — and was killed; the targeted strata above
replaced it at 2.7 s total.  The deep tower probe measured
(55,21) on host 001: ext¹ = 715 > 0 (claim-22 confirmation) before
dying at the dim-199 root; not relaunched — the proof covers it.

## 3.25 Periodic tails: constant tops, exact homs, and the parity constraint

Two small theorems tightening claim 23(v)'s periodic branch, plus
the strata in flight.

CONSTANT-TOP THEOREM.  Any eventually Ω-periodic syzygy tail (of
any module) has CONSTANT tops and is socle-tight throughout the
period.  Proof: the comparison t_{n+1} ≥ 3t_n − b·t_{n−1} has
per-step slack = the socle-tightness deficits (b·t_n − w_n) and
(b·t_{n−1} − w_{n−1}); telescoping the inequality over one period,
the left side sums to (1 − 3 + b)·Σt.  At b = 2 this is zero, so
the total slack is zero and every step is slack-free:
t_{n+1} = 3t_n − 2t_{n−1} exactly and w_n = 2t_n; the exact
recurrence's periodic solutions are constant (A·2ⁿ + B periodic
⟹ A = 0).  At b = 1 the sum is −Σt < 0 while slack is ≥ 0 —
contradiction: codim-1 has NO periodic tails at all, a cleaner
proof of the fact behind claim 23(iv).  This retro-validates
the §3.19 cycle enumeration design (fixed-top, socle-tight states)
as COMPLETE for the periodic branch: no non-constant-top cycles
were missed.

PARITY CONSTRAINT.  If M is all-degree self-orthogonal with tail
period p starting at N, the ladder unrolls to
h_{N+p} = d·Σ_{k<p}(−1)^{p−1−k} t_{N+k} + (−1)^p h_N with
h_{N+p} = h_N.  With constant top t: p odd forces the EXACT value
h_N = d·t/2 — so d·t is even and (floors) t·s ≤ d·t/2 ≤ t(d−s),
i.e. s ≤ d/2.  Every rotation gives the same value: all tail homs
hom(Ω^n M, M) equal d·t/2.  For even p the constraint is vacuous
at constant tops.  Mild — the periodic branch still needs a
structural kill; the constraint's value is that a candidate M with
periodic tail has its ENTIRE hom ladder pinned by (d, t).

Strata in flight at the time of writing: codim-2 dim-6 (2,3,1)
(685,440 ideals; [0,0,0,0] hits so far exactly the predicted 48
DΛ-copies per generic class, harvest verifier ready); codim-2
dim-7 (2,4,1)+(2,3,2) (1,148,952 ideals); codim-1 T = 3 sector
dims 11-14 (all shapes, rank-1 hosts × {(3,6,2),(3,7,2),(3,5,3),
(3,6,3)} explicitly parked at 0.3M-5.3M raw ideals each — needs
unit-orbit reduction or a rank-1 structure kill); deep sieve
census (max-steps 10, dim-cap 900) finishing its last chunk.

## 4. Strata status after this note

- Alternating GF(4)-tower stratum: CLOSED dead (δ = 1 diagonal).
- Fullkill word scan finished: B(3,2) letter pool has only 3 letters,
  families 1/2/3 vs targets 2/4/8 — under-cap, no witness (B(2,1) and
  B(2,2) capped exactly at rank^t earlier).
- Pencil-piC word scans: pin4 and l4 CLOSED at exact caps; l6 CLOSED
  under-cap at pool dim ≤ 6 (§3.7).
- Dim ≤ 6 exotic-rigid: CLOSED empty (§3.5).  Dim-8: CLOSED empty over
  the entire cutoff-4 family (§3.6, claim 14).  First open exotic-rigid
  dimension: 10.
- M42/M46 wall on pencil-piC-l4: measured fundamental (§3.9) — no
  claim-8 pair there, question closed.
- Deformation family around v2-transport opened (§3.10): 4 hosts with
  4 certified letters each at dim ≤ 6, no edges yet; ≤ 8 sweep queued.
- Round-3 word scan: b21-deep stalled its pool for 3 h+ and was killed;
  its scope stays closed at the round-1 ≤ 7 record.  Trimmed rescan
  (b31, b41, trivext-K3-simple, trivext-K3-point) relaunched.
- v2-transport carries the campaign's first certified mutually
  orthogonal pair, dv (2,0) and (6,2) (nonmonomial-two-vertex-d8.json).
  Third-partner hunt at module dim ≤ 10 running — a third certified
  module orthogonal to both is a boundedness witness (|U| = 3 > 2).
- Wall probe running: M42d7/M46d7 Hom/Ext^1..6 profile on pencil-piC-l4
  (their missing mutual edge is the only obstruction to a claim-8 pair
  there).
- Q5 CLOSED empty at cutoffs 4 and 5 (§3.13): 29,919 proper ideals
  total, zero non-invariant rigid cyclics with γ¹ = 0; host #20
  carries the campaign's first non-invariant rigid σ-pair (γ¹ = 1,
  one unit from exotic) — new design target.
- GF(4)-native fronts opened (§3.14): dim ≤ 4 cross-check sweep,
  dim-5 enumeration cost probe, and the exotic-third-partner scan on
  (v2-transport)₄ — the first genuinely new route to |U| = 3 since
  the partner-less verdict.
