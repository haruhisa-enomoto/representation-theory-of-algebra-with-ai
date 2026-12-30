Date: 2026-07-12 00:35 JST
Agent: codex
Type: proof

# Residual linkage packets: Filter-Top Rigidity, exact third-fiber cost, and a local depth-two law

Campaign mechanism task following
`2026-07-11-2348-codex-symmetric-linkage-peck-criterion.md`, its sign
correction `2026-07-11-2350-codex-linkage-sign-correction.md`, and the
rank-one endpoint/rank-gap analysis
`2026-07-11-2356-codex-rankone-residual-no-mirror.md`.

The outcome has three deliberately separate correctness levels.

1. **Proved:** every full-support wide is the top of its P1 Boolean fiber;
   hence a chain above it never revisits a core fiber. A full/T1-stuck
   rank-one linkage path uses exactly `n-3` distinct third fibers.
2. **Verified on the existing 654+183 string corpus:** full rank-one sources
   have individual positive-target paths with at most one T2 step; every one
   of the 1,714 genuine five-simple rank-two stuck cores has a direct or
   one-Boolean-theft positive escape.
3. **Open:** the corresponding local packet lemmas for arbitrary
   representation-finite algebras. They do not assert disjointness and are
   strictly weaker than a symmetric linkage. The census also gives an exact
   collision obstruction showing why they cannot simply be assembled
   greedily.

## 1. Filter-Top Rigidity (proved)

Use the P1 coordinates of
`2026-07-11-2324-codex-core-defect-and-rank4-flow.md`. For a core `C`,

    Fib(C) = { Filt(C union D) : D subset [n] minus supp(C) }.

Its element indexed by `D` has ambient support `supp(C) union D`; its unique
full-support element is therefore the fiber top, where
`D=[n] minus supp(C)`.

**Theorem 1 (Filter-Top Rigidity).** Let `W` be a wide subcategory of full
ambient support. If `W subset X`, then `X` is the top element of its P1 core
fiber. Consequently `[W,mod A]` meets each P1 core fiber in at most one
element.

**Proof.** Inclusion gives `supp(W) subset supp(X)`, so `X` has full support.
Write `X=Filt(C union D)` in P1 coordinates. The support identity above
forces `D=[n] minus supp(C)`, exactly the fiber-top condition. A fiber has a
unique top. QED.

**Corollary 1.1 (exact third-fiber count).** Let

    W_0 < W_1 < ... < W_l

be any strict chain beginning at a full-support wide. Its `l+1` vertices lie
in pairwise distinct core fibers; in particular every edge is core-changing.
If a full/T1-stuck rank-one core starts a saturated path from rank `1` to
rank `n-1`, the path has `n-2` edges and its `n-3` internal vertices lie in
exactly `n-3` distinct third core fibers.

This is stronger than the two-fiber rank-gap lower bound in the 2356 note:
the intermediate ranks cannot even reuse one third fiber. It is independent
of SMC/P2 mirror choices and of the chosen linkage certificate.

A T1-stuck core is full-support: if vertex `i` were absent, the ambient
simple `S_i` would be Hom-orthogonal to every core member and could be added.
Thus the theorem applies to every T1-stuck core, at any rank.

### Sharp architecture obstruction

A “source fiber + one bridge fiber + sink fiber” packet is impossible for a
full rank-one source as soon as `n=5`: two distinct bridge fibers are forced.
More generally, packet size must grow with the rank as `n-3`; there can be no
rank-uniform bounded-core-fiber packet theorem of this form.

The smallest checked five-simple contact is corpus case 26189 (142 wides,
Whitney `[1,16,54,54,16,1]`). For the full brick `b*!c*d*!f`, a stored path
has core sequence

    {b*!c*d*!f}
      -> {!c, b*!c*d*!f}
      -> {!c,!f}
      -> {!c,!f,d},

with twice-deviations `[-3,-1,0,2]` and edge types
`X-T1, X-T2, X-T1`. The two internal cores are necessarily distinct by
Theorem 1, not an artifact of this SCD.

## 2. Formal anatomy of a five-simple rank-two stuck source

Let `n=5` and let `C^-` be a T1-stuck rank-two **core**. It has full support,
so

    delta(C^-) = 2 - 5/2 = -1/2.

Suppose `C^- < X` with `rk(X)=3`. By Theorem 1, `X` is the top of its fiber.
If the core `D` of `X` has rank `d` and support size `f`, then

    d + 5 - f = 3, hence f=d+2 and delta(D)=(d-2)/2.

