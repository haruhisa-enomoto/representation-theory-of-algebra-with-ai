# P1214 affine-HH0 row-bound audit

Date: 2026-07-29

Agent: codex

## Scope

This exact `GF(2)` audit re-evaluates all 30 homogeneous orbits in the
completed presentation cover of `D31-S046-(4,2)-P1214`. It compares the old
aggregate coefficient-span HH0 bound with the new fixed-span residual-row
bound. It performs no QPA computation.

## Command

Run from the repository root:

```text
PYTHONPATH=. uv run python experiments/cartan-determinant-counterexample/verify_p1214_affine_hh0_row_bound.py --source data/cartan-determinant-counterexample/p1214-affine-hh0-row-bound-20260729/source-presentation-v13.json --output data/cartan-determinant-counterexample/p1214-affine-hh0-row-bound-20260729/audit.json
```

Program:
[`verify_p1214_affine_hh0_row_bound.py`](../../experiments/cartan-determinant-counterexample/verify_p1214_affine_hh0_row_bound.py)

Machine-readable output:
`data/cartan-determinant-counterexample/p1214-affine-hh0-row-bound-20260729/audit.json`

Preserved input:
`data/cartan-determinant-counterexample/p1214-affine-hh0-row-bound-20260729/source-presentation-v13.json`

## Software and conventions

- Python `3.12.11`, run through the repository `uv` environment.
- Exact packed-integer linear algebra from `lib.cartan_rank_two` over
  `GF(2)`; no QPA call and no module-side convention is involved.
- The input uses quotient-dual homogeneous signatures and the repository's
  bipartite path-bit coordinates. The profile artifact has
  `cartan-campaign-profile-result-v1` and its completed presentation cover has
  `cartan-campaign-presentation-qpa-v13`.

## Result

Exactly orbits `3,4,13,17,22,23` are newly closed universally while their
coefficient spans still fill the cyclic trace space. Each has cyclic
dimension and coefficient rank `220`, fixed projected rank `211`, eight
residual affine rows, and evaluated-rank upper bound `219`.

The screen therefore avoids `75,497,472` raw tail assignments. The previous
complete cover explicitly retained and checked `180,224` flat tail
assignments across those six orbits before closing them by HH0.

The mathematical proof and implementation interpretation are in
[`2026-07-29-084030-affine-hh0-fixed-span-row-bound.md`](../../threads/cartan-determinant-counterexample/notes/2026-07-29-084030-affine-hh0-fixed-span-row-bound.md).
