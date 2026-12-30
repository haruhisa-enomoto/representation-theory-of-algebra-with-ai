# Program: rank-two theory harvesting for the Cartan hunt

Status: active
Started: 2026-07-26T19:49:55+09:00 by owner direction

## Territory and objective

Develop exact mathematical restrictions and techniques for split-basic
rank-two determinant-`-1` algebras that materially reduce the autonomous
counterexample hunt. Examples include:

- uniform exclusions such as `gldim(A)>G` for every algebra in a broad
  rank-two class;
- necessary Cartan, arrow, radical-layer, relation, Betti, syzygy, or
  terminal-degree constraints;
- automatic positive classes or infinite-global-dimension certificates; and
- exact reductions that avoid presentation enumeration or QPA resolutions.

The program may use focused computation to discover, falsify, measure, or
validate a theoretical restriction. Every proved reusable restriction should
be integrated into the maintained runner when it gives a genuine end-to-end
gain, with exact provenance and artifact validation.

## Scope and exclusions

- The mathematical scope is rank two. A result may hold in greater
  generality, but work is selected for its value to the rank-two runner.
- The active counterexample campaign prioritizes theoretical constructions. A
  verified counterexample completes this supporting program as well.
- Routine progression through successive algebra dimensions or
  global-dimension bounds belongs to the autonomous runner and is not the
  foreground program.
- Prefer exact screens whose hypotheses, witnesses, and certificates are
  discovered from each incoming profile or presentation. Profile-specific
  calculations are useful as discovery and regression fixtures, but extending
  a fingerprint registry one orbit at a time is not a foreground objective.
- Historical partial dimension-24 and dimension-25 profile frontiers are
  evidence and discovery material, not trusted pruning authority. The runner
  checks partial profiles independently. The [corrected binary frontier](../../results/cartan-determinant-counterexample/rank-two-gf2-gldim5-through-dimension35-corrected.md) gives the completed binary exclusion through dimension 35. A later dimension does not
  authorize minimal-counterexample pruning until every predecessor has a
  current validated closure.
- A bounded computation is not a theorem outside its recorded field,
  dimension, and global-dimension scope.
- Do not optimize a cheap startup or import stage at the expense of the
  measured end-to-end workload.

## Working method

1. Audit the present rank-two claim catalog, proof notes, runner screens, and
   measured cost distribution.
2. Maintain a ranked inventory of plausible exact restrictions, including the
   mathematical obstacle and the runner stage they would remove.
3. Attack the highest expected-value restriction seriously; use small exact
   computations to reject false generalizations early. When a profile-specific
   calculation succeeds, first ask whether its witness search and certificate
   can become a completion-safe automatic screen.
4. Record coherent proofs, refutations, reusable obstructions, and certified
   calculations in normal thread notes and results.
5. Promote only the strongest durable nonredundant statements to
   `CLAIMS.md`, and update the ledger and runner together at a canonical
   checkpoint.
6. Benchmark a runner change only on the complementary lane it affects:
   Profile/Route-1 or Presentation/QPA. Run both only for a cross-boundary or
   shared-orchestration change.
7. When the optimized code bypasses a benchmark's target stage or makes the
   fixture too short to remain representative, preserve it as an achievement
   record and advance only that lane to a harder deterministic fixture. Use
   the current implementation as the new baseline. Choose the smallest harder
   natural complete fixture that still exercises the target stage. A
   `120--130`-second fixture is acceptable; treat roughly `180` seconds as a
   practical ceiling, not a target. Never pad, duplicate, split solely by
   runtime, or sample a cover merely to hit a duration. The operational
   benchmark frontier is separate from the certified mathematical frontier.
8. Before implementing a change whose affected mathematical stratum lies
   materially outside the current fixture, advance that lane to the smallest
   natural fixed cover that exercises the new stratum at a representative
   scale. Do not substitute an arbitrary sample.
9. A theorem for minimal counterexamples may become an exact pruning screen
   only after matching its notion of minimality to a contiguous certified
   search prefix. Record the field, rank, determinant and global-dimension
   universe, the ordering, and the predecessor frontier. A parked or
   incomplete earlier box disables the screen. Keep these certificates
   distinct from universal necessary conditions.

## Current restriction inventory

