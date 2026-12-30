# Flat-minimal presentation screens

Date: 2026-07-27T06:37:19+09:00

Agent: Codex

Status: refuted for the terminal-flat minimal-section specialization; the
positive-grading optimization remains valid

> Correction (2026-07-29): terminal flatness does not imply that
> associated-graded minimal relations remain nonzero in `I/(RI+IR)`. The
> flat-minimal specialization and its benchmark are withdrawn; production
> now computes the exact quotient or supplies a separate minimality
> certificate. See
> [`2026-07-29-172959-filtered-minimality-correction.md`](2026-07-29-172959-filtered-minimality-correction.md).

## Question

Fresh-path profiling made the positive-grading and defining-relation-section
screens the dominant pre-template work in the complete dimension-23/P25
benchmark. Determine which work is mathematically necessary, retain the
generic exact boundaries for arbitrary presentations, and measure the
production specialization on the complete fixed cover.

## Positive grading

The initial presentation funnel only asks whether a positive integral arrow
weight exists. It previously called the complete grading classifier, which
also searched for a recursive Saorín guard after every positive-weight miss;
that guard was discarded at this stage and recomputed later from QPA's
reduced basis when needed.

The maintained positive-only boundary now returns the same complete
`RelationGradingCertificate` on a positive hit and returns `None` on a miss.
It does not serialize a negative grading or guard assertion. Cached positive
rows and malformed claimed-positive rows are rechecked through the same
boundary. The full grading classifier remains unchanged for callers that
need the recursive guard.

The full P25 cover has no positive hits. In a direct 1,037-row comparison
after the shared cache improvement, the full classifier took `0.854 s` and
the positive-only boundary took `0.249 s`. Positive unit fixtures compare the
returned certificates directly. Before the projected-RREF cache, fresh
profiling placed the discarded guard work at about `5.5 s`.

## Shared GF(2) reduction

The generic relation-section profile spent most of its time repeatedly
canonicalizing bit-packed binary rows while forming `JI+IJ`. The canonical
basis routine now performs forward elimination into a pivot dictionary and
one backward reduction, instead of rescanning and resorting the entire basis
after every inserted row. It retains the same descending-pivot reduced
basis. Deterministic order-independence tests and the existing exact linear
algebra suite protect that representation.

The complete grading classifier also now keeps a bounded cache of projected
RREFs inside the recursive guard. This affects only repeated exact symbolic
linear algebra and does not change a certificate.

## Terminal-flat minimal-section specialization

Let `I_0` be the homogeneous ideal attached to a quotient-dual flag, and let
`r_1,...,r_m` be the maintained minimal homogeneous relation representatives.
For a terminal-flat filtered tail, write `r_i'` for their filtered lifts and
`I=(r_1',...,r_m')`.

Terminal flatness at every radical prefix identifies the associated graded
ideal `gr(I)` with `I_0`. The classes of the `r_i'` are therefore independent
in `I/(JI+IJ)`: if a nonzero linear combination lay in `JI+IJ`, take its
least nonzero filtration degree. Its initial form would be a nonzero
combination of the chosen minimal homogeneous relation representatives in
`JI_0+I_0J`, contradicting their construction as degreewise complements to
the decomposable relation space. Since the lifts generate `I`, their classes
form a basis of `I/(JI+IJ)`.

For one endpoint and module side, the defining-section recurrence calculation
starts with the kernel `K` of the arrow-annihilation column map. The generic
algorithm maps `K` into `I/(JI+IJ)` and computes the image rank. On the
terminal-flat minimal boundary, the source map to `I/(JI+IJ)` is injective,
so its restriction to `K` is injective and the recurrence rank is exactly
`dim K`. The same canonical kernel combinations give the same witnesses;
materializing `JI+IJ` is unnecessary.

