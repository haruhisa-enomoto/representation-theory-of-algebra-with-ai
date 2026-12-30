# Quadratic-truncation Hochschild screen

Date: 2026-07-27T15:02:35+09:00

Agent: codex

Status: proved/agent, using the Keller input in Claim 46 as
proved/literature; finite-cover and benchmark statements are
verified-computationally over their stated `GF(2)` scopes

> Correction (2026-07-29): the quadratic-truncation theorem and its `57/59`
> degree-two-parent closures remain valid. The historical control count of
> 486 constructed P25 terminal orbits and any timing comparison depending on
> the old `7/493` higher-degree capacity closures are withdrawn. See
> [`2026-07-29-172959-filtered-minimality-correction.md`](2026-07-29-172959-filtered-minimality-correction.md).

## Result

For a loopless split-basic rank-two algebra, the excess zeroth Hochschild
homology of the radical-cube-zero quotient is exactly an intersection of the
two rotated degree-two quotient-dual spaces.  This gives:

1. an arbitrary-field radical-layer inequality before Route-1 solver
   construction; and
2. an exact `GF(2)` degree-two incidence screen before degree-three flag
   extension.

The profile screen closes 370 of the 1,142 profiles in the complete
dimension-27 one/two-arrow benchmark cover.  The exact prefix screen closes
57 of the 59 viable P25 degree-two parents and avoids 390,565 raw child
flags.

Applied to the existing finite frontiers, the theorem reduces the
arbitrary-field dimension-24 bound-five frontier from eleven profiles to
five and the dimension-25 frontier from six profiles to three.  Exact
homogeneous-cover computations on the last three binary dimension-24
profiles then close that whole `GF(2)`, `gldim <= 5` box.

## Quadratic formula

Let `A` be a finite-dimensional split-basic algebra with two vertices and no
loops, and put `J=rad(A)`.  Write

```text
X = e_1 J e_0 / e_1 J^2 e_0,
Y = e_0 J e_1 / e_0 J^2 e_1,
p = dim X,
q = dim Y.
```

The two length-two path spaces are

```text
P_0 = Y tensor X,
P_1 = X tensor Y.
```

Let

```text
mu_s : P_s -> e_s J^2 e_s / e_s J^3 e_s,
K_s = ker(mu_s),
H_s = K_s^perp subset P_s^*.
```

Thus `H_s` is the degree-two quotient-dual layer at vertex `s`.  Let
`rho:P_0 -> P_1` rotate a two-arrow path and let
`rho^*:P_1^* -> P_0^*` be its dual pullback.  Then

```text
HH_0(A/J^3)
  ~= k^2 direct-sum P_0/(K_0 + rho^(-1)K_1),
```

and hence

```text
dim HH_0(A/J^3)
  = 2 + dim(H_0 intersect rho^*(H_1)).
```

The harmless sign in the commutator relation does not affect either
subspace or dimension.

### Proof

Choose the canonical split semisimple subalgebra `k e_0 + k e_1` in
`A/J^3`.  Every off-diagonal radical element is a commutator with a vertex
idempotent, so the arrow layer contributes nothing to `HH_0`.  Products
involving `J^2/J^3` and a radical element vanish.  The only remaining
radical commutators identify a two-arrow cycle based at vertex zero with its
rotation based at vertex one.  Imposing the multiplication kernels on both
sides therefore leaves

```text
P_0/(K_0 + rho^(-1)K_1).
```

The two vertex idempotents remain independent.  Dualizing the displayed
quotient identifies its dual with
`H_0 intersect rho^*(H_1)`, proving the formula.

If `A` has finite global dimension, Keller's theorem gives
`HH_0(A) ~= k^2`.  The quotient map `A -> A/J^3` is surjective on `HH_0`,
while the two vertex classes already give a two-dimensional summand in
`HH_0(A/J^3)`.  Therefore

```text
H_0 intersect rho^*(H_1) = 0.
```

This is an arbitrary-field necessary condition.  A positive intersection
proves infinite global dimension for every finite-dimensional realization
of the prefix.

## Profile consequence

Let

```text
h_2(s) = dim e_s J^2 e_s / e_s J^3 e_s.
```

Both rotated quotient-dual spaces lie in a `pq`-dimensional ambient space.
The Grassmann inequality gives

```text
dim(H_0 intersect rho^*(H_1))
  >= h_2(0) + h_2(1) - pq.
```

Consequently finite global dimension forces

```text
h_2(0) + h_2(1) <= pq.
```

