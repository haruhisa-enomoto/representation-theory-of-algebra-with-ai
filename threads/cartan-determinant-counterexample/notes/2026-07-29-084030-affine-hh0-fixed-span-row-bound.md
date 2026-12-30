# Affine HH0 fixed-span row bound

Date: 2026-07-29T08:40:30+09:00

Agent: codex, with independent proof and implementation audit by
`audit_dim3_canonical`

Status: proved/agent; verified-computationally on the stated binary P1214
cover

## Statement

Let `Z` be a finite-dimensional vector space and let

```text
r_j(x)=b_j+sum_i x_i e_(j,i)
```

be affine row templates over a field. Suppose exact fixed-span reduction
finds a subspace `F<=Z` of dimension `f` contained in
`span_j r_j(x)` for every specialization `x`, and leaves `N` residual affine
row templates modulo `F`. Let `U` be the span of all constant and coefficient
vectors and put `d=dim U`. Then every specialization satisfies

```text
rank span_j r_j(x) <= min(d,f+N).                     (1)
```

For the filtered rank-two presentation search, take `Z=V/C`, the cyclic
trace quotient in Claim 45, and let `c=dim Z`. Hence

```text
dim HH_0 >= 2+c-min(d,f+N).                           (2)
```

If `min(d,f+N)<c`, every tail specialization is incompatible with finite
global dimension and the full raw tail cube closes before flatness
enumeration.

## Proof

The coefficient-span bound `rank<=d` is immediate. Fixed-span reduction
starts from constant rows and repeatedly promotes the base of any affine row
whose coefficient vectors already lie in the current fixed span. Such a row
evaluates to its base modulo that span at every specialization, so promotion
preserves the assertion that the resulting `F` is contained in every
specialized row span.

Modulo `F`, each of the `N` remaining affine templates evaluates to one
vector. Their specialized span therefore has rank at most `N`, proving
`rank<=f+N` and hence (1). Formula (2) is Claim 45's exact cyclic-trace
formula. No enumeration of the parameter cube is involved.

## Implementation and exact P1214 audit

The binary implementation now applies the existing exact
`gf2_prepare_filtered_rank` reduction to the projected affine ideal rows and
records `f`, `c-f`, `q`, and the combined upper bound. Presentation schema
`v14` rejects older cached certificates and recomputes the enlarged payload.

On the completed 30-orbit binary cover of
`D31-S046-(4,2)-P1214`, the old coefficient-span test missed exactly six
orbits later closed by explicit tail work: `3,4,13,17,22,23`. For each,

```text
c=220,       d=220,       f=211,       N=8,
min(d,f+N)=219.
```

Thus (2) gives `dim HH_0>=3` uniformly. The new screen bypasses
`75,497,472` raw tail assignments in total. The completed old cover had
enumerated `180,224` flat tails across these six orbits before obtaining the
same closure. A permanent integration regression reconstructs orbit 3 and
checks that the universal certificate preempts its `2^24` tail census.

The exact audit command from the repository root was

```text
PYTHONPATH=. uv run python experiments/cartan-determinant-counterexample/verify_p1214_affine_hh0_row_bound.py --source data/cartan-determinant-counterexample/p1214-affine-hh0-row-bound-20260729/source-presentation-v13.json --output data/cartan-determinant-counterexample/p1214-affine-hh0-row-bound-20260729/audit.json
```

This audit is exact finite linear algebra over `GF(2)` and does not call QPA.
The copied source artifact preserves the completed presentation-v13 cover
before the production checkout recomputes it under schema v14.
The human-readable manifest is
[`cartan-p1214-affine-hh0-row-bound.md`](../../../results/cartan-determinant-counterexample/cartan-p1214-affine-hh0-row-bound.md).

## Canonical implications

- Strengthen Claim 45's universal affine-tail bound from `d` to
  `min(d,f+N)`.
- Apply the row-count screen before every exact flat-tail census.
- Treat the six P1214 orbits as a regression demonstrating a material
  production gain, not as a new counterexample frontier.