There are exactly three possibilities:

| core `(d,f)` | deviation | fiber | role |
|---|---:|---:|---|
| `(1,3)` | `-1/2` | `B_2` | negative bridge |
| `(2,4)` | `0` | `B_1` | centered bridge |
| `(3,5)` | `+1/2` | `B_0` | positive residual target |

Every nonpositive `X` therefore has a rank-two Boolean predecessor `Y` in
the same core fiber.

**Lemma 2.1.** The cover `C^- < X` is T2 whenever `X` is nonpositive.

**Proof.** Such an `X` has at least one free ambient simple among its
canonical semibrick members. If the cover were T1, the canonical semibrick of
`C^-` would be a subset of that of `X`. No free simple of `X` can already be
a member of the core `C^-`: all other members in the subset avoid its vertex,
so it would be free in `C^-` too. Hence T1 would add an ambient simple
compatible with `C^-`, contradicting T1-stuckness. QED.

Thus the only unproved existence step in a depth-two escape is the final
cover `Y < Z^+`; all its possible ranks, deviations, and first-step type are
forced formally.

## 3. Two precise local conjectures

**Conjecture FS (full-source single-subdivision path).** For a
representation-finite algebra and every full/T1-stuck rank-one core `B`,
there is a saturated path from `Filt(B)` to a positive-deviation rank-`n-1`
target containing at most one T2 edge.

Theorem 1 says such a path necessarily uses `n-3` different third fibers.
Conjecture FS is therefore not a resurrection of the direct-mirror or bounded
packet route. It is an individual-path statement; simultaneous paths may
collide.

**Conjecture R2E (rank-two depth-two escape, `n=5`).** Every T1-stuck
rank-two core `C^-` satisfies one of:

1. `C^- < Z^+` for a positive-deviation rank-three core; or
2. there exist rank-three `X`, rank-two `Y`, and positive rank-three `Z^+`
   such that

       C^- < X > Y < Z^+,

   where `Y<X` is a same-core Boolean edge.

In case (2), Lemma 2.1 forces the first edge to be T2. This statement is
baseline-free: the Boolean edge may be chosen to fit the source. It is much
weaker than a perfect middle matching because packets for different sources
may share `X`, `Y`, or `Z^+`.

Both conjectures survive the SMC No-Mirror Theorem. A positive endpoint in
the canonical `phi`-mirror fiber would be comparable with the stuck source,
which No-Mirror forbids; the proposed endpoints are deliberately
noncanonical and the R2E theft explicitly uses a third fiber.

## 4. Exact corpus evidence

Scope: all existing applet-certified `status=checked` cases in
`sb_zoo_sweep_v1`: 654 connected quadratic-monomial string presentations at
`n=4` and 183 at `n=5`. This is complete coverage of that existing sampled
corpus, not all representation-finite algebras. The owner applet was freshly
queried; wide order is inclusion and rank is canonical-semibrick cardinality.

### Rank-one full sources

| n | sources | forced third fibers | min T2 `0` | min T2 `1` | failures |
|---:|---:|---:|---:|---:|---:|
| 4 | 549 | 1 | 43 | 506 | 0 |
| 5 | 64 | 2 | 3 | 61 | 0 |

The minimum T2 count is over all individual paths to positive-deviation
symmetric-rank targets, not just the arbitrary stored SCD path. Thus FS holds
on all 613 sources in this corpus.

### Genuine five-simple rank-two stuck cores

Exactly 1,714 genuine rank-two stuck cores occur (core rank 2, no free simple,
twice-deviation `-1`). R2E holds on every one:

- direct positive cover: 1,390 (`X-T1`: 402; `X-T2`: 988);
- one Boolean theft: 324;
  - `X-T2, reverse B-T1, X-T1`: 307;
  - `X-T2, reverse B-T1, X-T2`: 17.

The bridge is centered in 314 packets (twice-deviations `[-1,0,0,1]`) and
negative in 10 (`[-1,-1,-1,1]`). The smallest fixed theft witness is case
24074 (104 wides):

    {!d*e,c}
      < {1,c,e}
      > {c,e}
      < {!d,c,e},

with steps `X-T2, reverse B-T1, X-T1`.

## 5. Collision cost: a reproducible obstruction to greedy assembly

The stored SCD choices can create artificially long alternating chains, so a
minimum-cost recomputation was used for collision diagnostics.

