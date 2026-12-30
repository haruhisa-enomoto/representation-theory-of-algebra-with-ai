# Complete dimension-16 `GF(2)` exclusion at global dimension at most four

Date: 2026-07-24T15:05:37+09:00
Agent: codex, with extraction and coverage audit by `dim16_residual_cost`
Status: verified-computationally

## Outcome

Let `A` be a split basic finite-dimensional algebra over `GF(2)` with
exactly two simple modules. If

```text
dim_GF(2)(A)=16       and       det C(A)=-1,
```

then

```text
gldim(A)>4.
```

This is a `GF(2)` statement. It does not cover arbitrary characteristic-two
fields, nonsplit algebras, or the residual cells over a general field, and
it does not assert that every bounded computational row has infinite global
dimension.

## Reduction to two residual cells

Claim 15 gives, up to opposition and simultaneous vertex relabeling,

```text
C=[[3,4],[4,5]]
```

and arrow pairs `(2,2)`, `(2,3)`, and `(3,3)`. Claims 41 and 53
permanently exclude the first two over every field.

For direct `(3,3)`, Claims 49--51, 55, and 57--65 give an
arbitrary-field normal-form cover and close every cell or stratum except
the following finite-field residuals:

```text
G=(8,6), Aker=(7,6): zero large quadratic-to-quartic tail;
G=(8,6), Aker=(7,5): nonzero large quadratic-to-quartic tail.
```

The computation below covers those two residuals over `GF(2)`. Thus it
uses the canonical reductions; it is not a fresh enumeration of all
dimension-16 quiver presentations.

## The `Aker=(7,6)` residual

The corrected simultaneous-tail census has

```text
9,464 tight labeled points
1,578 simultaneous components.
```

The existing theory closes `1,355` components. The remaining `223`
components match the stored QPA records one-for-one and in order. For each
component, at least one simple has both

```text
Omega^4 nonzero and nonprojective,
Omega^5 nonzero.
```

The compact certificate retains every component representative and groups
identical depth-four/depth-five resolution signatures without discarding
their representative IDs.

## The `Aker=(7,5)` residual

The corrected both-tail census begins with

```text
10,040 tight quadratic three-planes,
632,520 raw nonzero-tail states,
628,338 top-safe nonzero-tail states.
```

The exact coupled affine action gives `7,561` full-presentation orbits.
An independent elementary `GF(2)` implementation reproduced the affine
action, all orbit counts, all emitted representatives, the structural
witness counts, and the `24+24` graph-free orientation split.

The exclusive orbit partition is

```text
1,735 structural/routed,
5,826 carrying stored QPA-result payloads.
```

The structural witnesses close or route these `1,735` orbits exactly as
follows:

```text
1,352 reach theory-closed zero-tail components,
  223 map bijectively to all 223 zero-tail direct-Omega components,
  112 hit an exact top obstruction,
   48 have graph-free recurrences.
```

The tracked verifier checks the `223`-to-`223` cross-cell bijection at the
level of quadratic subspaces, not merely basis tuples. The `5,826` stored
QPA-result orbits have the following disjoint proof-modality partition:

```text
4,955 direct Omega^4/Omega^5 witnesses,
  856 positive integral grading weights,
   13 Saorin guard sequences,
    2 direct syzygy-summand cycles.
```

Of the `4,955` direct witnesses, `4,585` were formerly recorded only as
`bounded_unresolved`, while `370` also carry a stronger same-chain
recurrence. The two other recurrence outcomes are the direct cycle records.

## Homological conclusion

The stored QPA engine computed right modules, with paths and right actions
multiplying left-to-right. A nonzero nonprojective fourth syzygy of a right
simple gives right projective dimension greater than four; the independently
stored nonzero fifth syzygy records the same obstruction directly.

If the left global dimension of a finite-dimensional algebra were at most
four, it would be finite and would agree with the right global dimension.
Thus any one of these right-simple witnesses contradicts `gldim(A)<=4`.
The positive grading, Saorin guard, top obstruction, structural recurrence,
and direct-cycle records give the stronger infinite-global-dimension
conclusion on their own respective strata. The `223` cross-cell routes use
the zero-tail direct syzygy witnesses rather than an independent theory
closure. Therefore every presentation in both residual cells has global
dimension greater than four.

Together with the arbitrary-field reductions of all other cells, this
proves the outcome.

## Durable certificate

The grouped certificate is:

- `rank-two-dimension16-gldim4-gf2-certificate.json`

Its builder and verifier are:

- [`rank-two-dimension16-gldim4-gf2-certificate-build.py`](../../../experiments/cartan-determinant-counterexample/rank-two-dimension16-gldim4-gf2-certificate-build.py)
- [`rank-two-dimension16-gldim4-gf2-certificate-verify.py`](../../../experiments/cartan-determinant-counterexample/rank-two-dimension16-gldim4-gf2-certificate-verify.py)

The certificate was extracted from five ignored legacy artifacts:

1. the corrected zero-tail simultaneous census;
2. the zero-tail depth-five QPA output;
3. the both-tail exact affine-orbit census;
4. the merged four-shard both-tail QPA output;
5. the independent both-tail affine-action audit.

Their exact relative paths, stored byte sizes, available source commands,
and shard intervals are embedded in the certificate.

The standalone verification command is

```text
uv run python experiments/cartan-determinant-counterexample/rank-two-dimension16-gldim4-gf2-certificate-verify.py
```

It verifies the complete representative partitions, all resolution
booleans, proof-modality coverage, structural witness linkage, the schema
and linkage of stored grading/guard/cycle payloads, and embedded
independent-audit counts.

When the five ignored sources are present, the stronger local command

```text
uv run python experiments/cartan-determinant-counterexample/rank-two-dimension16-gldim4-gf2-certificate-verify.py --legacy-cross-check
```

re-extracts the certificate in memory with its recorded timestamp and
requires exact object equality. The canonicalization run completed this
cross-check without invoking QPA.

## Software and provenance

- Certificate generated: `2026-07-24T14:25:45+09:00`
- Extraction and verifier: Python `3.12.11`, standard library only
- Stored algebra backend: `qpa-rust Python binding 0.1.0`
- Coefficient field: `GF(2)`
- Module side: right modules
- Cartan representative: `[[3,4],[4,5]]`
- Loewy length in the QPA validation records: `5`
- QPA rerun for this checkpoint: none

The verifier checks stored exact `is_zero` and `is_projective` fields and
their exhaustive linkage; it does not independently recompute the QPA
module category. The both-tail census has a separately implemented
elementary finite-action audit, but that audit likewise does not duplicate
the module computations.

No standalone source or machine output was found for the earlier reported
independent zero-tail audit. The zero-tail conclusion therefore rests on
the corrected census artifact, its complete `1,578=1,355+223` partition,
and exact linkage of all `223` residual components to stored QPA traces.

The original both-tail discovery command used `--resume`. The durable
artifact is a checked certificate for that completed computation, not a
claim that the entire discovery run was replayed from a blank state.

Human-readable computation record:

- [`rank-two-dimension16-gldim4-gf2-certificate.md`](../../../results/cartan-determinant-counterexample/rank-two-dimension16-gldim4-gf2-certificate.md)

## Canonical implications

- The complete split-basic two-simple dimension-16 `GF(2)` box is empty at
  `gldim<=4`.
- The two residual cells remain open for an arbitrary-field `G=4` theorem
  and for permanent exclusion. The binary bounded rows themselves are not
  promoted to infinite-global-dimension statements.
