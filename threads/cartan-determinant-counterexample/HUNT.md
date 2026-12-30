# Autonomous binary rank-two Cartan hunter

Status: maintained operator and developer guide

The human-facing entry point is
`tools/hunt_cartan.sh`. It generates its own
numerical profiles and presentations; it does not require an owner-written
configuration file.

## Document contract

Keep this file as the concise, present-facing guide to the maintained hunter:

- its supported mathematical scope and exactness boundary;
- its public command-line interface;
- the current pipeline at stage level;
- outcome, checkpoint, reuse, progress, and logging semantics;
- the maintained code and record locations; and
- the policy for selecting a performance fixture.

Update existing sections in place when behavior changes. Remove superseded
wording in the same change.

Never append optimization history, dated performance narratives, old fixture
measurements, superseded schemas or cap policies, profile-by-profile census
details, or proofs of pruning theorems here. Put those in:

- [`CLAIMS.md`](CLAIMS.md) and linked notes for exact mathematical statements
  and evidence;
- [`LEDGER.md`](LEDGER.md) for the current mathematical frontier and active
  handoff;
- `results/cartan-determinant-counterexample/` for benchmark comparisons and
  certified finite-search summaries;
- `data/cartan-determinant-counterexample/` for machine-readable durable
  artifacts; and
- Git history for implementation chronology.

This document explains how the current system works, not how it evolved.

## Evidence identifiers in runner artifacts

The hunter writes identifiers such as `cartan-determinant-counterexample:44`
into certificates and compares them when validating cached rows. These
identifiers use the proof and counterexample catalogs at commit
`f8b425910`. In that catalog 44 is the syzygy-summand cycle criterion.
To resolve a stored identifier, read the corresponding heading in
`git show f8b425910:threads/cartan-determinant-counterexample/CLAIMS.md`
(or the proof catalog at the same revision). The mathematical references
below lead directly to the supporting notes.

## Supported search and exactness

The maintained autonomous hunter searches:

- split-basic algebras over `GF(2)`;
- exactly two simple modules;
- Cartan determinant `-1`; and
- global dimension at most the requested inclusive bound `G`.

An ordinary run is exhaustive inside its requested finite box. All
coverage-limiting guards default to unbounded. Internal optimization budgets
are completion-safe: exceeding one must fall through to slower exact work.

The public `--state-time-limit SECONDS` option is different. It deliberately
bounds the numerical arrow-state census, records unfinished scope as
`parked`, and cannot support a closure. Internal diagnostic guards follow the
same rule. A new guard may be added only if it is opt-in, names the unfinished
phase and counts, and cannot be mistaken for `closed`.

A negative box has only its recorded scope. In particular:

- `GF(2)` closure says nothing by itself about other fields;
- `gldim(A)>G` does not mean `gldim(A)=infinity`; and
- a partial, parked, or errored dimension is not a certified lower frontier
  for a minimal-counterexample screen.

Any screen using minimality must match the exact ordered universe already
closed by a contiguous validated predecessor frontier. Raising `G` can
invalidate a lower-dimensional minimality premise until those lower
dimensions are closed at the new bound.

## Running the hunter

Search all algebra dimensions from the natural rank-two lower endpoint `2`
through `40`, at global dimension at most `5`:

```bash
bash tools/hunt_cartan.sh \
  --max-algebra-dimension 40 \
  --max-global-dimension 5
```

Search one dimension with `--dimension D`. For a range, change the lower
endpoint with `--min-algebra-dimension D`; omitting it uses `2`.

The main public controls are:

| Option | Meaning |
|---|---|
| `--dimension D` | Search one exact algebra dimension. |
| `--max-algebra-dimension D` | Search every dimension through `D`. |
| `--min-algebra-dimension D` | Change the lower endpoint of a range. |
| `--max-global-dimension G` | Set the inclusive homological bound. |
| `--workers N` | Set spawned QPA verification processes; default `5`. |
| `--plan` | Print normalized scope and paths without creating a run. |
| `--status RUN_DIR` | Inspect a run without starting or resuming it. |
| `--run-dir RUN_DIR` | Override the deterministic scratch directory. |
| `--continue-after-candidate` | Continue after the first verified candidate. |
| `--verify-checkpoints` | Deeply audit saved profile artifacts on resume. |
| `--recompute-known` | Replay canonically closed boxes for development. |
| `--no-shared-cache` | Disable cross-request reuse for a deliberately fresh run. |
| `--state-time-limit SECONDS` | Opt into an incomplete numerical diagnostic. |

Run `bash tools/hunt_cartan.sh --help` for the complete current surface.

Every actual invocation first verifies the pinned clean QPA binding/source
checkout and then performs a small QPA smoke computation. Developers working
on the QPA boundary should also run:

```bash
uv run python tools/research_preflight.py --profile qpa
```

## Long-lived production hunt

The owner may keep the stable-checkout hunter running in a detached GNU
Screen session whose name matches `hunt` (currently `hunt_cartan`). Treat a
live hunt in that session as intentional production work, not as a stale
process.

Development continues in the main checkout without interrupting production.
Do not stop the screen hunt for theory or documentation work, routine
benchmarks, minor optimizations, or merely because its process is visible.
Avoid timing-sensitive benchmarks while it competes for the same machine;
small untimed correctness probes remain appropriate.

Interrupt production only when the owner asks, a correctness issue requires
it, or a tested optimization materially reduces a dominant end-to-end stage
enough to justify upgrading the stable checkout. For such an upgrade:

1. inspect and retain the exact command, working directory, Screen session,
   run directory, and log location;
2. send a normal interrupt and wait for the runner to flush its checkpoint
   and for every worker to exit;
3. finish the scoped tests and commit the main-checkout change;
4. advance the stable checkout to that tested commit without disturbing its
   virtual environment or scratch state;
5. restart the exact same command in the same Screen session; and
6. verify both the live process tree and fresh resumed progress or log output.

If the improvement does not clear that threshold, leave the stable checkout
and its hunt untouched. A conversation statement that an earlier invocation
was stopped is not evidence that a later visible process is stale; inspect
the current Screen session before acting.

## Exact pipeline

The implementation is layered so inexpensive exact restrictions precede
presentation and module computations:

1. **Numerical census.** Enumerate determinant-`-1` Cartan matrices, arrow
   states, radical-layer profiles, terminal-degree possibilities, and their
   exact rank-two symmetries.
2. **Profile and Route-1 screens.** Apply the current claim-backed radical
   layer, Betti, cyclic-trace, contraction, terminal-support, and recurrence
   restrictions, followed by exact coupled feasibility when needed. The [terminal Ext criterion](notes/2026-07-26-230201-rank-two-terminal-loewy-support.md)
   first uses the two projective Loewy orders to exclude the maximal-pd simple
   from the other simple's first syzygy; this constant-time profile test runs
   before the structural tensor screens. The [overlap criterion](notes/2026-07-28-210730-tensor-overlap-saturation-gaps.md)
   tests the all-degree tensor saturation gap and exact two-step saturation
   relay before solver construction, including its backward bound from a
   saturated following overlap; the [cubic transversality bound](notes/2026-07-29-094631-transverse-four-plane-cubic-overlap.md) sharpens that backward bound at a
   transverse cubic parent. The [line-child test](notes/2026-07-28-085844-all-degree-line-child-bounds.md) applies its source-oriented one- and
   two-step line-parent bounds and its odd-degree cyclic-defect refinement at
   the same stage; the latter also excludes the former P3208 special profile
   from finite global dimension. The [quartic contraction test](notes/2026-07-28-045113-injective-cubic-quartic-contraction.md) first applies the
   universal cubic-to-quartic total
   `h4(0)+h4(1)<=h3(0)h3(1)`, then its sharper opposite-cubic-line component
   and saturation bounds. The [P3109 obstruction](notes/2026-07-29-093043-p3109-global-dimension-five-exclusion.md)
   closes P3109 through global dimension five from terminal-filtration and
   transverse-four-plane bounds before homogeneous quotient construction.
   The [filtered syzygy test](notes/2026-07-27-134533-rank-two-kappa-capacity-and-flag-fibers.md) then applies all four filtered `kappa` capacities, arrow-family
   radical-landing bounds, and the all-degree projective-radical transition
   `beta_(n+1)<=rho beta_n` unconditionally, with no absent-summand selector.
   Its stronger all-degree syzygy-socle incidence rows are an exact opt-in
   benchmark stage and remain disabled in production. Use
   `tools/benchmark_cartan_route1_frontier.sh --syzygy-socle-incidence`
   only when measuring a selective implementation; the current comparison is
   recorded in the Profile/Route-1 benchmark manifest.
   The [terminal Ext criterion](notes/2026-07-29-061204-terminal-top-layer-socle-capacity.md) leaves exactly one terminal degree tuple for each possible finite
   global dimension and bounds each longer-projective predecessor by the
   filtered socle capacity of the terminal shorter projective.
