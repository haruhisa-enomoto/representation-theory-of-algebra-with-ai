# Complete dimension-16 `GF(2)` exclusion at global dimension at most five

Date: 2026-07-24T22:30:21+09:00
Agent: codex, with independent raw-record and coverage audit by
`rank3_d22_theory_forecast`
Status: verified-computationally

## Outcome

Let `A` be a split basic finite-dimensional algebra over `GF(2)` with
exactly two simple modules. If

```text
dim_GF(2)(A)=16       and       det C(A)=-1,
```

then

```text
gldim(A)>5.
```

This strengthens Claim 93 without rerunning QPA. It is specific to `GF(2)`
and does not assert infinite global dimension.

## Stored fifth-syzygy criterion

The compact Claim-93 certificate retained the exact `is_zero` and
`is_projective` flags at depth five in the stored minimal right-simple
resolutions. If a simple has projective dimension at most five, its fifth
syzygy is zero or projective. Thus a nonzero nonprojective fifth syzygy
forces projective dimension greater than five.

In the zero-large-tail cell, the existing exact partition is

```text
1,578 simultaneous components
1,355 theory-closed
  223 with stored resolution rows:
      205 formerly bounded
       18 recurrence-certified.
```

Every one of the 223 resolution groups has a nonzero nonprojective fifth
syzygy. In the nonzero-large-tail cell, the exact 7,561-orbit partition is

```text
1,735 structural or routed
4,585 formerly bounded, with direct resolution rows
  856 positive gradings
  372 recurrences
   13 Saorin guards.
```

The 4,955 stored resolution IDs are exactly the 4,585 bounded IDs together
with 370 same-chain recurrence IDs. Every resolution group has a nonzero
nonprojective fifth syzygy; only the bounded subset is needed for the new
bound. The other two recurrence outcomes are direct cycle records.

The structural routes and permanent certificates are those already verified
by Claim 93. If left global dimension were finite, it would equal right
global dimension, so the right-simple witnesses exclude left global
dimension at most five.

## Verification

The source certificate was first checked by its full verifier:

```text
uv run python \
  experiments/cartan-determinant-counterexample/rank-two-dimension16-gldim4-gf2-certificate-verify.py
```

The derived depth-five check is:

```text
uv run python \
  experiments/cartan-determinant-counterexample/rank-two-dimension16-gldim5-gf2-certificate.py \
  --output \
  data/cartan-determinant-counterexample/rank-two-dimension16-gldim5-gf2-certificate.json
```

It checks the source identity, the zero-tail status and recurrence coverage,
the both-tail structural and outcome partitions, exact resolution-group
coverage, and a nonzero nonprojective fifth syzygy in every resolution
group.

An independent audit also read the raw legacy QPA JSON directly. It found
exactly 205 and 4,585 bounded records in the two cells, respectively, with
zero bad depth-five flags; in fact both simples have nonzero nonprojective
fifth syzygies in every bounded record. The full source verifier's
`--legacy-cross-check` mode also passed.

## Canonical implications

- Add Claim 112.
- Close the complete split-basic two-simple dimension-16 `GF(2)` box at
  `gldim<=5`.
- A later binary dimension-16 pass need only begin at global-dimension bound
  six and may reuse the stored normal-form representatives.
