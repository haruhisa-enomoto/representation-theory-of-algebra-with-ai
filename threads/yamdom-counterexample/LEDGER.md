# Thread: counterexample to Yamagata's uniform dominant-dimension conjecture

Status: resolved (target `YamDom_k` refuted over every field by `hexagon:2612.03817v1` / `PALOMAR-2026-12-24-000158`; earlier external refutation 2026-10-07)
Active mode: none
Last updated: 2026-12-31T21:32:10+09:00 by Codex
Claim catalog: CLAIMS.md
Active state: none ([`ACTIVE.md`](ACTIVE.md) archived)

## All-field resolutions

[Claim 8](notes/2026-12-31-213210-every-finite-rigidity-length-over-split-local-symmetric-algebras.md) settles the local self-injective benchmark.
For any field and t≥1, a cyclic stable brick over a split local symmetric
algebra first has positive self-Ext in degree t. For **every** s≥2 there
is a connected split basic s-simple algebra with dominant dimension
t+1, simple grades zero once and t+1 otherwise, and first positive
regular dual Ext in degree t (proved/agent). Two simples are optimal.
The four-simple transfer can instead delay the dual Ext until 2t+2.

The [seven-simple construction](notes/2026-12-31-211939-seven-simples-and-unbounded-finite-dominant-dimension.md)
retains a fixed 1520-dimensional symmetric core over algebraically closed
fields.