3. **Homogeneous quotient construction.** Build the complete `GF(2)` flag
   cover through exact subspace orbits and stabilizer fibers, applying
   completion-monotone claim-backed gates before expensive child extensions.
   Large complete quadratic Grassmannians whose canonical bases fit in one
   packed integer use lexicographically ordered `uint64` keys. Chunked
   vectorized exact Gauss-Jordan reduction materializes each generator as a
   certified permutation. Orbit traversal retains compact classified flags,
   one Schreier parent per subspace, and compact orbit stacks; group-valued
   transporters are reconstructed only for stabilizer edges that are actually
   consumed. This preserves the same least representatives and exact
   stabilizers without caching one Python object per action edge. Large closed
   subgroup-stable subsets arising as target-constrained `(3,3)` quadratic
   graph fibers use the same packed representation after canonicality,
   duplicate, closure, and permutation checks. An action, rank, closure,
   permutation, group-order, or selected packed-route allocation failure is a
   loud operational error rather than an incomplete closure.
   Repeated linear actions on other small source spaces use complete value
   tables, with general exact image calculation for unsupported shapes.
   Every unequal pair of nontrivial arrow spaces first tries two coupled
   cycle/transvection generators; their exact full-product order is certified,
   and componentwise generators remain a completion-safe fallback. The
   `(3,3)` case uses its separately certified coupled pair.
   At every ordinary nonterminal degree, the next prescribed layer is passed
   into the current stabilizer-fiber construction. For each primary orbit,
   secondary subspaces whose universal next layer is too small are removed
   before their secondary orbits and child signatures are built. This subset
   is stabilizer-stable by equivariance, and the retained cover is exactly the
   cover that the following degree would otherwise obtain after discarding
   infeasible parents. Thus the runner does not retain an intermediate child
   frontier that the next iteration can only delete.
   In target-constrained quadratic graph fibers, exact residual ranks are
   accumulated along an ordered rollback search; a rank violation skips its
   whole descendant block while the full logical graph-map count remains
   charged and reported. Bipartite path extensions use their lexicographic
   coordinate embeddings directly: the disjoint residue classes and blocks
   already form a canonical reduced basis. Intersections of represented
   spaces are obtained by projecting the kernel of the concatenated basis
   columns, avoiding a transpose through the path-space ambient dimension. A
   zero component in a validated predecessor forces the whole next universal
   layer to zero. When each component has exactly one child choice, the
   product fiber is created directly after one exact stabilizer compaction,
   fixation check, and global orbit-stabilizer check.