- Integrated: the [cyclic trace test](notes/2026-07-27-134533-zeroth-hochschild-cyclic-trace-screens.md)’s arbitrary-field quadratic profile inequality,
  unique-arrow `J^4=0` propagation, and exact binary rotated-incidence prefix
  screen, together with its tail-aware quartic prefix bound before quartic
  child enumeration; the [overlap criterion](notes/2026-07-28-210730-tensor-overlap-saturation-gaps.md)’s tensor-product, all-degree saturation-gap,
  exact two-step saturation relay, and gap-forced backward saturation
  screens; the [quartic contraction test](notes/2026-07-28-045113-injective-cubic-quartic-contraction.md)’s strict transverse cubic backward bound and full opposite-cubic
  contraction,
  outer-wedge, and sharp `(2,3,2)` profile bounds; the [quartic contraction test](notes/2026-07-28-045113-injective-cubic-quartic-contraction.md)’s injective
  cubic-to-quartic contraction, complementary opposite-cubic-line capacity,
  and sharp three-by-two cubic hyperplane threshold; the [line-child test](notes/2026-07-28-085844-all-degree-line-child-bounds.md)’s
  transversality-free component and coupled-total bounds after every line
  child, its cyclic-defect refinements on both sides of every even layer,
  and its source-oriented
  full-product and line-cap bounds two degrees later;
  the [transverse line collapse](notes/2026-08-01-093450-all-degree-transverse-line-collapse.md)’s all-degree transverse line collapse of the coupled one-step
  total after every line parent;
  the [two-state transition theorem](notes/2026-07-28-041042-complete-two-by-two-quartic-transitions.md)’s complete two-by-two cubic/quartic transition, cyclic-trace
  obstruction, degree-seven termination, and arbitrary-`X`
  tensor-ceiling cyclic-core propagation when the opposite arrow space is
  two-dimensional; the [filtered syzygy test](notes/2026-07-26-221115-rank-two-filtered-second-syzygy-capacity.md)’s general self-summand screen, degree-two Betti
  floors, all four unconditional filtered outgoing-arrow `kappa` upper
  capacities, arrow-family radical-landing capacities, the all-degree
  projective-radical Betti transition, and
  degree-two partial-prefix and terminal minimal-relation valuation blocks;
  higher-degree blocks only when their minimality modulo `RI+IR` is certified
  independently; the [single-jump action](notes/2026-07-27-223141-single-jump-gauge-transitivity-and-p7-closure.md)’s exact single-jump
  gauge-transitivity closure; the exact interval/gcd
  feasibility prescreen; the [terminal Ext criterion](notes/2026-07-28-210601-rank-two-terminal-ext-diamond.md)’s consecutive simple projective dimensions,
  terminal Ext diamond, degree-sensitive simple-free syzygies and degree-one
  profile inequalities, opposite-corner lower
  bound, and singularity of every nonzero top-layer quotient; the [cyclic trace test](notes/2026-07-27-134533-zeroth-hochschild-cyclic-trace-screens.md)’s
  later universal coefficient-span and exact
  per-tail cyclic-trace screens; and the [minimal-relation socle test](notes/2026-07-27-003040-minimal-relation-socle-cycles.md)’s full minimal-relation
  simple-summand certificate. On a complete linear flat chart the production
  screen now retains the flat parameter basis and evaluates the full
  `rank([W T])-rank(W)-rank([L(W) L(T)])+rank(L(W))` formula by literal-unit
  residuals, enumerating only parameters that occur in those residual
  matrices. This generic screen closes all 47 terminal P14184 homogeneous
  orbits, accounting for `138,412,032` flat tails with at most five active
  residual parameters. The [minimal-relation socle test](notes/2026-07-27-003040-minimal-relation-socle-cycles.md) also retains its symbolic filtered-family form
  with either a separate exact `RI+IR` rank transfer or a candidate-local
  fixed coefficient dual proving a nonzero quotient class, followed by its
  exact small-block `W=RI+IR`-adjusted candidate cover with binary
  dual-incidence `UNSAT`.
  The quadratic profile inequality runs before
  Route-1 solver construction, and the exact intersection runs on each
  degree-two parent before degree-three extension. Before each later
  homogeneous child extension, the partial relation-capacity screen uses only
  its automatically minimal degree-two section unless a stronger section has
  an independent certificate. The [terminal Ext criterion](notes/2026-07-26-230201-rank-two-terminal-loewy-support.md) screen is followed by the universal HH0
  screen, the exact flat-tail census, and the per-tail HH0 screen. Exact
  component-orbit/stabilizer fibers avoid materializing product choices, and
  rank-only next-space formulas avoid unnecessary intersections. The [syzygy recurrence criterion](notes/2026-07-27-013818-shallow-syzygy-recurrence-screen.md)
  drives a bounded
  module-template harvester before the per-presentation homological fallback:
  one syzygy-summand graph proposes every cycle rotation, and each target
  receives its own exact module reconstruction and direct self-recurrence
  test. Every cap or miss continues to the reduced Saorín guard, adaptive
  simple chains, fixed `(1,4)` module, skipped branch, and bounded GSZ.
  Learning is orbit-local, with a size-four promoted profile bank requiring
  two successful transfers. The residual-amortization gate replays inherited
  templates first, requires three unresolved rows for a new harvest, and
  stops after a zero-transfer harvest. Residual GLPK infeasibilities are
  first audited by exact rational LP; a rational miss or operational failure
  continues to one persistent exact Z3 session per lead runner.
- Integrated generic symbolic screen: the [coordinate recurrence test](notes/2026-07-30-015100-coordinate-arrow-rank-recurrence.md) and [filtered rank criterion](notes/2026-07-30-035446-filtered-ambient-rank-defects.md) now drive an automatic
  binary line-module recurrence search. On a sufficiently costly residual
  tail family, the runner constructs one exact Boolean flat-family quotient
  chart, tests every affordable nonzero arrow functional from both vertices,
  constructs its two actual projective covers, and applies the exact
  three-block rank bound. A positive bound closes the complete flat family
  without a Krull--Schmidt decomposition. Both directions reuse the same
  quotient chart. Unsupported charts, work-budget exits, missing unit pivots,
  and nonpositive bounds are typed misses and continue to the ordinary exact
  census. P9666 orbit 35 is the maintained positive regression fixture, not a
  production fingerprint. The [quadratic presentation method](notes/2026-07-30-092850-coordinate-module-quadratic-presentations.md) remains available for more general
  coordinate modules, and the [filtered rank criterion](notes/2026-07-30-035446-filtered-ambient-rank-defects.md)’s controlled-depth continuation remains a
  possible later generic tier rather than part of this first automatic screen.
- Proved structural transport criterion: the [terminal core transport](notes/2026-07-30-073437-terminal-core-recurrence-transport.md) preserves recurrence
  multiplicity across a terminal modification when both syzygies have a
  common quotient core, the same liftable subspace, and all maps back to the
  coordinate module factor through that core. In coordinate blocks the
  practical equality is
  `Delta rank(T)=Delta rank(C)+Delta rank(D)`. A common algebra quotient alone
  supplies none of the required syzygy data.
- Exhausted as a formal shortcut: a coordinate summand of an associated
  graded module need not lift through an arbitrary compatible filtration.
  A two-copy Jordan self-extension has split associated graded and local
  endomorphism ring. The [filtered rank criterion](notes/2026-07-30-035446-filtered-ambient-rank-defects.md) avoids this false lifting inference by working
  with the actual filtered ambient ranks; it is not a general
  summand-lifting theorem.
- Exhausted for rank-two Route 1: the [cross Euler form](notes/2026-07-26-135642-euler-sign-and-rank-three-surplus.md)’s Euler-sign condition is automatic
  from `C^(-T)=[[-d,c],[b,-a]]` and is already subsumed by the full
  Ext-transpose system.
- Proved but not integrated: the [filtration packing](notes/2026-07-24-234950-rank-two-gldim5-filtration-packing.md)’s radical-tail projective-cover
  inequalities are sound additional rows. An exact D29/G6 audit added every
  positive-cutoff row at every internal syzygy layer and changed neither the
  119 survivors nor any feasible-degree or terminal-tuple set. They remain
  outside the hot solver path.
