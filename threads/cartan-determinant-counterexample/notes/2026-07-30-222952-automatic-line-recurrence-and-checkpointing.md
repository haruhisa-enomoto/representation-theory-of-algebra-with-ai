# Automatic line recurrence and compact orbit checkpoints

Date: 2026-07-30T22:29:52+09:00

Agent: codex

## Status

- The generic line-recurrence screen is an exact implementation of Claims 57
  and 58. Its positive conclusion is proved/agent; every unsupported or
  resource-limited path is a completion-safe miss.
- The P9666 orbit-35 positive regression and the orbit-33--34 recurrence
  certificates are verified-computationally over `GF(2)` in the scopes below.
- The artifact compaction and orbit-audit resume boundary are implementation
  changes; they do not change the mathematical search scope.

## Generic screen

For a residual binary homogeneous orbit with a costly filtered-tail cube, the
runner now:

1. constructs the exact first nonlinear flatness chart;
2. continues it through every later exact flatness rank locus;
3. constructs one symbolic quotient chart for the complete flat family;
4. tests every nonzero source-arrow functional allowed by the completion-safe
   work budget, at both source vertices, on that same quotient chart;
5. constructs the declared line module's two actual minimal projective covers;
   and
6. applies Claim 57's exact three-block rank lower bound.

A positive lower bound proves that the line module is a direct summand of its
second syzygy on every flat tail, hence every algebra in the family has
infinite global dimension. A small family, unsupported chart, work-limit
exit, absent unit chart, or nonpositive bound returns a typed miss and
continues to the ordinary exact census. No profile identifier, orbit number,
or homogeneous-signature registry participates in witness selection.

The maintained line-module constructor now accepts either source vertex, so
both directions reuse one expensive quotient chart rather than rebuilding the
flat family after vertex rotation.

## Positive regression

The generic screen was run on homogeneous orbit 35 of
`D36-S042-(2,4)-P9666`, without a registered closure for that orbit. It selected
the source-0 functional `[0,1]`. Among `2^46` raw tails, exactly `2^22` form
the exact Boolean flat chart, and the coordinate-rank lower bound is one.
Thus the screen closes the complete flat family by
`M | Omega^2(M)`.

The exact command was:

```text
uv run python experiments/cartan-determinant-counterexample/automatic-line-recurrence-regression/verify.py
```

It wrote
`data/cartan-determinant-counterexample/automatic-line-recurrence-regression/certificate.json`
and took `151.07849163599894` seconds on the contended development machine.

Separately, homogeneous orbits 33 and 34 each have `2^21` flat tails among
`2^43` raw tails. Their declared `[1,1]` line has constant block ranks
`(1,1,3)`, hence recurrence multiplicity one. The verification also checked
two QPA fibers in each orbit, with composition-pairing rank one. The exact
command was:

```text
uv run python experiments/cartan-determinant-counterexample/p9666-orbits33-34-line-recurrence/verify.py
```

It wrote
`data/cartan-determinant-counterexample/p9666-orbits33-34-line-recurrence/certificate.json`
and took `310.5760884890042` seconds.

## Compact artifacts and restart behavior

The exact stagewise tail census previously serialized the integer identifier
of every terminal flat tail. The active P9666 artifact is
`7,571,275,004` bytes and records `278,921,216` flat tails; those explicit
integer lists dominate its storage and parse cost. New artifacts retain the
exact raw count, terminal count, and every stage record, but omit the terminal
integer list. Deep validation reconstructs the list exactly before checking
all later partitions, so coverage is unchanged.

Deep compact-cover validation now writes one atomic audit record after each
homogeneous orbit. The cache identity uses the profile together with the
source artifact's byte size and modification time. On interruption, completed
orbits are loaded and the remaining orbits are reconstructed; aggregate
presentation counts are still checked from all loaded and newly computed
audit rows. The exact homogeneous-prefix cover audit has a separate checkpoint
and explicit progress stage, because the old live run exposed it as another
costly phase after the orbit counter had already reached its terminal value.
No content hash is calculated.

This first checkpoint boundary applies to validation/reconstruction of a
completed profile artifact. First-time presentation generation still restarts
the active profile after interruption.

## Validation

The QPA binding preflight passed before the implementation work. Focused
validation included:

```text
uv run python -m pytest -q \
  tests/test_cartan_automatic_recurrence.py \
  tests/test_cartan_compact_cover_audit.py \
  tests/test_cartan_rank_two_filtered_tail_rank.py \
  tests/test_cartan_rank_two_filtered_presentations.py \
  tests/test_cartan_campaign.py \
  tests/test_cartan_campaign_cache.py -x
```

This passed `304` tests. Compact-schema, compact-reverification, and campaign
resume tests passed another `56` tests. The opposite-source line constructor
and automatic-screen unit tests passed `31` tests after the one-chart
refactor. A direct presentation-pipeline test confirms that a positive
automatic recurrence preempts the exact tail census.

## Canonical implications

- Claim 56 expands from 39 to 42 certified P9666 homogeneous orbits; orbits
  1 through 35 are now consecutively recurrence-closed.
- Claims 57--58 are now integrated as a generic automatic production screen,
  while controlled-depth and fixed-brick recurrence remain possible future
  automatic tiers.
- The autonomous-hunter guide now records compact tail serialization and
  orbit-granular deep-audit resume semantics.
- This result does not advance the certified no-counterexample dimension
  frontier.