4. **Filtered presentations.** Minimal homogeneous relations are
   reconstructed directly inside each
   small universal quotient-dual layer; the implementation does not first
   materialize the ambient path-space nullspace. After the exact relation
   counts and tail-slot count are known, claim-backed canonical orbit
   fingerprints may close a whole homogeneous orbit before ideal-template
   construction. The P9666 orbit-recurrence certificates (former Claim 56; see
   [`curation note`](notes/2026-10-07-080315-claim-catalog-curation.md)) currently supply 39 such P9666 recurrence
   closures; these are maintained certified shortcuts, not the preferred
   extension mechanism. A fingerprint mismatch continues to ordinary exact
   work.
   Adding a new certified shortcut does not by itself change the presentation
   schema: a previously complete exact cover remains valid, while an
   incomplete or parked cover is requeued by its ordinary outcome rules.
   Bump the schema only when the old encoded evidence or its validation
   semantics cease to be valid, not merely to force an optimization to rerun.
   For a residual orbit, before tail enumeration project the affine ideal
   rows to cyclic traces and quotient by their universal fixed span.
   If that span has rank `f`, `N` affine rows remain, and the total
   coefficient span has rank `d`, every specialized rank is at most
   `min(d,f+N)`; a strict cyclic-trace deficit closes the full raw tail cube.
   A miss continues to exact flatness and cyclic-trace tests and equal-ideal
   deduplication. Only residual tail-dependent rows are evaluated. In path
   coordinates, the
   fixed-span reduction runs independently in the certified homogeneous
   direct-sum blocks; any unsupported row shape falls back to the unrestricted
   exact reduction. After a universal trace miss, the runner first retains the
   final parameter basis whenever every flatness stage is linear. For each
   endpoint and module side it then computes the [minimal-relation socle test](notes/2026-07-27-003040-minimal-relation-socle-cycles.md)’s full relation-socle
   rank
   `rank([W T])-rank(W)-rank([L(W) L(T)])+rank(L(W))`, with `W=RI+IR`.
   Literal unit pivots leave three residual Boolean matrices. The runner
   enumerates only the parameters occurring in those residuals, and a
   positive exact minimum closes the complete flat family. This screen uses
   the whole defining-relation block rather than requiring one relation to
   remain a uniform witness.
   If the complete-linear rank screen misses, a sparse Boolean unit-pivot
   chart may reduce the annihilation channels of a tail-independent
   homogeneous relation symbolically. The same certificate separately builds
   all positive-context rows for `RI+IR` through the Loewy cutoff. It proves
   the proposed relation nonzero modulo that family either by transferring a
   constant-rank unit-pivot chart or by finding a fixed functional that
   annihilates every constant and tail coefficient of `RI+IR` while detecting
   the relation. The latter certificate remains valid when `rank(RI+IR)`
   varies. If every annihilation-channel residual is also forced by flatness,
   the [minimal-relation socle test](notes/2026-07-27-003040-minimal-relation-socle-cycles.md) and [terminal Ext criterion](notes/2026-07-26-230201-rank-two-terminal-loewy-support.md) close the whole raw tail cube as profile-mismatch or
   infinite global dimension before enumerating a tail. If no single relation
   works, the next exact optional screen takes a small endpoint block of
   uniformly minimal affine relations and asks whether each flat tail admits
   a relation whose channel image lies in `L(RI+IR)`. Such a relation is
   adjusted by an element of `RI+IR` to become arrow-annihilated without
   changing its minimal class. Over `GF(2)`, simultaneous failure is encoded
   with one independent annihilating dual per candidate; only `UNSAT` closes
   the family. The certificate records every candidate, its fixed source
   dual, the exact channel coordinates, and the provenance of every
   deduplicated `L(RI+IR)` column. It does not invent one uniform adjusted
   witness when the successful relation varies with the tail.
   Terminal flatness by itself is not a minimality certificate. A nonlinear
   flat locus, too many active residual parameters, unsupported charts,
   symbolic-budget exhaustion, solver timeout or `unknown`, and certificate
   misses fall through to another exact screen or the exact census; these are
   completion-safe optimization budgets, not coverage caps.
   The exact stagewise census retains a linear tail family as an ordered
   basis across successive degrees. Before expanding such a family at a
   general rank stage, it applies the fixed-chart linear kernel and the
   exact active/inactive nonlinear rank core. If the optional nonlinear
   reduction misses its work budget, span and coordinate-product fallbacks
   are streamed; they are not materialized as an input cube. The final true
   survivors are returned in the historical raw-assignment order.
   If the first nonlinear flat set has power-of-two cardinality and an
   injective coordinate projection, the census retains it as a Boolean ANF
   graph times its inactive linear fiber. Later tail coordinates are added as
   fresh parameters, and later prefix ranks enumerate only parameters
   occurring in the residual polynomial matrix. A later power-of-two flat
   locus is recharted the same way. A cardinality, projection, or explicit
   work-budget miss falls back to the streamed exact method and gives no
   closure. Terminal Boolean charts are materialized by a vectorized subset
   transform and restored to historical order by the same tail-bit
   permutation. This prevents both linear and nonlinear prefixes from
   becoming artificial memory or enumeration walls without changing exact
   coverage or deterministic traversal. The P9666 orbit-3 audit replaces its
   `2^25` degree-eight stream by `2^11` active assignments and its degree-nine
   condition by `2^8`; the complete `2^23` terminal family is recovered
   exactly.
   After the cheaper universal trace, relation-socle, and gauge screens, a
   costly residual tail family enters the automatic line recurrence screen based on the [coordinate recurrence test](notes/2026-07-30-015100-coordinate-arrow-rank-recurrence.md) and [filtered rank criterion](notes/2026-07-30-035446-filtered-ambient-rank-defects.md). It builds one exact Boolean chart for the complete flat
   family, constructs the symbolic quotient once, and then tests every
   affordable nonzero source-arrow functional at both vertices. Each test
   constructs the line module's two actual minimal projective covers and the
   three coordinate rank blocks. A uniformly positive exact rank lower bound
   proves `M | Omega^2(M)` on every flat tail and closes the orbit before the
   explicit census, filtered action, or QPA. Both source directions share the
   same quotient chart. The screen selects its own line; it does not consult a
   profile or orbit registry.

   The symbolic work limits are optimization budgets only. A family below the
   cost gate, an unsupported flat chart, excessive graph projection, a
   missing unit pivot, or a nonpositive rank bound is a typed miss and
   continues to the exact census. The [quadratic presentation method](notes/2026-07-30-092850-coordinate-module-quadratic-presentations.md) and controlled-depth or fixed-brick
   recurrences remain available for future automatic tiers, but production
   does not infer them from a failed line screen.
   Equality keys are computed in the exact quotient by the
   tail-independent ideal span. When a common fixed projection has the
   required rank, an exact graph chart supplies those keys; otherwise the
   implementation falls back to one canonical row reduction per tail.
   Canonical compact signatures, large ambient ideal bases, and annihilators
   are reconstructed lazily only when a downstream stage needs them. The
   exact vertex-fixing filtered action is induced on the same compact quotient
   and streamed directly into its connected components, with the ambient
   annihilator action retained as an exact fallback. The runner applies this
   quotient while its completion-safe finite action budget permits; beyond
   that budget it keeps the equality classes as singleton representatives and
   continues exact downstream work.