- Proved and available opt-in: the [filtered syzygy test](notes/2026-07-29-182325-all-degree-syzygy-socle-incidence.md) now sandwiches every syzygy-socle
  component between an intrinsic radical-filtration cutoff and a
  profile-only capacity of its preceding projective. This characteristic-free
  theorem subsumes the former simple-summand-free filtered-arrow row. It
  closes one of the complete `145` D29/G6 Route-1 survivors and ten of a
  saved `146`-row D36/G5 subset, but eager use slows the current 6,004-profile
  benchmark from `14.083` to `19.099` seconds. Production leaves the exact
  stage disabled pending a positive selective end-to-end implementation. See
  [`2026-07-29-182325-all-degree-syzygy-socle-incidence.md`](notes/2026-07-29-182325-all-degree-syzygy-socle-incidence.md).
- Exhausted on the former five-presentation residual: leading tips and overlap
  graphs do not determine either the reduced Saorín outcome or the shallow
  recurrence, and the self-opposite residual requires an actual module
  splitting calculation. A monomial or Anick-only screen is unsafe without a
  new transfer theorem.
- Exhausted on `D23/P25` orbit `1183`: defining relation shapes, reduced tips,
  projective radical/socle series, simple-syzygy dimension vectors through
  depth three, annihilator dimensions, and one tail bit do not safely
  distinguish the old five/16 split. The fixed module must be replayed on
  each presentation; orbit `1186` refutes tail-independent splitting even
  when module validity and syzygy dimensions are constant.
- Corrected and completed: the raw 19-row `D20/P20` orbit-`589` cover was not
  the production post-action workload. Its exact 20 filtered-action
  components reduce to 10 QPA entries, all now closed by the [syzygy recurrence criterion](notes/2026-07-27-013818-shallow-syzygy-recurrence-screen.md) within the
  adaptive depth-four screen.
- Completed: the automatic harvester closes all `269` P25 QPA entries from
  nine source searches, `20` templates, and `404` transfer attempts, with no
  adaptive-simple or bounded-GSZ fallback. Together with `768` independently
  exact-quotient-verified relation-socle closures this accounts for the
  complete `1,037`-row cover.
  Relative to the immediately preceding runner it reduces P25 QPA wall by
  `24.7%` and QPA worker time by `39.3%`. The independent 57-row P78 QPA
  cover also closes entirely, reducing QPA wall by `49.3%` and worker time
  by `78.1%` against adaptive depth four.
- Corrected: the arbitrary-field relation-valuation capacity theorem remains
  valid for an independently certified filtration-adapted minimal section.
  Terminal flatness does not certify higher-degree associated-graded minimal
  relations modulo `RI+IR`; production therefore uses the automatically safe
  degree-two section only. The former P25 `901/1,387` terminal and `7/493`
  prefix pruning counts, and the analogous D20/P20 higher-degree counts, are
  withdrawn rather than treated as benchmark achievements.
- Completed: the [terminal Ext criterion](notes/2026-07-28-210601-rank-two-terminal-ext-diamond.md)’s terminal projective-dimension pair implies that every
  nonzero minimal syzygy in degree at least two is simple-summand-free.
  Therefore all four `kappa` and radical-landing inequalities from the [terminal Ext criterion](notes/2026-07-26-230201-rank-two-terminal-loewy-support.md) apply
  unconditionally, and one positive certified relation-valuation or exact
  relation-socle block closes without a cycle. This theorem survives the
  filtered-minimality correction; only the unsupported higher-degree
  family-level inputs and their recorded pruning counts are withdrawn.
- Completed: the [cyclic trace test](notes/2026-07-29-084030-affine-hh0-fixed-span-row-bound.md)’s universal coefficient-span screen closes 1,385 of
  all 1,387 P25 terminal orbits independently of the withdrawn
  relation-capacity closures, while preserving the exact 512-tail,
  14-action-representative residual. Full P25 remains a regression rather
  than a current benchmark.
- Completed: the [cyclic trace test](notes/2026-07-27-150235-quadratic-truncation-hochschild-screen.md)’s radical-cube-zero formula identifies the extra
  `HH_0` with the intersection of the two rotated degree-two quotient-dual
  layers. Its dimension screen intercepts 370 profiles on the complete
  D27/G7 comparison, reduces Route-1 survivors from 153 to 92, and cuts
  screening from 44.986 to 27.969 seconds. Before unique-arrow propagation,
  the complete D27/G8 cover supplied the next baseline at 72.33 seconds
  externally, 63.631 seconds in screening, and 117 survivors. On generated
  full P25, the exact incidence screen closes 57 of 59 viable degree-two
  parents and reduces internal time from 9.080 to 5.411 seconds while
  preserving the 512-tail, 14-representative residual. It also completes the
  binary dimension-24 bound-five box. Passing the quadratic test does not
  control higher cyclic traces, so the later coefficient-span screen
  remains.
- Completed: the [cyclic trace test](notes/2026-07-27-163448-unique-arrow-hochschild-propagation.md)’s unique-arrow propagation forces the cubic layer at
  the unique-arrow source, both quartic layers, and hence `J^4` to vanish.
  The [rank-two syzygy bound](notes/2026-07-23-042134-rank-two-dimension-and-syzygy-cycle-frontier.md) therefore excludes every determinant-minus-one finite-global-
  dimension profile with a one-arrow direction over any field. On the
  complete D27/G8 fixture, 835 of 1,142 profiles lie in this theorem stratum;
  the prior quadratic screen takes 354, and the new stage intercepts the
  remaining 481. It removes 25 numerical survivors and avoids 729
  prescreens, 462 GLPK calls, and 80 exact Z3 audits. The optimized fixture
  takes 76.69 seconds externally and 65.141 seconds in screening, with 92
  survivors. Non-Z3 work decreases, but persistent Z3 order sensitivity
  prevents a wall-time speedup claim.
- Completed: Route 1 now audits GLPK-infeasible rows by exact rational LP
  before its exact integer Z3 fallback. On the same complete D27/G8 cover,
  rational LP closes 876 of 882 audits and leaves six Z3 fallbacks. A
  one-time migration run confirmed all 876 closures with Z3. Against the
  paired Z3-only control, external wall falls from 75.16 to 42.57 seconds
  and screening from 65.825 to 36.663 seconds with the same 92 survivors
  and complete outcome partition. D27/G8 remains the current Route-1
  exact-rational achievement fixture.
