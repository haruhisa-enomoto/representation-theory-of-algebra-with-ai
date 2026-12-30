# Autonomous binary rank-two hunter

Date: 2026-07-26T00:10:10+09:00
Agent: codex

## Result

The general binary rank-two search is now available through the human-facing
command `tools/hunt_cartan.sh`. It takes an algebra-dimension box and a
global-dimension bound directly; the owner does not need to prepare profile
configuration files.

The exact supported scope is split-basic algebras over `GF(2)` with two
simples and Cartan determinant `-1`. The runner combines:

1. the complete Claim-14 Cartan, arrow-state, and radical-profile census;
2. the exact coupled terminal-resolution screen;
3. complete homogeneous flags and same-parity filtered tails;
4. equal-ideal and filtered-arrow-action deduplication; and
5. QPA reconstruction, structural checks, and bounded right-simple
   resolutions.

For bound `G`, the new QPA engine method computes a GSZ resolution through
`d_(G+2)` and exact semisimple homology through degree `G+1`. This recovers the
minimal projective Betti multiplicities even when the GSZ resolution is
nonminimal. Finite candidates receive an independent minimal matrix-module
check. The engine addition is committed at
`f6f9467bc0e63b9b9cededf71973952a9a859aa9`; the runner is committed at
`44df670dd21184bec53124dbb5abf41ff8f446e1`.

The run state is atomically checkpointed and exclusively locked. Resume
validation compares the complete serialized profile and decision shape.
Candidate evidence has an independent checkpoint, so continuing the same
profile cannot erase it. Status distinguishes an active owner from an
interrupted resumable run. Work inside a profile is not checkpointed: an
interruption repeats that profile.

## End-to-end validation

The fresh forced dimension-16, bound-6 replay was exact and complete:

- 22 numerical profiles;
- 19 closed by the coupled screen;
- three closed by complete presentation/QPA enumeration;
- 176 QPA representatives;
- no candidate, parked row, or operational error; and
- final outcome `closed`, with the exact box scan marked complete.

The command, conventions, software, stage times, and process measurements are
recorded in the
[`validation report`](../../../results/cartan-determinant-counterexample/cartan-hunt-autonomous-runner-validation.md)
and
`machine-readable benchmark`.
Wall time was 182.51 seconds and peak resident memory was 460,216 KiB. QPA
verification used 115.80 seconds and is the main measured cost. No quantitative
speedup is claimed against the former minimal-matrix route because its
comparison run was not completed and durably recorded.

This replay supplies no new mathematical frontier: Claim 115 already closes
dimension 16 over every field. It validates the autonomous exact workflow and
provides a realistic medium benchmark for later optimization.

## Canonical implications

- Use the bound-driven runner as the default implementation boundary for a
  generic exact binary two-simple box; retain the configuration-driven runner
  for specialized precomputed jobs.
- Judge performance changes by the complete D16/G6 benchmark and its stage
  timings, not by import-speed microbenchmarks.
- A `parked` outcome remains an explicit uncovered residual. Operational caps,
  QPA failures, and incomplete profile scans never count as closure.