5. **Structural closure.** Apply positive grading, minimal-relation
   simple-summand certificates through the exact filtered-ideal quotient,
   reduced-presentation guards, and directly verified syzygy-module
   recurrence templates. In rank two, the [terminal Ext criterion](notes/2026-07-29-031759-degree-sensitive-simple-summand-exclusion.md) makes any forced simple
   summand in a second syzygy incompatible with finite global dimension; a
   relation-socle edge therefore closes without needing a cycle. The filtered
   relation template is validated once per orbit. The family screen retains
   each defining relation as its full affine base-plus-tail template and
   separately proves minimality modulo `RI+IR`; a miss falls through to the
   exact census. For every retained
   representative, the screen uses its exact truncated ideal basis and
   annihilator, constructs `RI+IR` through the cutoff, and computes the
   genuine defining-section image in `I/(RI+IR)`. Every channel batch carries
   its quotient dimension explicitly, so independent arrow-product channels
   occupy disjoint coordinate blocks.
   For a large representative family, a fixed deterministic pilot evaluates
   both the exact grading/quadratic screen and the exact relation-socle screen
   on the same representatives, then places a strongly dominant screen first
   for the remaining representatives. Every miss still runs the other screen,
   so scheduling changes cost but not coverage or residual order. The selected
   order and pilot counts are recorded with the orbit.
