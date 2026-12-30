# Cartan hunt theory-screen benchmark

Date: 2026-07-26

Agent: Codex

Status: verified-computationally

This benchmark measures exact, generic theory screens added to the autonomous
binary rank-two runner. It does not extend the mathematical frontier and does
not use the partial dimension-24 or dimension-25 profile notes.

## Changes

Route 1 now couples terminal degrees only when their common left/right maximum
survives the strongest dimension-wide global-dimension lower bound. It never
raises the projective-dimension floor of an individual simple. Profiles whose
two source projectives have equal Loewy length close immediately by Claim 8.

After the complete filtered-isomorphism cover is built, each relation support
is tested for a strictly positive integral arrow weight. Claim 5 closes an
exactly certified positive-graded presentation before QPA. The certificate and
encoded relations are stored together and recomputed by artifact validation.
The same classification is applied when an older presentation cover is reused
at a larger global-dimension bound.

Claim 42 then closes any residual presentation having a nonzero pure
quadratic top-socle intersection. Its exact certificate recovers the pure
quadratic relation spaces after all higher-tail cancellations and stores the
four right/left intersection bases.

For each residual quotient, QPA first verifies the exact algebra structure and
computes a completely reduced Gröbner basis. The exact recursive-guard
criterion from `cartan-determinant-proof:1` then decides whether the associated
Saorín monoid is aperiodic. Counterexample Claim 2 closes a successful guard
before a projective resolution. This screen is deliberately not applied to
the original relation generators, which need not satisfy the required
no-proper-subrelation hypothesis.

## Workload and result

The fresh, uncached development replay was:

```bash
/usr/bin/time -v -o RUN.time tools/hunt_cartan.sh \
  --dimension 16 \
  --max-global-dimension 6 \
  --recompute-known \
  --no-shared-cache \
  --progress off \
  --workers 5 \
  --run-dir RUN
```

All 22 profiles closed and the scan was complete. Route 1 closed 19 profiles,
including eight uniform-Loewy short circuits. The remaining three profiles
still produced the same complete 176-representative presentation cover.
Positive grading closed 163 representatives—51 path-length homogeneous and
112 with nonzero filtered tails. Quadratic top-socle recurrence closed 4 of
the remaining 13 before QPA. The reduced-basis recursive guard closed 3 more,
leaving 6 bounded QPA resolutions. All 6 exceeded the requested
global-dimension bound.

| Measurement | Unscreened | Positive grading | Reduced guard | Top-socle |
| --- | ---: | ---: | ---: | ---: |
| Wall time | 68.65 s | 39.01 s | 35.46 s | 34.81 s |
| QPA-stage wall time | 33.85 s | 7.49 s | 5.77 s | 5.37 s |
| Bounded resolutions | 176 | 13 | 6 | 6 |
| Peak resident memory | 438,412 KiB | 330,656 KiB | 331,356 KiB | 331,332 KiB |

Relative to the preceding reduced-guard runner, the top-socle screen reduces
end-to-end wall time by 1.8% and QPA-stage wall time by 7.0%; its exact test
takes 0.0014 seconds. Relative to the unscreened runner, the cumulative
wall-time reduction is 49.3% (`1.97x`). Homogeneous-cover construction remains
the largest recorded presentation stage at 13.06 seconds.

The QPA preflight passed and the finished run was accepted again by the normal
status validator. Test counts in the machine-readable record are from the
final checkpoint. These are one-run measurements on an Intel i5-13500 under
WSL2, not universal scaling claims.

The machine-readable record is
`cartan-hunt-theory-screen-benchmark.json`.
The primary QPA-sensitive comparison is now
[`cartan-hunt-medium-theory-screen-benchmark.md`](cartan-hunt-medium-theory-screen-benchmark.md).