- Completed: the former dimension-two arbitrary-field quadratic-to-cubic
  bound closes four of the ten old D26/G6 numerical survivors before
  Route-1 construction. The binary degree-two cover now enumerates only
  transverse pairs through exact stabilizer fibers. On its complete D27/G9
  comparison, the stage intercepts 31 profiles, reduces survivors from 104
  to 91, and avoids 637 prescreens, 324 solver calls, and 68 exact audits;
  profile screening changes from 81.112 to 68.407 seconds.
- Completed: the two-sided contraction theorem removes the reverse-arrow-
  dimension-two and source-quadratic-dimension-two restrictions. Nonzero
  opposite cubic layers sharpen its common-image branch, and the [rank-two syzygy bound](notes/2026-07-23-042134-rank-two-dimension-and-syzygy-cycle-frontier.md) and [overlap criterion](notes/2026-07-25-011358-dimension20-gldim5-frontier-first-gf2-closures.md) supply that nonvanishing in the determinant-minus-one setting. It
  reduces the arbitrary-field D24 frontier to four profiles and corrects the
  D25 frontier to the sole profile `S15/P79`. On D27/G9, after the
  quadratic and unique-arrow screens, it adds 34 genuine early closures,
  reduces survivors from 91 to 82, and avoids 570 prescreens, 320 solver
  calls, and 137 exact audits. The paired former-special-case comparison
  changes from 64.881 to 55.667 seconds.
- Completed: full opposite universal-cubic dimensions sharpen both
  contraction branches simultaneously; outer antisymmetrization gives the
  independent caps `u<=binom(p,2)q` and `v<=binom(q,2)p`; and the
  characteristic-free `(2,3,2)` case has the sharp cap two. On the complete
  D28/G6 one/two-arrow cover, these bounds create 225 early closures, reduce
  survivors from 342 to 281, and avoid 912 prescreens, 708 solver calls, and
  267 exact audits. The paired profile screen changes from 40.274 to 32.116
  seconds. D28/G6 then became the Profile/Route-1 benchmark. Simple stricter
  coupled sum/product inequalities are either false or give no further
  pruning on the current survivor strata.
- Completed: saturated two-dimensional cubic overlaps classify the
  underlying quadratic pair as a quadratic-etale grading over every field.
  Both universal quartic spaces then have dimension two and share a fixed
  cyclic-trace line. On D28/G6, the [two-state transition theorem](notes/2026-07-28-033201-two-by-two-quartic-saturation.md) creates 48 early closures, reduces
  survivors from 281 to 268, and avoids 157 prescreens, 117 solver calls,
  and 36 exact audits. The paired profile screen changes from 31.200 to
  30.098 seconds. This also gives an arbitrary-field pre-presentation
  explanation of the old binary P30 quartic closure and reduces the
  arbitrary-field D24/G5 frontier from four profiles to three.
- Completed: the full two-by-two transition extends the same normal-form
  argument in both directions. Mixed `(1,2)` cubic dimensions force equal
  quartic-component dimensions, all proper cubic cases have no nonzero
  rotation-fixed quartic trace, and every proper quartic child after cubic
  saturation terminates by degree seven. On D28/G6 the two extensions
  intercept 33 profiles, reduce
  survivors from 268 to 258, and avoid 105 prescreens, 82 solver calls, and
  24 exact audits. The paired profile screen changes from 33.345 to 32.144
  seconds. The higher transition closes D24/P22 over every field, reducing
  the arbitrary-field D24/G5 frontier from three profiles to two.
- Completed: simultaneous cubic and quartic ceiling equality with one
  two-dimensional arrow space and an opposite quadratic boundary of
  dimension at most three forces the same two-state cyclic core even when
  the other arrow space is larger. Every full `(2,2)` child reproduces the
  core, so the [two-state transition theorem](notes/2026-07-28-041042-complete-two-by-two-quartic-transitions.md)’s proper-child transition applies after any full run.
  The constant-time schema-v16 screen closes P211, P161, and P233 on the
  exact D29/G6 residual, preserves P388 as the sharp
  `(2,1)->(1,1)->(1,0)` relay, and changes the residual from 92 to 89
  without presentation construction or QPA.
- Completed: the injective cubic-to-quartic theorem applies whenever a
  cubic child is zero or a line, or when its arrow space and the child are both
  two-dimensional. In the latter case every singular contraction pencil is
  rectangular, and quadratic transversality excludes that pencil over every
  field. On D28/G6 the new stage intercepts 354 profiles, reduces survivors
  from 258 to 158, and avoids 1,177 prescreens, 911 solver calls, and 295
  exact audits. The paired screen changes from 32.582 to 20.371 seconds.
  The Profile/Route-1 benchmark has therefore advanced to the complete
  D29/G6 one/two-arrow cover.
- Completed: if a `p`-arrow source faces an opposite cubic line, both
  universal quartic components have dimension at most `p-1`, without any
  restriction on the source cubic child. Equality with the ambient
  `p`-space would force a nonzero tensor into the transverse quadratic
  intersection. On D28/G6 this complementary [line-child test](notes/2026-07-29-203321-odd-line-cyclic-defect.md) stage intercepts 154
  profiles, reduces survivors from 158 to 122, and avoids 674 prescreens,
  504 solver calls, and 204 exact audits. The paired screen changes from
  21.161 to 14.758 seconds. Its then-current D29/G6 baseline had 6,004
  profiles, 55.340 seconds in screening, and 337 survivors.
- Completed: in the residual `(dim X,dim E,dim F)=(2,3,2)` hyperplane case,
  both universal quartic components have dimension at most three. Equality
  forces opposite arrow dimension at least five and the corresponding
  quadratic layer to have dimension at least eight, and both thresholds are
  sharp over every field. On D28/G6 the new [line-child test](notes/2026-07-29-203321-odd-line-cyclic-defect.md) stage intercepts 50
  profiles, reduces survivors from 122 to 107, and avoids 273 prescreens,
  207 solver calls, and 87 exact audits. Its then-current D29/G6 production
  baseline takes 57.675 seconds under load, intercepts 44 profiles at this
  stage, and leaves 325 survivors.
- Completed: if a source with arrow dimension `p` and cubic dimension
  `r>=1` faces an opposite cubic line, both quartic components are at most
  `min(p-1,r)`, and their total is at most `r`; both bounds are sharp over
  every field. The strict total closes nine of the 129 profiles left by
  backward saturation, yielding an intermediate D29/G6 residual of 120 and
  avoiding 89 prescreens, 88 solver calls, and 20 exact audits.
