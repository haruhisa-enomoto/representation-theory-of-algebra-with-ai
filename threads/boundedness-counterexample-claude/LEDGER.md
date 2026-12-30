# Thread: boundedness counterexample, independent claude campaign

Status: parked / legacy (parked by owner 2026-07-24; superseded — unrestricted and finite-pd Boundedness both refuted over every field)
Active mode: none; superseded by all-field refutations
Last updated: 2026-12-30 (all-field refutation sync; prior work 2026-10-07)
Claim catalog: CLAIMS.md
Active state: none

The former route summary, campaign mandate and per-route opportunity list
are in the
[ledger history](notes/2026-10-07-081224-ledger-history-before-compaction.md).
Former claim numbers are mapped in the
[catalog curation note](notes/2026-10-07-081214-claim-catalog-curation.md).

## Audited external & December 2026 resolutions

Both **unrestricted Boundedness** (`hexagon:2612.03817v1` Theorem C / `PALOMAR-2026-12-24-000158`, `basic(S_k ⊕ M_k)` over every field and every nonzero commutative ring; earlier `F₂(q,H₁,H₂)` witness in the [Oct 7 audit](../openai-homological-counterexample-audit/notes/2026-10-07-085615-consequences-and-repository-impact.md)) and **finite-pd Boundedness** ([`boundedness-counterexample:84`](../boundedness-counterexample/CLAIMS.md#84-finite-pd-boundedness-fails-over-every-field), `proved/agent`, 2026-12-02) are now refuted over **every field (including all finite fields)**. This thread is retained as a legacy historical record for its finite-stratum exclusions in `CLAIMS.md`.

## Owner direction

- This is an independent Boundedness counterexample campaign beside
  [`boundedness-counterexample`](../boundedness-counterexample/LEDGER.md).
  The owner directed it to read that thread's results and reuse its code
  where useful, but to choose search directions independently. It must not
  edit the sibling thread or its data, results or experiments; shared `lib/`
  code may be reused and extended compatibly.
- On 2026-07-24 the owner parked this campaign after interrupting the run.
  The interrupted run records no mathematical conclusion. Do not resume
  without new owner direction.
- Target when active: a certified Artin algebra `A` and basic module `U`
  with `Ext^{>0}(U,U)=0` and `|U|>|A|`, given by a concise note, a
  machine-checkable certificate and a small verifier. A finite Ext check is
  discovery evidence only unless finite projective dimension, proved
  periodicity or finite syzygy closure certifies all positive degrees.

## Conventions

- Modules are finitely generated right modules (Enomoto,
  arXiv:2301.13498v2, TeX lines 999–1001). Self-orthogonality includes all
  cross groups; modules are made basic before counting. One fixed-algebra
  witness refutes the universal conjecture.
- The two-loop subspace hosts, the open three-generator hosts and the term
  "exotic" are defined at the top of [CLAIMS.md](CLAIMS.md).

## Current theory map

**Protections in force.** Enomoto: `U^perp` with finitely many
indecomposables forces `|U|<=|A|`, so representation-finite algebras satisfy
BC. Local exclusions [`proj-inj:9-11`](../proj-inj/CLAIMS.md). The sibling
thread's proved classes. The two-term and `tau`-rigid stratum is closed by
g-vector independence; gentle algebras are closed by the surface model
(Amiot–Plamondon–Schroll, as used by Liu–Zhou, arXiv:2302.12502);
Fg/support-variety classes are closed; commutative `m^3=0` local rings are
protected in the Huneke–Şega–Vraciu style, so a commutative hunt starts at
`m^4!=0`, non-Golod, non-complete-intersection. In this thread: finite-pd
witnesses need at least two simples (claim 1); strongly connected
radical-square-zero algebras satisfy BC (claim 2); split local `J^3=0`
algebras with `a^2<4b` satisfy BC (claim 13).

**Reductions.** Gram identities constrain dependent finite-pd classes
(claim 3). Corner and node-gluing transfers only relocate certificates
(claim 4). Projective-injective summands are free, so over a two-simple
non-self-injective host of dominant dimension at least one a
self-orthogonal pair of non-projective modules is a witness (claim 5).
Witnesses containing all projectives, or all injectives, are exactly ARC or
opposite-ARC refutations; over a local algebra the Boundedness-specific case
is a pair of non-projective non-injective modules, and self-injective local
Boundedness is equivalent to Tachikawa II (claim 6). One exotic
self-orthogonal indecomposable over a split local algebra, or a compatible
pair with one exotic member over a split two-simple algebra, gives a
counterexample after one tensor square (claim 7). Galois folding is
equivalent to the split-local pair problem (claim 8).

**Exotic End-residue frontier.** Galois-conjugate-pair witnesses are fully
visible to `GF(2)` computations (claim 9). Over the 42 two-loop subspace
hosts with cutoff 4 or 5, exotic `Ext^1`-rigid modules have top and socle of
dimension at least two (claim 10) and do not occur through `GF(2)`-dimension
12 (claim 11). `Ext^1`-rigid cyclic non-projective modules exist (claim 12),
but none of the 2,265 measured cyclic quotients is all-degree
self-orthogonal.

**Three-generator radical-cube-zero local hosts.** Hosts with `a^2<4b` are
protected (claim 13). For `a=3`, no Loewy-length-two module is rigid
(claim 14); the hom ladder caps the socle and top of every all-degree
self-orthogonal module (claim 15); a counterexample has no projective or
injective summand, and Tachikawa I holds in degrees at most two (claim 17).
Over the 329 open `GF(2)` hosts, dimensions at most five are closed and
dimension six allows only the shape `(2,3,1)` with `b=2`; for `b=1` the
first possible dimension is eight (claim 16). The remaining habitat is
Loewy-length-three modules of dimension at least six over these hosts,
including the eventually periodic branch at `b=2`. Periodic tails have
constant tops and are socle-tight, and `b=1` has no periodic tails
(section 3.25 of the
[GF(4) queue note](notes/2026-07-22-112222-gf4-queue-alternating-tower-verdict.md)).

**Closed exploratory directions** (bounded scopes only):

- `B(p,q)` global-dimension-two full-kill hosts: subsumed by
  [`boundedness-counterexample:14`](../boundedness-counterexample/CLAIMS.md#14-boundedness-in-rank-at-most-two-and-global-dimension-at-most-two).
- Gendo-quantum hosts: strictly directed `Ext^1` wall and no pairs in the
  closed scopes ([note](notes/2026-07-22-010144-gendo-strata-and-directed-wall.md)).
- Coupling engineering over truncated maximal annihilators: `Ext^1` floors
  and growing higher Ext ([note](notes/2026-07-22-000305-coupling-design-closure.md)).
- Kronecker-return End-residues are trivial; Kronecker point modules are
  never rigid ([note](notes/2026-07-21-234709-exotic-rigidity-frontier.md)).
- Deep string algebras: certified strings are projective or injective in the
  [recorded scopes](../../results/boundedness-counterexample-claude/string-module-hunt.md);
  bands are periodic and so never self-orthogonal
  ([`boundedness-counterexample:34`](../boundedness-counterexample/CLAIMS.md#34-a-self-orthogonal-module-with-a-stable-twisted-return-is-projective)).
- Quantum-necklace hosts over `GF(101)`, tensor-word capacity round 3, the
  v2-transport third-partner routes (including the `GF(4)` partner route
  through dimension six) and the codimension-two bounded-Betti sector: all
  negative at their recorded scopes (GF(4) queue note, sections 3.7, 3.8,
  3.14 and 3.19).

## Durable claims

[CLAIMS.md](CLAIMS.md) has 17 entries: general reductions (1–8), exotic
End-residues over two-loop local hosts (9–12), and split local
radical-cube-zero hosts (13–17).

## Current opportunities

Recorded at parking; none is authorized until the owner resumes the
campaign.

- Three-generator hosts: the dimension-6 shape `(2,3,1)` and dimension-7
  strata at `b=2`, the `b=1` sector from dimension 8, and a structural kill
  of the periodic branch at `b=2`. The interrupted scripts are under
  `experiments/boundedness-counterexample-claude/three-loop-*`.
- Exotic-rigid dimension 14 over the two-loop hosts needs a new mechanism or
  a much cheaper orbit kernel.
- Prove the all-degree cyclic obstruction: a cyclic non-projective module
  over a split local algebra has some nonzero positive self-Ext. It would
  remove every exotic shape with top layer one in all dimensions.
- Gendo hosts: does dominant dimension two force self-orthogonal
  non-projective modules into an exceptional-sequence order?
- Record End-residues of every certified self-orthogonal module found in
  either thread; one exotic example is decisive by claim 7.
- Commutative backup: short local rings with `m^4=0` beyond the protected
  range.

## Corrections and durable obstructions

- The five-dimensional local module once recorded here (former claim 10) is
  the injective cogenerator `D(Γ)`, which is self-orthogonal for every
  algebra. Its pair with `Γ` is blocked by the first Tachikawa condition.
- Galois folding is an equivalence with split-local pairs, not an escape
  from them (claim 8, corrected 2026-07-22).
- The `Ext^1` version of the noncommutative Jothilingam statement is false
  (claim 12); do not prune by `Ext^1`-rigidity of cyclic modules.
- Runs interrupted at parking (dimension-6 and dimension-7 strata, the
  `b=1` three-top sector, the deep sieve census) are not certified results.
