# Dimension-16 `GF(2)` global-dimension-five certificate

Date: 2026-07-24T22:30:21+09:00
Agent: codex, with independent raw-record and coverage audit by
`rank3_d22_theory_forecast`
Status: verified-computationally

## Result and scope

Every split basic finite-dimensional `GF(2)`-algebra `A` with exactly two
simple modules,

```text
dim_GF(2)(A)=16,       det C(A)=-1,
```

satisfies `gldim(A)>5`.

The result depends on the complete normal-form and certificate coverage in
Claim 93. It does not cover another field, nonsplit algebras, or infinite
global dimension.

## Derivation from the stored certificate

The Claim-93 certificate records minimal right-simple resolution rows at
depths four and five. A nonzero nonprojective fifth syzygy implies right
projective dimension greater than five.

The zero-large-tail certificate contains 223 direct-resolution components:
205 formerly bounded components and 18 already recurrence-certified
components. All 223 have a nonzero nonprojective fifth syzygy.

For the nonzero-large-tail cell, 4,955 orbit IDs have direct resolution
rows. These are exactly the 4,585 formerly bounded IDs and 370 of the 372
recurrence IDs. All have a nonzero nonprojective fifth syzygy. The remaining
orbits are already covered by the structural routes, positive gradings,
recurrences, guards, and cycles verified in Claim 93.

Finite left and right global dimensions agree for finite-dimensional
algebras. Hence the stored right-module rows exclude left global dimension
at most five.

## Artifacts and command

- Derived verifier:
  [`rank-two-dimension16-gldim5-gf2-certificate.py`](../../experiments/cartan-determinant-counterexample/rank-two-dimension16-gldim5-gf2-certificate.py)
- Derived machine-readable result:
  `rank-two-dimension16-gldim5-gf2-certificate.json`
- Source certificate:
  `rank-two-dimension16-gldim4-gf2-certificate.json`
- Source verifier:
  [`rank-two-dimension16-gldim4-gf2-certificate-verify.py`](../../experiments/cartan-determinant-counterexample/rank-two-dimension16-gldim4-gf2-certificate-verify.py)

Run the source verifier and then derive the result:

```text
uv run python \
  experiments/cartan-determinant-counterexample/rank-two-dimension16-gldim4-gf2-certificate-verify.py

uv run python \
  experiments/cartan-determinant-counterexample/rank-two-dimension16-gldim5-gf2-certificate.py \
  --output \
  data/cartan-determinant-counterexample/rank-two-dimension16-gldim5-gf2-certificate.json
```

- Derivation language: Python `3.12.11`, standard library only
- Stored algebra backend: `qpa-rust` Python binding `0.1.0`
- Coefficient field: `GF(2)`
- Module side: right
- Path convention: paths and right actions multiply left-to-right
- Nondeterminism: none except the informational generation timestamp
- New QPA computation: none

The independent audit checked the raw legacy JSON and found no bounded
record with a zero or projective fifth syzygy. It also passed the source
verifier's full legacy re-extraction comparison.