- Completed: the coupled product inequality
  `h4(0)+h4(1)<=h3(0)h3(1)` is universal over every field. The
  sharp nontransverse form adds at most
  `min(1,dim(A intersect tau(C)))`, and the possible extra unit is sharp. The
  support--rank--defect estimate `dim H<=b+d` for an arbitrary
  fixed-image last factor gives the maximal-kernel threshold
  `N>=b+ceil(3D/2)`. Together with the defect-sum and asymmetric cases, it
  closes every pair of boundary ranks and defects, rather than only a finite
  child-dimension frontier. The former dimension-nineteen nested-kernel
  residual is therefore obsolete. The universal quartic-total test is
  integrated in the existing cubic-to-quartic certificate. On a profile-stage
  replay of the then-recorded D32--D36 workload it first closes 64,951 of
  291,866 profiles at that insertion point, but only 953 survive the old cheap
  structural funnel. That profile-stage measurement used 4.838 Route-1
  seconds and no Presentation/QPA entry; it is performance evidence, not a
  certified D32--D36 frontier. See
  [`2026-07-29-122553-universal-product-runner-impact.md`](notes/2026-07-29-122553-universal-product-runner-impact.md)
  and
  [`2026-07-29-220525-sharp-nontransverse-cubic-defect.md`](notes/2026-07-29-220525-sharp-nontransverse-cubic-defect.md).
- Completed for P3109 through global dimension five, while profile-only
  homogeneous overlap propagation remains exhausted.
  The [P3109 obstruction](notes/2026-07-29-082450-p3109-coordinate-subproduct-obstruction.md) gives a transverse coordinate realization with the exact P3109
  layers, two consecutive full `(2,2)` overlaps, a one-sided sextic layer
  `(0,2)`, and termination in degree seven. Hence transversality, layer
  dimensions, exact one-step capacities, and coupled product bounds cannot
  close this profile alone. The [P3109 obstruction](notes/2026-07-29-093043-p3109-global-dimension-five-exclusion.md) adds the missing finite-projective-
  dimension input: terminal filtration forces an off-diagonal second Betti
  block at least five, while the new transverse-four-plane cubic cap,
  backward saturation, and degree-seven termination bound it by four.
  Route 1 therefore closes P3109 before any homogeneous-orbit or filtered-tail
  construction.
- Completed: the component and general `r+1` total parts of the line-child
  tensor argument require no quadratic transversality and apply after every
  consecutive radical degree. If its actual children have dimensions `u,v`,
  the next universal overlap at the nonline source is the full `uv`-plane
  and the line source has capacity at most one; equality in the one-step
  total bound makes that latter universal dimension exactly one. At either
  line-parent transition adjacent to an even layer, equality also forces a
  periodic tensor in the common rotation-fixed even layer. The [cyclic trace test](notes/2026-07-27-134533-zeroth-hochschild-cyclic-trace-screens.md)
  therefore sharpens the next total to `r+min(1,B_(m-1))`. The odd- and
  even-line refinements reduce the current exact D29/G6 residual from 101
  to 92. The odd-line form excludes finite global dimension for P3208 over
  every field, subsuming its former bound-five-only theorem.
- Completed: every arrow-family map from a module component lands in the
  opposite radical. The [filtered syzygy test](notes/2026-07-26-221115-rank-two-filtered-second-syzygy-capacity.md) therefore bounds
  `beta_(s,j)+a_j beta_(s,1-j)` by `a_j D_(s,1-j)`. The self instances and
  former same-selector cross disjunction close five further D29/G6 residual
  profiles. The [terminal Ext criterion](notes/2026-07-26-230201-rank-two-terminal-loewy-support.md) now makes all four instances unconditional and removes
  the selector.
- Completed: the general tensor-overlap product bound has a
  characteristic-free saturation gap. For parent dimensions `r,t`, a child
  is at most `rt-min(r,t)` or is the full `rt`-plane; full saturation has an
  aligned rectangular normal form and forces the opposite child to have
  dimension at most one from degree three onward. If the opposite actual
  child has dimension `d`, the following universal pair has exact dimensions
  `(rd,td)`. On D29/G6 this relay reduces survivors from 208 to 185 and
  avoids 255 prescreens, 251 solver calls, and 70 exact audits. The exact
  profile screen is integrated ahead of numerical systems.
- Completed: saturation also constrains the preceding parent. Positive
  children of dimensions `u,v` followed by an actual component above
  `uv-min(u,v)` force the universal overlap to saturate. The parent
  component then has dimension at least `u+v-1`; at a transverse cubic
  parent the lower bound is `u+v` and both children are at most one less
  than the source arrow dimension. The original exact-equality screen
  reduced the D29/G6 residual from 150 to 129 and changed
  prescreen/solver/exact-audit counts from `2,897/2,743/1,143` to
  `2,530/2,394/1,012`. The sharp gap trigger later closes nine of the
  110 terminal-socle survivors and leaves 101; the [line-child test](notes/2026-07-29-203321-odd-line-cyclic-defect.md)’s cyclic-defect
  refinements leave 92, and the [two-state transition theorem](notes/2026-07-30-002313-tensor-ceiling-cyclic-core.md)’s tensor-ceiling cyclic-core screen
  leaves 89.
  It was verified by exact replay without retiming the active production
  workload.
- Completed: filtered arrow-map ranks on projective radicals give
  `beta_(n+1)<=rho beta_n` for every `n>=1` on both module sides. The new
  all-degree [filtered syzygy test](notes/2026-07-26-221115-rank-two-filtered-second-syzygy-capacity.md) rows close `D29-S016-(3,2)-P152`, reducing the strict
  opposite-line residual from 120 to 119.
- Completed: in every terminal segment, the deepest layer of a
  longer-projective predecessor embeds in the socle of the terminal
  shorter projective. Filtered outgoing-arrow ranks bound that socle using
  only the radical profile. The characteristic-free constraint closes nine
  exact D29/G6 profiles and reduces the residual from 119 to 110; all 54
  infeasible individual systems within those closures have exact Z3 audits.
  See
  [`2026-07-29-061204-terminal-top-layer-socle-capacity.md`](notes/2026-07-29-061204-terminal-top-layer-socle-capacity.md).