The specialized APIs are explicitly caller-certified terminal-flat/minimal
boundaries. They are not valid for arbitrary or redundant relation lists.
The generic defining-section and full-ideal APIs remain the validation
boundary and fallback for those inputs.

## Complete P25 comparison

Both final runs used:

- fixture `d23-p25-all`;
- field `GF(2)`;
- two simples, Cartan matrix `[[3,4],[7,9]]`, dimension `23`, and Loewy
  length `5`;
- right QPA modules and left-to-right path multiplication;
- the source-faithful QPA Rust port through Python package `qpa 0.1.0`;
- five spawned workers and production batches `[209,60]`; and
- one deterministic complete run per mode.

Commands:

```bash
/usr/bin/time -v tools/benchmark_cartan_hunt.sh \
  pre-flat-minimal-section --fixture d23-p25-all --workers 5
/usr/bin/time -v tools/benchmark_cartan_hunt.sh \
  optimized --fixture d23-p25-all --workers 5
```

The control uses the new positive-only grading and shared GF(2) reduction but
retains the generic `JI+IJ` quotient. Exact outcomes agree:

| Outcome | Generic section | Flat-minimal section |
|---|---:|---:|
| input representatives | 1,037 | 1,037 |
| defining-section closures | 768 | 768 |
| template closures | 269 | 269 |
| harvests / templates / replay attempts | 9 / 20 / 404 | 9 / 20 / 404 |
| deferred full-ideal tests | 0 | 0 |
| QPA fallbacks | 0 | 0 |

Timings on the reference Intel i5-13500 machine were:

| Timing | Generic section | Flat-minimal section | Change |
|---|---:|---:|---:|
| internal total | `15.166 s` | `11.442 s` | `-24.557%` |
| relation-socle stage | `5.455 s` | `1.936 s` | `-64.515%` |
| QPA wall | `8.695 s` | `8.660 s` | `-0.400%` |
| summed QPA worker | `21.366 s` | `21.300 s` | `-0.307%` |
| external wall | `25.79 s` | `22.12 s` | `-14.230%` |

QPA time is stable across the pair, so the isolated gain is the removed
`JI+IJ` work. Relative to the preceding staged-relation checkpoint, the
combined changes reduce internal time from `23.800 s` to `11.442 s`,
relation-socle time from `10.146 s` to `1.936 s`, and external wall from
`34.56 s` to `22.12 s`.

A separate complete audit constructed both generic and specialized
defining-section certificates on every row. All `1,037` certificates,
including recurrence ranks and witnesses, were equal; the audit again found
`768` closures and `269` misses. The generic and specialized passes took
`5.612 s` and `1.896 s`, respectively. The machine-readable current record is
`cartan-hunt-presentation-qpa-benchmark-frontier.json`.

## Validation

- The positive-only boundary is tested on positive, negative, and malformed
  endpoint data; its negative test fails if the recursive guard is called.
- The flat-minimal reconstructing and exact-ideal boundaries agree with the
  generic section on a filtered flat relation example.
- Existing generic tests retain a redundant relation example, protecting the
  reason that arbitrary inputs cannot use the specialization.
- Fresh and cached presentation integration tests exercise the new call
  sites, deferred full-ideal fallback, and exact context pairing.
- Changed files pass Ruff.
- The full repository test suite reports `358 passed, 18 subtests passed`.

## Canonical implications

- Use positive-only grading before QPA; compute the recursive guard only at a
  boundary that consumes it.
- Use the flat-minimal section boundary only for terminal-flat filtered lifts
  of the maintained minimal homogeneous relation basis.
- Preserve the generic section as the direct control and arbitrary-input
  verifier under benchmark mode `pre-flat-minimal-section`.
- The complete P25 fixture remains the current Presentation/QPA benchmark:
  its exact natural cover is unchanged and QPA still contributes `8.66 s`.
- Further presentation optimization should be driven by the new profile;
  another `JI+IJ` reuse layer is not justified unless defining-section work
  again becomes material.