6. **Bounded homology.** Reconstruct every residual algebra in QPA and compute
   right-simple minimal Betti multiplicities far enough to decide the bound.
7. **Candidate boundary.** Independently recheck any terminating residual
   presentation before reporting a candidate.

The proof and exact hypotheses of every mathematical screen belong in
[`CLAIMS.md`](CLAIMS.md) and its evidence notes. A screen miss is never
negative mathematical evidence: it continues to the next exact stage. A
template learned from one presentation is only a proposal; every target
module is reconstructed and its recurrence is checked directly in QPA.

The module convention is right modules, paths multiply left-to-right, and the
Cartan rows are target vertices while columns are projective source vertices.
QPA owns quotient-algebra, module, syzygy, resolution, and homological
computations as required by
`docs/COMPUTATIONS.md`.

## Outcomes and failure behavior

At profile and dimension level, the important states are:

- `closed`: every object in the recorded finite scope was excluded;
- `candidate`: a concrete presentation passed the finite-global-dimension
  boundary and independent candidate recheck;
- `parked`: an explicit caller-selected coverage guard stopped exact work; and
- `error`: malformed state, unsupported input, solver disagreement, or an
  operational failure.

Ordinary exact runs have no route to `parked`. An operational error is
checkpointed and stops the invocation loudly. Repeating the same command
automatically discards that error row and retries it; there is no retry flag.

The runner stops at the first verified candidate by default.
`--continue-after-candidate` completes the remaining finite box.

## Resume and reuse

The default run directory is deterministic under
`.research-scratch/cartan-determinant-counterexample/`, and a run lock prevents
concurrent writers. Repeating the same command resumes that directory.
Each profile artifact is written atomically. The much larger manifest and
reports are flushed when `128` completed profiles accumulate or, at the next
profile completion, `5` seconds have elapsed. They are also flushed
immediately on a candidate, error, computed-dimension boundary, campaign
boundary, or clean interruption. Thus Ctrl-C repeats at most unfinished work
inside the active profile. During a deep compact-cover audit, each completed
homogeneous-orbit audit is saved atomically beside the source artifact and is
reused after interruption; the cache is tied to that artifact's profile, byte
size, and modification time. The exact homogeneous-prefix cover audit has its
own checkpoint and progress stage after the orbit cover, so an interruption
after the terminal orbit does not silently replay that expensive prefix
calculation. First-time presentation construction still restarts the active
profile. An abrupt process kill can leave the final bounded batch absent from
the manifest; the normal shared cache can reimport its published rows, while
a deliberately cache-free run may recompute that batch. Live `--status` reads
the last flushed manifest, so it can lag by as many as `127` completed
profiles while one long current profile is still running.

Atomic JSON checkpoints are encoded directly into their temporary file and
then renamed; the writer does not first materialize the complete indented
JSON string in memory. This is essential for exact presentation profiles
whose reconstructed cover may contain millions of representatives.

The current presentation schema stores that cover as an exact compact replay
certificate. Each terminal orbit retains the homogeneous signature and
stabilizer data needed to reconstruct its filtered-action classes, an exact
aggregate partition for the defining-section screens, and individual rows
only for the sparse representatives that reach the later QPA boundary. It
does not serialize the potentially enormous list of terminal flat-tail
integers: the exact staged census, terminal count, and all downstream
partitions remain in the certificate, and a deep audit reconstructs the
terminal tails before accepting them. It likewise does not duplicate the
pre-QPA classes as per-representative theory rows or flatten orbit rows again
at the profile level. The audit reconstructs equality classes,
filtered-action components, screen order, and the complete partition before
accepting the sparse rows. Thus compact means reconstructible, not sampled or
capped. Increasing `G` preserves the compact pre-QPA cover and
bound-independent sparse theory rows, then reruns only the sparse bounded-QPA
rows.