- Proved but not integrated: the rowwise filtered-rank argument gives an
  exact lower bound on each simple-summand multiplicity. For the maximal-pd
  simple it forces `d=max(0,a_r-rho_(s,r))` copies of the other simple and
  yields an all-degree recurrence after subtracting their full Betti
  contribution. The theorem is strict and characteristic-free, but
  `d=0` on both module sides of the former 119-profile residual, hence also
  on all 101 current survivors, so it adds no work reduction on this fixture.
- Completed: the maximal-pd simple cannot split from any positive syzygy,
  while the other simple cannot split from degree two onward. The resulting
  two degree-one profile inequalities preempt 67 D29/G6 closures without
  changing the 119 survivors and reduce prescreens/solver calls/exact audits
  from `2,440/2,305/993` to `2,407/2,278/976`.
- Completed: the two simple projective dimensions of every nonsemisimple
  finite-global-dimension rank-two algebra are exactly `{g,g-1}` on each
  module side, while its projective Loewy lengths are `{L,L-1}` on both
  sides and their peak agreement is controlled by the parity of `L`. The
  terminal Ext matrices form a forced positive diamond.
  Thus the determinant-minus-one runner needs one terminal tuple per possible
  `g`, rather than `sum_g(g-3)^2`; the floor-five, bound-six cover falls from
  13 tuples to two. It also follows that every nonzero minimal syzygy in
  degree at least two has projective dimension at most `g-2` and hence cannot
  contain either simple as a direct summand.
- Exhausted at the current numerical level: terminal Euler-prefix and
  terminal-relay inequalities are already implied by the coupled Route-1
  systems and remove no D29/G6 survivor. A formal determinant-`-1` package
  satisfies all of them and fails only the [filtered syzygy test](notes/2026-07-29-133401-higher-syzygy-filtered-arrow-capacity.md)’s deeper filtered
  second-syzygy split.
- Exhausted for minimal-algebra-dimension descent: every nontrivial radical
  truncation of a loopless rank-two algebra is uniform-Loewy and singular,
  and every quotient by a nonzero top-layer subspace is nonunimodular. In the
  off-diagonal case the opposite Cartan corner is at least
  `#arrows+(L-4)/2>=3`, so the former determinant-one line exception is
  empty.
- Completed and deliberately not implemented: the quartic filtered
  cyclic-trace budget extends to every even degree, but its exact onset bound
  proves that the resulting cumulative universal-child cyclic-trace screen
  cannot close a determinant-minus-one profile at sextic or higher degree
  through dimension 33. The first possible sextic onset is dimension 34 for
  arrow dimensions `(2,2)`; lower-dimensional improvements of this kind must
  use additional multiplicative tail data.
- Completed: the [cyclic trace test](notes/2026-07-27-180640-tail-aware-quartic-hochschild-prefix.md)’s tail-aware quartic prefix bound minimizes the common
  fixed quartic trace space over every child and subtracts the full kernel
  capacity of quadratic relation tails. On the complete D24/P30 cover it
  closes the two parents left by the quadratic gate, avoids two
  representative or 20 raw quartic children, and bypasses all 512 flat
  tails. The exact screen is integrated before quartic extension with
  schema-v8 recomputation. P30 is a completed achievement; D26/P7 later
  supplied the next natural Presentation/QPA workload.
- Completed: the first degree supporting filtered tails is automatically
  flat, so its branchwise rank pass is removed exactly. The exposed D26/P7
  cover has two terminal 18-bit tail cubes; degree five reduces each from
  262,144 to 4,096 flat tails, and degree six retains all survivors.
- Completed: the fixed-span lemma (former Claim 48; see
  [`2026-07-27-205542-fixed-span-tail-reduction-and-p7-benchmark.md`](notes/2026-07-27-205542-fixed-span-tail-reduction-and-p7-benchmark.md))
  quotients every affine ideal-row family by its common
  fixed span. On complete P7 it reduces the two rank censuses from
  `42.946+39.992` to about `2.00+2.18` seconds and full ideal equality from
  `83.844` to `12.527` seconds. The exact end-to-end cover is unchanged and
  falls from `125.300` to `54.067` seconds. This established P7 as the next
  Presentation/QPA benchmark.
- Completed: the [cyclic trace test](notes/2026-07-29-084030-affine-hh0-fixed-span-row-bound.md) now also bounds each specialized cyclic-trace rank by
  the fixed projected rank plus the number of residual affine rows, combined
  with the earlier coefficient-span bound. Within the then-recorded binary
  P1214 workload this independently closes six homogeneous orbits before
  flatness, bypassing `75,497,472` raw tails and the `180,224` flat tails
  previously enumerated; the other 24 orbits are now closed by the
  relation-family result below. Presentation schema `v17` recomputes the
  complete corrected cover while invalidating every artifact from the
  affected `v11`--`v14` interval.
