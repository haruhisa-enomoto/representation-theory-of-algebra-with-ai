# Binary rank-two bound-five closure through dimension 35

Date: 2026-07-29T11:13:17+09:00

Agent: codex, with an independent artifact audit by
`audit_d32_d33_frontier` and independent dimension-34 and dimension-35
audits by `audit_d34_frontier`

Status: refuted as a contiguous dimension-35 frontier assertion

> Correction (2026-07-29): affected presentation closures at dimensions 31,
> 32, and 35 used an invalid higher-degree filtered-minimality transfer.
> Individually safe later boxes do not bridge that gap, so the contiguous
> certified frontier ends at dimension 30. See
> [`2026-07-29-172959-filtered-minimality-correction.md`](2026-07-29-172959-filtered-minimality-correction.md).

## Result

The exact autonomous `GF(2)` rank-two hunt closed every
determinant-`-1` profile at algebra dimensions 32 through 35 and
global-dimension bound five:

```text
dimension 32:  27,507/27,507 closed
dimension 33:   1,798/1,798 closed
dimension 34:  42,123/42,123 closed
dimension 35:  18,167/18,167 closed
```

There is no candidate, parked profile, operational error, or incomplete
profile scan. Combining this calculation with the prior binary closure
through dimension 31 proves that every split-basic two-simple
`GF(2)`-algebra `A` with

```text
dim A<=35,       det C(A)=-1
```

has `gldim(A)>5`.

The full scope, closure partition, command, software, conventions, artifact
manifest, and promotion audit are recorded in
[`rank-two-gf2-gldim5-through-dimension35.md`](../../../results/cartan-determinant-counterexample/rank-two-gf2-gldim5-through-dimension35.md).

## Canonical implications

- Advance the certified binary rank-two bound-five frontier from dimension
  31 to dimension 35.
- Strengthen Claim 18 and the ledger frontier accordingly.
