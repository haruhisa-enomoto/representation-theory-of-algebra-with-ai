# Rank-three dimension-33 global-dimension-three pair frontier

Date: 2026-07-25T15:16:19+09:00
Agent: codex, with exact computation by `d32_resume` and promotion audit by
`d33_pair_promotion_audit`
Status: proved/agent (necessity of the pair screens);
verified-computationally (exact pair census)

## Result and scope

Assume the standard conventions for finite-dimensional split basic algebras,
their Cartan matrices `C`, and their arrow matrices `R`. For an algebra over
an arbitrary field with exactly three simple modules,

```text
dim A=33, det C=-1, gldim(A)<=3,
```

and strongly connected ordinary quiver, the pair `(C,R)`, up to simultaneous
vertex permutation and opposition, belongs to the recorded list of `5,190`
pairs.

This is a necessary pair-level reduction, not a dimension-33 closure. The
recorded pairs need not be realizable by algebras, and their radical-layer
profiles have not been exhausted.

## Exact census

The complete loopless strongly connected numerical pair census gives:

```text
weak Cartan compositions                         48,903,492
labeled determinant-minus-one Cartans               143,769
strongly connected labeled pairs                264,981,516
two-sided nonnegative second-syzygy pairs        103,830,597
length-three-capacity labeled pairs              100,660,836
represented Cartan orbits                              8,671
pair orbits                                        8,391,749
pair-relay survivors                                  5,190
```

The full pair-orbit size distribution is

```text
size 3:          6
size 6:      6,683
size 12: 8,385,060.
```

Its weighted sum is `100,660,836`. Claim 116's profile-independent terminal
relay partitions all `8,391,749` pair orbits and leaves exactly `5,190`.

## Verification and computation boundary

The exact run took `3,417.446473` seconds and had peak resident memory
`5,196,784 KiB` on the recorded machine. The result was installed
atomically. The driver uses an output-specific advisory lock, so duplicate
runs against the same output are safe; it is not checkpoint-resumable, and
an interruption before final installation requires restarting the pair
census.

The compact verifier checks the aggregate census identities and weighted
orbit checksum, then freshly checks all `5,190` survivors for scope,
canonicality, two-sided numerical conditions, length-three capacity, and
the pair relay. It does not independently regenerate all `8,391,749` pair
orbits.

Artifacts:

- `pair-relay.json`
- `pair-verification.json`
- [`pair_relay.py`](../../experiments/cartan-determinant-counterexample/rank-three-dimension33-gldim3/pair_relay.py)
- [`verify.py`](../../experiments/cartan-determinant-counterexample/rank-three-dimension33-gldim3/verify.py)

The exact original invocation is retained in the pair artifact. The promoted
driver provides the same complete computation from maintained
`lib.cartan_search` APIs. CPython `3.12.11` was used; no QPA computation is
involved at this numerical stage.

## Remaining work

The next exact input is the stored list of `5,190` pair survivors. A bounded
profile pilot censored all eight most expensive proxy-selected pairs at 180
seconds. Scaling the completed dimension-32 production run suggests roughly
`4.3` wall hours with eight workers, but this is only a scheduling scenario,
not a confidence interval or runtime bound. An uncensored extreme-pair pilot
is needed before launching that profile stage.