- Completed: the polynomial unit-pivot chart now supports both the [cyclic trace test](notes/2026-07-29-103640-flatness-ideals-force-cyclic-rank-failure.md)’s
  flatness-versus-cyclic-rank criterion and the [minimal-relation socle test](notes/2026-07-29-195206-affine-defining-relation-family.md)’s defining-relation
  family criterion. The maintained layer constructs both `I` through degree
  `L-1` and `RI+IR` through degree `L`, proves constant rank for both on the
  flat locus, and requires a constant nonzero quotient coordinate for the
  selected relation in addition to vanishing annihilation channels. This
  corrected certificate closes all `2^31` raw tails of binary P17835.
  P9666 supplies an exact flat tail on which both relations used by the old
  shortcut become decomposable, so that former closure and its timing remain
  withdrawn. The P9666 orbit-recurrence certificates (former Claim 56; see
  [`curation note`](notes/2026-10-07-080315-claim-catalog-curation.md)) independently close the first P9666 orbit and orbits
  2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21,
  22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 43, 44, 55, 56, 69, 70,
  and 73 by complete
  flat-family syzygy-recurrence certificates. Orbit 2 has the exact Boolean identity
  `C~I_8`, `T~I_18`,
  `D~I_8 direct sum column(z1+z7,z8)`, so it closes before action or QPA;
  its exhaustive action/QPA replay is independent evidence. Orbits 13 and 14
  use actual minimal presentations and exact ordinary-block reductions on
  `2^21` and `2^24` flat tails. Orbit 73 uses the [quadratic presentation method](notes/2026-07-30-092850-coordinate-module-quadratic-presentations.md)’s automatic quadratic
  presentation on an exact `2^21`-point chart and has constant block ranks
  `(8,9,18)`. Orbits 5 and 6 use the [quadratic presentation method](notes/2026-07-30-092850-coordinate-module-quadratic-presentations.md)’s automatic `x1*y0`
  presentation on exact `2^23`- and `2^21`-point charts; their recurrence
  multiplicities are one or two throughout. Orbits 7 and 8 have block forms
  `(I7,I8 direct_sum S_D,I17)` and `(I8,I8 direct_sum S_D,I18)`, with
  `S_D` one-column, on all `2^23` and `2^22` flat tails. Orbit 55 needs the
  same preserved
  coordinate module at syzygy depths two and three, and orbit 3 uses a
  three-stratum depth-two/depth-three cover. Orbit 24 instead has one fixed
  `(2,2)`-dimensional brick dividing its first syzygy on all `2^22` flat
  tails. Orbit 43 has a second fixed `(2,2)` brick dividing its first syzygy
  on all `2^23` flat tails, while orbit 44 has coordinate recurrence
  multiplicity `2-c` on all `2^21` flat tails. Orbits 17 through 21 use the
  coordinate module with unit-rank excess three; residual defects leave
  positive lower bounds on their alternating `2^21`- and `2^23`-point flat
  charts. Orbit 4 uses uniform actual covers through depth four and the
  coordinate-rank bound `133-(58+4)-(67+2)=2` on all `2^21` flat tails.
  Orbit 22 instead uses a fixed `(2,2)` brick and an exact 288-pair
  constant splitting atlas to prove a second-syzygy recurrence on all
  `2^23` flat tails. Orbit 9 uses two coordinate-module rank formulas on
  three quarters of its `2^22` flat chart and a fixed `(2,2)` brick with a
  136-pair splitting atlas on the final quarter. Orbits 10--12 use
  `M_x0 | Omega^2(M_x0)` with a uniform residual-cap lower bound one on
  their `2^21`, `2^22`, and `2^21` flat charts. Orbit 15 has the analogous
  `M_x1` lower bound on `2^21` points. Orbit 16 is split into two coordinate
  strata and a final `2^21`-point stratum on which a fixed `(2,2)` brick
  divides its first syzygy by a literal unit pairing. Orbit 25 has a
  uniform coordinate-module second-syzygy recurrence, while orbit 26 uses
  two coordinate strata and a 51-pair brick splitting atlas on its final
  quarter. Orbits 27 and 28 have uniform `M_x1` second-syzygy recurrences,
  with respective pairing-rank lower bounds two and one. On orbits 29 and
  30, 31, and 32, the common line module `M_(x0+x1)` has constant block
  ranks `(1,1,3)` and divides its second syzygy once. Thus the first 32
  P9666 homogeneous orbits are consecutively closed. The presentation
  registry admits all 39 exact
  fingerprints before constructing ideal templates or enumerating tails. Its
  minimal-relation reconstruction works in the small universal quotient-dual
  layers instead of ambient path-space nullspaces. Every symbolic size or
  operation-budget miss falls through to exact tail work.
- Completed structural caution: orbits 55, 56, 69, and 70 form an exact
  quadratic-socle-switch by terminal-arm square. Matching quadratic types
  have a common quotient by a one-dimensional socle ideal, but the
  coordinate module `M_(x0+x1)` recurs at `Omega^2` on the type-B corners
  and at neither `Omega^2` nor `Omega^3` on the type-A corners. A common
  socle quotient is
  therefore not a recurrence-transport shortcut; future transport attempts
  must control the relative composition-pairing rank.
- Completed: the [minimal-relation socle test](notes/2026-07-29-191913-variable-rank-relation-socle-duals.md) now has an exact variable-rank relation-socle formula.
  A fixed functional annihilating the coefficient span of an affine `RI+IR`
  family gives a cheap candidate-local corollary. On P1214 homogeneous orbit
  9 it closes all `2^24` raw tails before the live `65,536`-representative
  census, even though a flat tail raises `rank(RI+IR)` from `4,636` to
  `4,637`. The maintained screen now also keeps full affine defining
  relations. On orbit 10, one affine cubic is universally minimal and its
  sole nonzero right channel residue is the flatness equation `x23`, closing
  all `2^24` raw tails before the `131,072`-representative census. The
  small-block continuation allows a relation to be adjusted by a
  tail-dependent element of `W=RI+IR`. On P1214 orbit 29, candidates
  `r,s,r+s` cover all 65,536 flat tails; exact census gives block ranks one
  and two on 49,152 and 16,384 tails, respectively. The generic screen takes
  about 4.8 seconds and replaces the former day-scale representative stage.
  Every size, symbolic-budget, or solver miss falls through to exact tail
  work. Across all 30 homogeneous orbits, the four relation-certificate
  methods close `289,406,976` raw tails and universal `HH_0` closes the other
  `75,497,472`; the full corrected P1214 cover therefore closes before tail
  enumeration or QPA. See
  [`2026-07-29-214835-p1214-complete-profile-closure.md`](notes/2026-07-29-214835-p1214-complete-profile-closure.md).
- Completed: the isolated two-block lemma (former Claim 49; see
  [`2026-07-27-212314-isolated-two-block-tail-obstruction.md`](notes/2026-07-27-212314-isolated-two-block-tail-obstruction.md))
  gives the exact isolated two-block obstruction and its
  lazy linear-family continuation. On both P7 orbits the corrected rank-six
  system leaves precisely 4,096 tails, while the later `2->4->6` chain uses
  the exact fallback. The tail stage falls from `4.364` to `0.512` seconds
  without changing any result.
- Completed: the [single-jump action](notes/2026-07-27-223141-single-jump-gauge-transitivity-and-p7-closure.md) proves the filtration-safe single-jump action formula
  and the rank-sandwich transitivity criterion. On both P7 terminal orbits,
  the 18-dimensional tail space has obstruction rank six and cubic-gauge
  rank twelve, so all 4,096 flat tails form one positively graded isomorphism
  class. Production bypasses tail enumeration, 8,192 ideal constructions,
  per-tail HH0, and 434,176 action steps. The paired full-cover time falls
  from `54.824` to `31.690` seconds with unchanged coverage. P7 is now a
  completed achievement and homogeneous-construction regression.