`YamDom_k` is now refuted over **every field `k` (including all finite fields)** by [`hexagon:2612.03817v1`](https://hexagonmath.org/2612.03817v1) Theorem C and its Lean 4 formalization [`PALOMAR-2026-12-24-000158`](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-24-000158&version=1) (`Γ_k` has a connected non-self-injective block of infinite dominant dimension at a fixed finite simple count over every field `k`). Earlier (2026-10-07), the [OpenAI audit](../openai-homological-counterexample-audit/notes/2026-10-07-085615-consequences-and-repository-impact.md) refuted `YamDom_k` over `k = F₂(q,H₁,H₂)`, and `homological-implications:94` (`proved/agent`) gives unbounded *finite* dominant dimension at 9 simples over every field.

## Owner direction

On 2026-09-25 the owner explicitly resumed the full Yamagata refutation
campaign and requested an active goal. The goal is set. The renewed mandate
is in [`CAMPAIGN.md`](CAMPAIGN.md): obtain an unbounded family over one field
with a fixed number of simple modules. The former rank-two record hunt is a
benchmark, not a restriction on this campaign. Initial work investigates
long rigid resolutions over local self-injective algebras; other in-scope
constructions remain authorized.

Attack `YamDom_K` (Yamagata's uniform dominant-dimension conjecture) as a
dedicated counterexample campaign.  Owner approved the target and a new
thread on 2026-07-21, choosing it over other candidates after the
tau-Hochschild monomial round as the most search-friendly open hunt:
dominant dimension is a finite certified computation per candidate, with no
eventual-vanishing certificates needed at the discovery stage.

On 2026-08-07 the owner confirmed that the immediate frontier is the
**rank-two self-injective** case: find an indecomposable nonprojective module
rigid through degree three.  The `r=3` cyclic-cover module rigid through degree
four is a closed benchmark, not this target.  Exact temporary state is in
[`ACTIVE.md`](ACTIVE.md).

Later on 2026-08-07 the owner parked this campaign because the remaining
rank-two routes were hard relative to their expected value.  No witness was
found and the record remained `phi=3`. The September 25 instruction resumes
the campaign. The
precise final frontier is
[`notes/2026-08-07-203857-rank-two-hunt-parked-frontier.md`](notes/2026-08-07-203857-rank-two-hunt-parked-frontier.md).

### Campaign mandate

- **Exact target.**  Refute `YamDom_K` for some field `K`: exhibit, for a
  fixed number of simples `n`, connected nonselfinjective
  finite-dimensional `K`-algebras of arbitrarily large dominant dimension —
  a proven unbounded family, not a finite record list.  Exact formulation,
  scope, and known classes are owned by
  [`homological-implications:65`](../homological-implications/CLAIMS.md#65-yamagata-reduction-to-morita-algebras-and-uniform-finite-ext-tests):
  `d_K(n) = sup{domdim(A)}` over connected nonselfinjective algebras with
  `n` simples; `YamDom_K` asserts `d_K(n) < infinity` for all `n`.
- **Campaign shape.**  Record hunt first: search nonmonomial algebras with
  few simples (`n = 2, 3`) for dominant dimension beyond Marczinzik's
  optimal monomial bound `2n-2` (claim 65: monomial algebras satisfy the
  conjecture with that bound, so records must be nonmonomial).  Escalate
  records toward a parametric family with a proof of unboundedness.
  Uniform bounds proved for new classes are valuable progress, not
  completion.
- **Special event.**  A candidate whose dominant dimension exceeds every
  computational cutoff is an NC-relevant event: the Nakayama conjecture
  says infinite dominant dimension forces self-injectivity.  Treat such a
  candidate as a separate high-stakes object; certify (never assert from a
  cutoff) and report to the owner before any canonical claim.
- **Resolution standard.**  Refutation requires a family with a proof that
  `domdim` is unbounded at fixed `n` (or a certified single algebra with
  infinite dominant dimension, which would refute NC and supersede the
  target).  Records are `verified-computationally` with exact scope.  Use
  the canonical computational-counterexample package for durable records.
- **Resource and authority limits.**  Rust-QPA preferred, GAP/QPA oracle;
  established literature workflow.  Do not create another durable thread
  or broaden the target without owner approval.
- **Return conditions.**  Return on refutation, an NC-relevant certified
  event, a need for owner judgment, a precise obstruction after credible
  routes, or clearly diminishing expected value.

## Conventions

- `domdim(A) >= n` iff the first `n` terms of the minimal injective
  resolution of the regular module are projective; dominant dimension is
  left-right symmetric (claim 65, Marczinzik arXiv:1609.00588v1 lines
  130--151, 258), so either side may be computed.
- Candidates must be connected and not self-injective; both properties are
  part of the conjecture's scope and must be checked, not assumed.
- Primary sources: Marczinzik arXiv:1605.09634v3 (known classes, optimal
  monomial bound `2n-2` for `n >= 2`, Nakayama-corner and acyclic-corner
  classes; TeX locators in claim 65) and arXiv:1609.00588v1; Hu--Yin
  arXiv:2208.03464v1 lines 212--228 (open at that date).  1605.09634v3 and
  1609.00588v1 are already in `references/items/arxiv/`.

## Current theory map

The [archived September record and search details](notes/2026-12-31-211951-archived-september-records-and-search-boundaries.md) retain
the finite sweeps and the superseded research directions.

Before the arbitrary-length solution above, the record target at three simples was settled. [Claim 5](CLAIMS.md) gives
a 24-dimensional symmetric two-simple core over every field with a
two-dimensional six-periodic module whose first positive self-Ext occurs
at five. Its 30-dimensional endomorphism algebra has dominant dimension
six. This exceeds the monomial bound 2n−2. Standard reduced mirror
iteration adds vertices, and the parity compression of Claim 6 has an
early return. In contrast the graded pure-power covers have the exact
bound 2r−1 at r core vertices (Claim 2).

Mueller reduction (the campaign's working frame; Mueller's theorem as
stated in Marczinzik arXiv:1609.00588v1, `domdim End_A(M) = phi_M + 1` for
a generator-cogenerator `M`, `phi_M = inf{ r >= 1 : Ext^r(M,M) != 0 }`).
Every algebra with `n = 2` simples and `domdim >= 2` is `End_B(N)` for a
local algebra `B` and a generator-cogenerator `N` of size two, so the
`n = 2` case of YamDom splits into exactly two cells:

- (a) `B` local self-injective, `N = B + M`, `M` indecomposable
  non-projective: window `phi_M = inf{ i : Ext^i_B(M,M) != 0 }`;
- (b) `B` local non-self-injective, `N = B + D(B)`: window
  `W(B) = inf{ i >= 1 : Ext^i_B(D(B),B) != 0 }` (the only surviving Ext
  block; finite-stage first Tachikawa data).

The [characteristic-two families and twist bounds](CLAIMS.md)
and [quadratic local examples](notes/2026-09-25-192712-quadratic-copoint-rigidity-and-twist-obstruction.md)
do not lengthen this window. Cyclic modules over commutative local
self-injectives are excluded by the two-sided-ideal theorem after one
syzygy. The rank-two computation
and [earlier frontier](notes/2026-08-07-203857-rank-two-hunt-parked-frontier.md)
record the tested cells, including the simultaneous two-simple-core hunt
subsequently overtaken by Claim 5.

For non-self-injective local cores the 48-dimensional commutative
example of Böhmler–Marczinzik answers Marczinzik–Owens Q-ii affirmatively.
It has W=2, with all later Ext groups nonzero. Their commutative
self-injective example also settles Q-iii. The [ten-dimensional witness](notes/2026-07-21-135117-dim10-dual-regular-window-example.md)
and [higher-dimensional families](notes/2026-07-21-160727-dim14-basin.md)
in the July search concern Q-i. The original [landscape](notes/2026-07-21-141032-window-landscape-and-exclusions.md)
and [orbit and tensor obstructions](notes/2026-07-21-215908-orbit-covers-modulus-obstruction-trivext-reduction.md)
record the methods. A finite sweep gives no upper bound on W.

## Remaining scope

- The first local case and unboundedness at every simple count ≥2
  are settled for finite windows by Claim 8. Its periodic modules
  make no assertion about infinite rigidity.

- In the second case the existence of a local non-self-injective B with
  W(B)≥3 (Marczinzik–Owens Q-i) and the stronger proposed lower bound
  dim Ext²(DB,B) ≥ dim soc(_B B) · dim soc(B_B) when Ext¹(DB,B)=0
  remain separate issues. Radical cube zero is excluded for W≥3.
- The older two-simple trivial-extension return-time route is
  separate from Claim 8. The [Krah surface
  bound](../phantom-counterexample/CLAIMS.md#31-krah-surface-serre-orbit-return-bound)
  excludes the coherent-sheaf route recorded earlier.
