# Cartan determinant proof campaign parking handoff

Date: 2026-07-24T10:07:37+09:00
Agent: codex

Status: owner-directed parking handoff; conjecture open

Update 2026-08-18: the owner explicitly resumed the full proof-or-
counterexample campaign.  This note remains the historical handoff for the
exhausted routes; current direction is in [`../ACTIVE.md`](../ACTIVE.md).

## Owner direction

On 2026-07-24 the owner parked this conjecture because of token-priority
constraints and requested cleanup.  Do not resume the proof campaign
without new owner direction.

The completion standard was not met.  No proof or counterexample to the
Cartan determinant conjecture was obtained.

## Canonical state at parking

The campaign has forty-two durable claims.  The final two checkpoints are:

- Claim 41: the finite unshifted-semifree Rees family would orient the
  determinant if its formal special fiber remained exact, but an actual
  pure-`m_3` Nakayama algebra has nonzero special-fiber `H^2`;
- Claim 42: evaluated semifree exactness forces a filtered Hall matching,
  and every bound-quiver algebra satisfies
  `B_1^2-B_2<=C-I-B_1` entrywise.

Claim 42 corrects the status of the formal tables displayed in Claim 40.
They remain valid independence witnesses for the controlled
τ-Hochschild interval package, but they violate quadratic relation
capacity and saturate the off-diagonal arrow corners contrary to the
already canonical rank-two `J^4!=0` frontier.  The later cell-flow witness
is likewise excluded.  No determinant-negative table surviving the
combined canonical package was established.

The conjecture itself remains open.  The exact broad target is still the
finite minimal-cobar orientation theorem: a positive minimal completed
quasi-free model with finite cohomology concentrated in degree zero should
have positive generator Euler determinant.  The campaign did not prove
that theorem.

## Auditable final computation

The maintained verifier

```text
experiments/cartan-determinant-proof/
  verify-semifree-cell-flow-boundary.py
```

checks the exact filtered Hall exclusions, the scoped cell-flow witness,
and its complete controlled τ-Hochschild intervals.  It passes under
Python `3.12.11` and Ruff `0.15.22`.

## Scratch handoff

The following ignored scratch reports are intentionally retained for a
possible owner-directed resumption:

```text
.research-scratch/cartan-determinant-proof/
  last-cell-elimination/REPORT.md
  audit-cell-flow/REPORT.md
  rank2-symmetric-serre/REPORT.md
  tau-common-differential/REPORT.md
  proper-semifree-orientation/REPORT.md
  audit-proper-semifree-rees/REPORT.md
```

The common-differential report derives six-term, pullback/pushout, and
coefficient-resolution rank systems and reports exact finite tests.  It
was completed by an internal agent just before parking but was not
independently promoted to canonical state.  Its main negative conclusion
is that dimension-level naturality still does not use the actual common
maps or Yoneda multiplication.

The rank-two Serre report records two further scratch boundaries:

- if a symmetric-Cartan algebra had `pd_A DA<=1`, two-term `g`-vector
  injectivity would force semisimplicity;
- shifted trace self-duality detects symmetry but is compatible with the
  integral determinant-negative matrix `[[2,3],[3,4]]`.

These were not promoted as separate durable claims before parking.

The quadratic-capacity extension and higher radical-layer audit was
interrupted by the parking request.  Its partial scratch directories, if
present, are not canonical evidence.

## Best resumption points

If the owner later resumes this thread, the most concrete nonduplicate
directions are:

1. Use actual common `A_infinity` products and twisting maps, rather than
   only their ranks, to strengthen the filtered Hall and coefficient
   systems.
2. Extend the quadratic initial-relation inequality through the full
   radical filtration and combine it with both-side finite-resolution
   constraints; do not reuse the already excluded saturated-arrow tables.
3. Construct a coordinate-independent comparison between the augmented
   semifree Rees determinant line and the integral Cartan coordinate line,
   then orient its endpoint.  Torsion valuations alone are insufficient.
4. In the symmetric rank-two branch, study the higher-amplitude Serre
   defect; numerical identity and two-term methods are exhausted.

These are handoff points, not authorized active work while the thread is
parked.

## Repository state

The proof-thread checkpoint consists only of its claims, ledger, two final
notes, and maintained verifier.  Unrelated modified and untracked files in
the shared worktree belong to the active counterexample and boundedness
campaigns and were left untouched.