Failure closes the whole radical-layer profile before any Route-1
filtration system is constructed.  Satisfaction is only a miss: two
subspaces whose dimensions fit may still meet after rotation.

## Exact binary prefix screen

The homogeneous flag representation stores `H_0` and `H_1` themselves.
Over `GF(2)`, the runner rotates the second component into the first path
coordinate convention, computes the exact intersection, and closes precisely
when its dimension is positive.  The certificate records:

- the ordered arrow counts and quadratic ambient dimension;
- both quotient-dual dimensions;
- the explicit rotation convention;
- the rotated second-component basis;
- the intersection basis and dimension; and
- the resulting dimension of `HH_0(A/J^3)`.

It is tested on each viable degree-two parent before degree-three child
subspaces are enumerated.  Later homogeneous choices and filtered tails do
not change `A/J^3`, so a positive result closes every completion.  A zero
intersection continues to Claim 43 and all later screens.

## Dimension-24 and dimension-25 consequences

Intersecting the profile inequality with the exact arbitrary-field
dimension-24 bound-five frontier leaves only

```text
S04 P1, S04 P13, S04 P22, S04 P30, S05 P93.
```

It closes `S04 P14`, `P109`, `P112`, `P117`, `P142`, and `S05 P117`.
Existing binary computations already close `S04 P13` and `P30`.  Fresh
complete homogeneous covers of the remaining `P1`, `P22`, and `P93` have
the following stage census:

| Profile | Exact output orbits / raw flags by degree | Quadratic closures | Terminal orbits |
|---|---|---:|---:|
| `S04 P1` | `d2: 24/525`, `d3: 1/36`, `d4: 0/0` | 4 | 0 |
| `S04 P22` | `d2: 58/1225`, `d3: 2/20`, `d4: 4/60`, `d5: 1/36`, `d6: 0/0` | 15 | 0 |
| `S05 P93` | `d2: 590/423801`, `d3: 107/83440`, `d4: 27/22848`, `d5: 0/0` | 170 | 0 |

Every other parent is exactly infeasible at the next homogeneous layer.
Thus there is no split-basic two-simple determinant-minus-one algebra over
`GF(2)` of dimension at most 24 and global dimension at most five.

At dimension 25, the arbitrary-field frontier reduces to

```text
S12 P2, S14 P5, S15 P79.
```

The theorem closes `S14 P18`, `S15 P96`, and `S20 P67`.  Existing binary
computations close `P2` and `P5`, so `S15 P79` is the sole remaining binary
profile.  No surviving profile is asserted realizable.

The exact dimension-24 commands were

```text
/usr/bin/time -f '%e %U %S %M' \
  tools/benchmark_cartan_hunt.sh optimized \
  --fixture d24-p1-generated --workers 5 --output RUN.json

/usr/bin/time -f '%e %U %S %M' \
  tools/benchmark_cartan_hunt.sh optimized \
  --fixture d24-p22-generated --workers 5 --output RUN.json

/usr/bin/time -f '%e %U %S %M' \
  tools/benchmark_cartan_hunt.sh optimized \
  --fixture d24-p93-generated --workers 5 --output RUN.json
```

They used Python 3.12.11.  The field was `GF(2)`, paths were multiplied
left-to-right, Cartan rows were targets and columns projective sources, and
the calculation was a quotient-dual homogeneous-flag census.  Every run
ended before tails or QPA algebra/module computations.  The QPA preflight
nevertheless passed against the source-faithful Rust port at commit
`d4ffd709c8bbe9e82be2413cd05c5d20c85aaf99`.

Machine-readable record:
`rank-two-dimension24-quadratic-hh0-gf2-closure.json`.

## Route-1 benchmark

The paired theorem comparison used every one/two-arrow profile in the
complete dimension-27 census at `G<=7`: 1,142 profiles, without sampling.
The commands were

```text
/usr/bin/time -v tools/benchmark_cartan_route1_frontier.sh \
  --output RUN.json

/usr/bin/time -v tools/benchmark_cartan_route1_frontier.sh \
  --pre-quadratic-hh0 --output RUN.json
```

The benchmark tool was temporarily fixed at `G=7` for this completed
comparison.

| Measurement | Screen disabled | Screen enabled |
|---|---:|---:|
| External wall | 53.24 s | 33.50 s |
| Route-1 screen | 44.986 s | 27.969 s |
| New profile closures | 0 | 370 |
| Prescreen calls | 4,035 | 2,537 |
| GLPK calls | 2,984 | 1,854 |
| Exact Z3 audits | 1,288 | 846 |
| Survivors | 153 | 92 |