- Historical benchmark: the complete 680-orbit binary D20/P20 cover exercised
  every downstream Presentation/QPA layer. Its former attribution of 150
  early closures to higher-degree filtered relation capacity is withdrawn.
  D20/P20 is retained as a regression, but its production-stage counts and
  timing must be regenerated under schema `v17` before reuse.
- Completed: the transverse quadratic stabilizer-fiber constructor now tests
  the prescribed cubic target before graph orbiting. Exact P7 lookahead
  retains 31 of 17,754 quadratic orbits and raw weight 867,440 of
  1,799,051,520; only 580 of 56,064 graph choices enter orbiting. A complete
  replay agrees literally in signatures, weights, stabilizers, and
  generators. The typed production stage, exact fallback/control, current
  schema-v17 reconstruction, downgrade guards, and opposite-orientation tests
  are integrated; presentation-v13 records are not reusable.
- Completed: fixed-extension quotient ranks replace the conservative
  full-transverse construction cap on target-aware covers. Separate monotone
  guards are available for factorized subspaces, graph tests, compatible
  graphs, and output orbits in explicitly bounded diagnostics; ordinary exact
  hunts leave them unbounded. Primary/quotient counts are checked before
  materialization and compatible choices stream. P452 uses 557,056 graph tests and 43,080
  compatible graphs to produce 530 quadratic orbits, then closes at degree
  five. The exact D25--D28 certificate has 7,608 closed profiles and no
  parked, error, or candidate row, advancing the [corrected binary frontier](../../results/cartan-determinant-counterexample/rank-two-gf2-gldim5-through-dimension35-corrected.md)
  through D28. A complete corrected-schema run has since advanced that same
  binary bound-five frontier through D35. It revalidated all 110,424
  D31--D35 profiles under Route-1 `v16` and presentation `v19`; the older
  D31--D35 certificate based on the withdrawn filtered-minimality transfer
  remains refuted. P452 is
  retained as a homogeneous-construction regression; the current
  homogeneous benchmark is P279 through degree four. The downstream lane
  needs a fresh schema-v17-complete fixture; D20/P20 is historical pending
  replay.
- Completed: the all-degree transverse line collapse. For a transverse
  quadratic pair, every nonzero window line at degree `n>=3` and every
  opposite subspace `E` satisfy `dim W0+dim W1<=dim E`; a violator would
  be fully periodic and its slices would contradict transversality.
  Because `c_1=dim(A intersect tau(C))<=B_0=0` under finite global
  dimension, the screen `h_n(s)=r, h_n(1-s)=1 =>
  h_(n+1)(0)+h_(n+1)(1)<=r` holds unconditionally for every `n>=2`. It
  supersedes the `r+1` total and both cyclic-defect line refinements,
  closes 32 of the 89 exact D29/G6 profiles at the one-step stage, and
  leaves 57. Route-1 schema moves to `v17` with an opt-out flag for the
  historical comparisons; no retiming while the production hunt runs.
  The general transverse product bound for `dim F>=2` at degree five and
  up remains open behind a palindromic-window obstruction.
- Current high-value theoretical direction: the strict opposite-line,
  higher-syzygy transition, terminal projective-socle, and sharp backward
  saturation-gap theorems, followed by the odd- and even-line cyclic
  defects, the tensor-ceiling cyclic core, and the all-degree transverse
  line collapse, reduce the exact D29/G6
  residual from 129 to 57 profiles. P3109
  is closed through bound five before presentation construction, while P3208
  is now excluded from finite global dimension altogether. The affine-row bound
  removes enormous tail cubes on P1214, and the new symbolic relation-family
  screen closes P17835 without entering its `2^31` cube and, together with
  universal `HH_0`, closes every P1214 orbit under the corrected full
  `RI+IR` gate. The constant-rank relation route still misses P9666; the former Claim 56
  ([`curation note`](notes/2026-10-07-080315-claim-catalog-curation.md)) records the current exact recurrence cover and the remaining uncertified
  homogeneous orbits without duplicating that changing census here.
  The [coordinate recurrence test](notes/2026-07-30-015100-coordinate-arrow-rank-recurrence.md) turns this type of coordinate-module recurrence into an exact
  arbitrary-field block-rank condition. Its ambient-kernel refinement removes syzygy
  pivot-basis switching, and the [filtered rank criterion](notes/2026-07-30-035446-filtered-ambient-rank-defects.md) proves the filtered family bridge.
  Orbit 2 realizes the proposed residual-minor route on a complete nonlinear
  flat chart: its ambient residual is
  `D_hat~I_47 direct sum column(z1+z7,z8)`, while `C_hat` and `T_hat` reduce
  to identities of ranks 15 and 64. This validates symbolic coordinate-rank
  reduction as a pre-action screen with exact fallback.
  Orbit 55 now has the exact controlled-depth proof: `z7=0` closes at
  `Omega^2`, while on `z7=1` its actual second-syzygy top changes and the
  certified actual cover closes at `Omega^3`. The next broad theorem should address
  the open transverse coupled product bound for `dim F>=2`,
  nonsaturated proper-child structure, or finer
  multiplicative information inside higher syzygies; the next implementation
  extension should be driven by a concrete symbolic-family miss, using
  Boolean ideal membership or the dual-incidence criterion only when affine
  relation matching and direct flatness-generator matching are insufficient.
  Dimension-only terminal
  inequalities, radical truncation, and top-layer descent are exhausted. A
  minimal-counterexample runner screen would still require the exact
  contiguous predecessor frontier specified in Working method 9.

## Completion and return

The program is complete if either:

1. a canonical verified counterexample to the Cartan determinant conjecture is
   found; or
2. after a systematic audit and serious attacks on the credible candidates,
   no remaining exact rank-two restriction or technique has worthwhile
   expected value for making the runner faster.

A failed attack is progress only when it leaves a durable obstruction or
eliminates a plausible optimization route. Continue while a credible
in-scope direction has worthwhile expected value. Return to the owner when a
central mathematical choice needs the owner's taste, when the best remaining
routes face precise documented barriers, or when the completion condition is
met.