The search itself remains exact and uncapped, so an unusually large active
profile may still require substantial resident memory while its cover is
being constructed. The mandatory post-generation replay audit reports its
orbit and representative progress through the same live progress interface.
If that audit rejects a newly written payload, the runner moves the rejected
payload to a timestamped `*.invalid-*.json` sidecar and records both its path
and the available diagnostics in the operational-error artifact.

Normal resume trusts a completed dimension without a rescan only when the
dimension row and every normalized profile closure carry their current
validation epochs. Together these bind the run, census, profile-result,
Route-1, and presentation schemas; the dimension epoch also covers an empty
profile census. A schema change therefore performs a one-time deep validation
and requeues stale artifacts before restoring the no-rescan fast path.
Otherwise normal resume does not rescan every artifact or republish the full
run to the shared cache. Use `--verify-checkpoints` only for an intentional
repeated deep audit.
Candidate and parked artifacts are reusable only when their Route-1 survivor
payload has the current numerical schema; otherwise the profile is
recomputed. This prevents a stronger numerical theorem from being bypassed
by an older presentation checkpoint.

Different requests share validated reusable work through:

```text
.research-scratch/cartan-determinant-counterexample/shared-cache-v4-gf2-r2/
```

Every coverage guard and completion-safe action budget is part of the cache
namespace, so a capped diagnostic cannot contaminate an ordinary exact run.
Admitted profile results use two immutable filename kinds:

- `presentation` contains a presentation/QPA payload and is eligible for
  same-bound reuse; a validated complete cover is also eligible for
  cross-bound reuse; and
- `route1-bound` contains positive solver or exact cross-check work without a
  presentation payload and is eligible only at the same bound.

Same-bound lookup accepts either unambiguous kind. Cross-bound lookup examines
only presentation filenames, so it does not open bound-specific Route-1 files
that cannot be reused. If both kinds exist for one profile and bound, the
entry is treated as ambiguous and recomputed. Zero-solver theorem and
prescreen closures are deliberately recomputed: their exact computation is
cheaper than publishing, finding, parsing, copying, and validating a cache
file.

Consequently:

- increasing the maximum algebra dimension reuses the certified frontier,
  numerical censuses, and cache-admitted costly same-bound profile results;
- increasing `G` reuses the numerical census and bound-independent complete
  presentation covers;
- bound-dependent Route-1 terminal data and QPA resolution depth are
  recomputed at the new `G`; and
- an earlier finite candidate is rechecked rather than silently inherited.

Current run manifests use the v2 contract and the shared cache uses v4.
Earlier shared-cache layouts are not migrated or consulted by the default.

Use `--plan` to see the exact default run path before launch. A custom path is
also possible:

```bash
bash tools/hunt_cartan.sh \
  --dimension 29 \
  --max-global-dimension 5 \
  --run-dir .research-scratch/cartan-determinant-counterexample/my-d29-g5
```

Then inspect it with:

```bash
bash tools/hunt_cartan.sh --status \
  .research-scratch/cartan-determinant-counterexample/my-d29-g5
```

## Progress, logs, and workers

`--progress auto` uses width-aware `tqdm` bars on an interactive terminal and
plain stage changes plus heartbeats when redirected. Progress is written to
standard error; the final JSON summary remains on standard output. Slow
census, cache, checkpoint-audit, orbit, stabilizer, graph, tail, action,
representative-screen, and QPA phases report their own stage or live counters.
Potentially long stages announce themselves before their first unit of work.
Counted stages also report terminal counters; plain output and the default log
record starts, restarts, and completions while suppressing intermediate
high-frequency updates.

Choose `--progress tqdm`, `plain`, or `off`, and change heartbeat frequency
with `--progress-interval SECONDS`.

Every actual run appends a rotating Loguru log by default at:

```text
RUN_DIR/logs/hunt.log
```

Use `--log-file PATH` to override it or `--no-file-log` for a deliberately
log-free timing run. `--plan` and `--status` create no log.