Thus the screen saves 1,130 GLPK calls and 442 exact audits; after overlap
among later screens, it reduces the survivor set by 61.  Both runs used
Python 3.12.11 and persistent Z3 5.0.0 `QF_LIA` audits on the documented
Intel i5-13500 reference machine.

Because the optimized time fell below the 40-second advancement threshold,
the Profile/Route-1 benchmark moved to the smallest narrow natural
successor, the same complete dimension-27 cover at `G<=8`.  Its current
measurement is:

```text
1,142 profiles,
370 quadratic-HH0 profile closures,
3,929 prescreen calls,
2,605 GLPK calls,
962 exact Z3 audits,
117 survivors,
63.631 seconds in profile screening,
72.33 seconds externally.
```

The failed dimension-28/G7 pilot was stopped after more than 190 seconds
during exact solver audits; it is not a benchmark or mathematical result.

Machine-readable records:
`cartan-route1-benchmark-d27-g7-quadratic-hh0-completed.json`
and
`cartan-route1-benchmark-frontier.json`.

## Full P25 prefix benchmark

The theorem must also be measured before degree-three extension, not only on
the old serialized terminal-prefix fixture.  The complete generated P25
profile was run with

```text
/usr/bin/time -v tools/benchmark_cartan_hunt.sh optimized \
  --fixture d23-p25-generated --workers 5 --output RUN.json

/usr/bin/time -v tools/benchmark_cartan_hunt.sh \
  pre-quadratic-zeroth-hochschild-homology \
  --fixture d23-p25-generated --workers 5 --output RUN.json
```

| Measurement | Screen disabled | Screen enabled |
|---|---:|---:|
| External wall | 19.71 s | 18.67 s |
| Internal total | 9.080 s | 5.411 s |
| Homogeneous cover | 3.077 s | 1.021 s |
| Quadratic parent closures | 0 | 57 |
| Avoided representative children | 0 | 5,635 |
| Avoided raw child flags | 0 | 390,565 |
| Constructed terminal orbits | 486 | 2 |

Of 59 viable degree-two parents, 57 have positive rotated intersection and
two pass.  The residual downstream counts agree exactly in both runs:
512 flat tails, 512 equal ideals, 14 action representatives, two
positive-grading closures, twelve syzygy-recurrence closures, and no bounded
GSZ residual.

This is a completed achievement and regression, not the current
Presentation/QPA benchmark: it is below the target duration and reaches no
QPA fallback.  Exact pilots on dimension-24 `P1`, `P22`, and `P93` also end
before terminal presentations, so none is an honest successor.  That lane
continues to await a harder complete natural cover with nonzero terminal and
downstream work.

Machine-readable record:
`cartan-hunt-d23-p25-quadratic-hh0-benchmark-completed.json`.

## Implementation and validation

Route-1 schema v3 stores the field-independent profile certificate and
recomputes it during validation.  Presentation schema v7 extends v6 with the
exact quadratic certificate, theorem-specific and total parent partitions,
avoided representative/raw child counts, and separate timing.  Validation
reconstructs the parent signature, stabilizer, rotation, intersection,
extension counts, stage partition, and all aggregates.  A presentation
artifact containing a quadratic closure cannot be relabeled as v6.

Legacy v4, v5, and v6 covers are promoted with identity quadratic fields.
The v6 validator still applies both its inherited prefix checks and its
universal/exact-tail `HH_0` checks; a schema dispatch audit corrected a
previous validation bypass. Complete legacy covers remain reusable, but
parked pre-v7 artifacts are requeued so unfinished work reaches the new
screen; legacy promotion no longer claims that the quadratic screen itself
was reused. The focused tests include unequal arrow counts,
mixed quadratic and Claim-43 closures, exact reuse, old-schema reconstruction,
and certificate/count tampering. The final repository suite passed 435 tests
and 18 subtests.

## Canonical implications

- Strengthen Claim 46 with the radical-cube-zero formula, the profile
  inequality, and the exact rotated-incidence screen.
- Advance the binary rank-two `gldim <= 5` frontier through dimension 24.
- Reduce the arbitrary-field dimension-24 and dimension-25 profile frontiers
  to five and three entries respectively; retain only `S15 P79` as the
  binary dimension-25 frontier.
- Run the profile inequality before Route-1 solvers and the exact incidence
  test before degree-three homogeneous extensions.
- Use presentation schema v7, preserve the D27/G7 and generated-P25
  comparisons as completed achievements, and use D27/G8 as the current
  Profile/Route-1 fixture.
