# Autonomous binary rank-two Cartan hunter

Date: 2026-07-26

Status: verified-computationally

Scope: exact `GF(2)` replay at algebra dimension 16 and global-dimension
bound 6. This report does not extend the canonical no-counterexample frontier:
dimension 16 was already closed over every field by
[Claim 115](../../threads/cartan-determinant-counterexample/CLAIMS.md#115-the-complete-rank-two-dimension-16-target-has-infinite-global-dimension).

## Supported search

`tools/hunt_cartan.sh` accepts an algebra-dimension interval and a
global-dimension bound. Its present exact scope is split-basic algebras over
`GF(2)` with two simple modules and Cartan determinant `-1`.

For each requested dimension it enumerates the complete necessary numerical
profile census, applies the coupled terminal-resolution screen, and constructs
the complete filtered presentation cover for every surviving profile within
the recorded operational caps. Equal ideals and filtered arrow changes are
deduplicated before QPA reconstructs and checks each retained quotient.

The QPA calculation uses right modules and left-to-right path multiplication.
For a requested bound `G`, it constructs the possibly nonminimal GSZ
resolution through `d_(G+2)`, reduces the differentials modulo the arrow
ideal, and computes vertexwise homology through degree `G+1`. These homology
dimensions are the exact minimal projective Betti multiplicities. A reported
finite candidate is independently checked by QPA's minimal matrix-module
resolution.

An operational cap or error gives `parked`, never `closed`. Resumption is
profile-granular, and a candidate receives its own checkpoint before any
continuation. The status command distinguishes a live lock from an interrupted
resumable run.

## Release benchmark

The maintained medium benchmark was a fresh forced replay at algebra dimension
16 and global-dimension bound 6:

```bash
/usr/bin/time -v tools/hunt_cartan.sh \
  --dimension 16 \
  --max-global-dimension 6 \
  --recompute-known \
  --run-dir .research-scratch/cartan-determinant-counterexample/benchmark-d16-g6-release-f6f9467
```

The exact census contained 22 profiles. Route 1 closed 19; the complete
presentation/QPA route closed the other three after checking 176 QPA
representatives. The run finished `closed`, with all 22 profiles fully scanned
and no parked or error row.

Wall time was 182.51 seconds and peak resident memory was 460,216 KiB. The
recorded profile stages used 4.74 seconds in Route 1, 35.58 seconds in
homogeneous-cover construction, and 115.80 seconds in QPA verification. QPA
therefore remains the main measured end-to-end cost; one-time import work is
not a meaningful optimization target.

The earlier minimal-matrix route did not produce a complete, durably recorded
comparison run, so this report claims no numerical speedup ratio against it.
Both routes compute exact Betti data; the maintained benchmark establishes the
new route's end-to-end cost directly.

## Software and validation

The runner code is repository commit
`44df670dd21184bec53124dbb5abf41ff8f446e1`. It uses `qpa-rust` 0.1.0 from
the adjacent source-faithful port at commit
`f6f9467bc0e63b9b9cededf71973952a9a859aa9`. Every benchmark QPA certificate
records that port commit, `GF(2)`, right-module handedness, and the presentation
conventions.

The engine validation passed 215 `qpa-core` tests and 209 `qpa-gbnp` tests in
both standard and GMP configurations, plus 361 Python binding tests. The
repository QPA smoke check and 51 focused campaign, bounded-resolution,
candidate, CLI, resume, and filtered-presentation tests passed after rebuilding
the editable binding from the committed engine.

The machine-readable benchmark summary is
`cartan-hunt-d16-g6-benchmark.json`.