Fix, separately inside each P1 fiber, the insertion-ordered NetworkX maximum
matching between ranks 2 and 3. Call their union `M_0`. Give every edge of
`M_0` cost 0 and every other rank-2--3 cover cost 1. For a perfect matching
`M`, its cost is therefore the number of nonbaseline edges.

The symmetric difference `M triangle M_0` consists of residual augmenting
paths and alternating cycles. A minimum-cost `M` has no cycle: toggling a
cycle back to its `M_0` edges preserves perfectness and strictly decreases
cost. Hence its cost is the sum of the forward-edge depths of its augmenting
packets. The sum of the *individual* shortest residual depths, one per
unmatched source with collisions ignored, is a rigorous lower bound.

Results at `n=5`:

- the frozen baseline cannot be completed without recutting in 181/183 cases;
- minimum total cost strictly exceeds the individual lower bound in 121/183
  cases, total excess 454;
- optimized packet depths over all residual sources are
  `{1:2810, 2:1842, 3:315, 4:5}`;
- in one minimum-total-cost solution per case, the stuck-source depths are
  `{1:1264, 2:429, 3:21}`.

Therefore even though every stuck source has an individual depth-at-most-two
packet, those individual minima cannot always coexist. The smallest strict
collision witness is case 17537 (114 wides): residual demand 5, sum of
individual minima 9, minimum total cost 10, optimized depths
`{1:1,2:3,3:1}`.

This does not identify a global linkage obstruction—all 183 cases have SCDs.
Conceptually it is the same multi-demand issue isolated in
`2026-07-12-0028-codex-linear-window-four-path.md`: frozen mutation-window
locks first appear at five demands with the `K_4`-minus-an-edge shape, and
larger locks are bicyclic. The present certificates do not store mutation
candidate cycles, so no claim is made that case 17537 realizes that exact
window lock.

## 6. Adversarial audit

- **No-Mirror:** respected; every full source uses third fibers, and no
  positive neighbor in the canonical phi-core fiber was observed. The proof
  route does not pair a source to its phi-mate.
- **Rank gap:** strengthened by Theorem 1 from “some third-fiber vertices” to
  “a different core fiber at every rank.”
- **Equivalent-strength guard:** FS and R2E assert only individual local
  paths/zigzags. They do not control vertex-disjointness, endpoint collisions,
  or any linkage min-cut. Section 5 exhibits the missing collision content.
- **SCD-choice guard:** third-fiber counts are formal. Local FS/R2E tests
  enumerate all relevant covers/paths. Only the explicitly labeled collision
  diagnostic fixes a Boolean baseline, and its cost convention is recorded.
- **T1/T2 convention:** T1 means strict inclusion of canonical semibricks;
  T2 means a core-changing subdivision/replacement. `B/X` denotes
  same/different P1 core.
- **Global residual-flow guard:** no global residual-flow assertion is
  proposed as progress.

## 7. Artifacts and run provenance

- Durable verifier:
  `experiments/wide-sperner/residual_linkage_packet_census.py`
- Paired data:
  `data/wide-sperner/residual_linkage_packet_census_v1.json`
- Paired summary:
  `results/wide-sperner/residual_linkage_packet_census_v1.md`
- Reproduction:

      bash tools/uv-run python \
        experiments/wide-sperner/residual_linkage_packet_census.py

The JSON records the two exact fresh owner-applet scratch commands, wall
times (23.48 s and 17.67 s), and SHA-256 hashes of their full raw outputs.
The durable verifier is a cleaned consolidation of that driver. It was
syntax-checked but could not be rerun after promotion because the local
execution-approval quota was exhausted; this is stated explicitly rather
than presenting the promoted path as the already executed command.

## Proposed ledger changes

- Add `proved/agent`: Filter-Top Rigidity and its exact-chain corollary; a
  full/T1-stuck rank-one symmetric path has exactly `n-3` distinct third core
  fibers. Add the resulting dead-end guard: no rank-uniform bounded-core
  packet architecture for full rank-one sources.
- Add `proved/agent`: formal five-simple rank-two anatomy and Lemma 2.1;
  nonpositive bridge cores are exactly `(rk,supp)=(1,3)` or `(2,4)`, and the
  stuck-source entry into such a bridge is T2.
- Add `verified-computationally` in the exact 654+183 corpus scope: FS on
  613 full rank-one sources; R2E on 1,714 genuine rank-two stuck cores, with
  the counts above.
- Add the fixed-baseline collision diagnostic as a sharp obstruction to
  greedy local-packet assembly, not as a global residual-flow claim.
- No change to the MAIN CONJECTURE status.
