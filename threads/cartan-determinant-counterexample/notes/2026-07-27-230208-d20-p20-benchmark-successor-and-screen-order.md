# D20/P20 benchmark successor and universal-before-gauge order

Date: 2026-07-27T23:02:08+09:00

Agent: codex

Status: verified-computationally

## Exact successor scope

The new Presentation/QPA benchmark is the complete split-basic `GF(2)`
homogeneous cover

```text
D20-direct-(3,2)-P20
Cartan matrix ((4,5),(5,6))
arrows (3,2)
radical layers ((3,2),(2,3),(2,2),(1,2),(0,1))
global-dimension bound 5
```

This direct historical orientation is the opposite of the current canonical
profile `D20-S002-(2,3)-P19`. The benchmark loader certifies that opposition
against the current census rather than trusting the historical profile
number.

The durable source uses an older homogeneous-cover schema. It contains 680
terminal signatures of total raw weight 218,673, but records only each
stabilizer order and orbit size. The maintained loader reconstructs every
stabilizer inside

```text
GL(3,2) x GL(2,2), order 1,008,
```

checks the signatures and ideal closure, every orbit-stabilizer identity,
the terminal stabilizer distribution, and the total raw weight, and appends
the terminal zero layer. Stabilizer testing proceeds degree by degree with
early rejection.

The complete optimized cover has:

| Quantity | Exact value |
|---|---:|
| terminal homogeneous orbits | 680 |
| homogeneous raw weight | 218,673 |
| raw tail assignments | 1,103,872 |
| universal `HH_0` closures | 670 |
| raw tails covered universally | 1,093,632 |
| residual homogeneous orbits | 10 |
| residual raw tails | 10,240 |
| flat tails | 832 |
| equal ideal classes | 832 |
| filtered-isomorphism classes | 27 |
| filtered-action steps | 10,496 |
| positive-grading closures | 15 |
| quadratic top-socle closures | 8 |
| reduced-basis Saorin closures | 2 |
| QPA syzygy-recurrence closures | 2 |
| final QPA residuals | 0 |

QPA is genuinely reached: four filtered representatives enter the QPA
fallback. Two close by reduced-basis Saorin certificates and two by exact
QPA syzygy recurrence, so no bounded-resolution row remains.

The QPA preflight used the Python binding to the Rust engine at port commit
`d4ffd709c8bbe9e82be2413cd05c5d20c85aaf99`; its smoke computation passed.
The benchmark uses right modules, left-to-right path multiplication, and the
repository Cartan convention `rows=targets, columns=projective sources`.
The maintained benchmark, presentation, cache, and gauge suite passed all
104 relevant tests.

## Exact screen-order improvement

The initial optimized pilot ran the single-jump gauge certificate before the
universal affine-ideal `HH_0` certificate. On this complete cover the gauge
criterion closes no orbit but spends 9.214 seconds, mostly on the 670 orbits
that universal `HH_0` subsequently closes.

Both screens are exact terminal closures, so testing universal `HH_0` first
does not change the mathematical cover. Production now computes the universal
certificate first and invokes the more expensive gauge certificate only on
its ten residual orbits.

The paired complete-cover measurements are:

| Stage | Gauge first | Universal `HH_0` first |
|---|---:|---:|
| serialized-cover validation | 4.754 s | 4.723 s |
| universal and per-tail `HH_0` | 0.265 s | 0.258 s |
| single-jump gauge | 9.214 s | 0.133 s |
| internal pipeline | 18.498 s | 9.731 s |
| total including source validation | 23.252 s | 14.455 s |

Every exact count above is identical. The total saving is 8.797 seconds, or
37.8%. A gauge-disabled control took 14.013 seconds including source
validation and gave the same counts, consistent with the optimized ordering
paying only the small residual gauge cost.

The 14.455-second duration is below the benchmark sizing guide, but this is
the smallest natural complete known cover that still exercises tail census,
ideal equality, filtered action, theory screens, and QPA. It is therefore the
current default; P7 remains the complete generated regression for changes to
the homogeneous constructor and Claim 51.

Local machine-readable outputs:

```text
data/cartan-determinant-counterexample/
  cartan-hunt-d20-p20-complete-successor-pilot.json
  cartan-hunt-d20-p20-complete-gauge-disabled-control.json
  cartan-hunt-d20-p20-universal-before-gauge-benchmark-completed.json
  cartan-hunt-d26-p7-universal-before-gauge-regression.json
```

## Canonical implications

- Make `d20-p20-complete` the default Presentation/QPA benchmark.
- Validate the legacy direct profile through its current canonical opposite.
- Run universal affine-ideal `HH_0` before single-jump gauge analysis.
- Retain P7 as the homogeneous-construction and gauge-closure regression.