Only independent QPA verification jobs enter the spawned process pool.
Numerical census, Route 1, presentation construction, and deduplication remain
sequential. The parent alone writes checkpoints and preserves deterministic
representative order. `--workers 1` is the simplest debugging or
low-resource setting.

## Run records and canonical promotion

Each scratch run contains:

- `manifest.json` for resumable state;
- `summary.json` and `summary.md` for outcomes;
- `logs/hunt.log` for execution history;
- `candidates/*.json` for immediate candidate checkpoints; and
- `dimension-D/` census and per-profile certificates.

These files do not modify canonical mathematical state. Promote an audited
finite result separately to `results/` and `data/`, and update the claim
catalog or ledger only to its established evidence level. A genuine
counterexample additionally requires the note, machine-readable certificate,
and independent verification program specified in
`docs/COMPUTATIONS.md`.

## Maintained implementation

The principal code boundaries are:

- [`lib/cartan_campaign/__main__.py`](../../lib/cartan_campaign/__main__.py):
  public argument parsing;
- [`lib/cartan_campaign/runner.py`](../../lib/cartan_campaign/runner.py):
  orchestration, outcomes, checkpoints, cache reuse, and candidate boundary;
- [`lib/cartan_campaign/census.py`](../../lib/cartan_campaign/census.py) and
  [`route1.py`](../../lib/cartan_campaign/route1.py): numerical and coupled
  profile stages;
- [`lib/cartan_campaign/presentations.py`](../../lib/cartan_campaign/presentations.py):
  homogeneous and filtered presentation pipeline;
- [`lib/cartan_campaign/compact_cover.py`](../../lib/cartan_campaign/compact_cover.py):
  exact reconstruction and audit of compact presentation checkpoints;
- [`lib/cartan_campaign/progress.py`](../../lib/cartan_campaign/progress.py)
  and [`cache.py`](../../lib/cartan_campaign/cache.py): operational support;
  and
- [`lib/cartan_rank_two/filtered_family.py`](../../lib/cartan_rank_two/filtered_family.py):
  symbolic Boolean flat-family and defining-relation certificates; and
- [`lib/cartan_rank_two/`](../../lib/cartan_rank_two/): reusable exact
  rank-two linear, orbit, flag, tail, and structural algorithms.

Reusable logic belongs in these libraries with focused tests. One-off
mathematical probes belong in `experiments/cartan-determinant-counterexample/`;
disposable profiling belongs in `.research-scratch/`. Do not duplicate QPA
algebra or module algorithms in Python glue.

## Performance work

Use two complementary lanes:

- **Profile/Route-1** for numerical enumeration, claim-backed profile screens,
  and exact feasibility before presentations; and
- **Presentation/QPA** for homogeneous construction, filtered tails, action
  quotienting, structural closure, and QPA fallback.

Measure only the lane a change affects unless it crosses their boundary or
changes shared orchestration. Use the smallest natural complete deterministic
workload that still reaches the changed stage at representative scale; never
pad, duplicate, or arbitrarily sample a cover to manufacture a duration.
When an optimization bypasses a fixture or makes it unrepresentative, preserve
that comparison as an achievement and advance only that lane.

A homogeneous-construction fixture may end at an exact natural degree
boundary when every profile-compatible branch at that degree is included and
every earlier omission is certified closed or nonextendable. Such a fixture
must record the boundary explicitly, must not use a work cap or sample, and
must say that its completeness is stage completeness rather than a profile
closure. The downstream/QPA lane remains responsible for a complete terminal
cover and all later stages.

Current fixture definitions, commands, counts, and measurements live in:

- [`cartan-route1-benchmark-frontier.md`](../../results/cartan-determinant-counterexample/cartan-route1-benchmark-frontier.md);
  and
- [`cartan-hunt-presentation-qpa-benchmark-frontier.md`](../../results/cartan-determinant-counterexample/cartan-hunt-presentation-qpa-benchmark-frontier.md).

The selection policy and practical duration ceiling live in
[`THEORY-PROGRAM.md`](THEORY-PROGRAM.md). Do not copy their evolving frontier
or timing history into this guide.
