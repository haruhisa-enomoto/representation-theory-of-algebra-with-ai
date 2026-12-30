# Dimension-16 `GF(2)` global-dimension-four certificate

Date: 2026-07-24T15:04:58+09:00
Agent: codex, with extraction and coverage audit by `dim16_residual_cost`
Status: verified-computationally

## Question and scope

This package verifies:

```text
If A is a split basic GF(2)-algebra with exactly two simple modules,
dim_GF(2)(A)=16, and det C(A)=-1, then gldim(A)>4.
```

It uses the existing arbitrary-field normal-form reductions to the two
residual direct-`(3,3)` cells and extracts their already completed `GF(2)`
censuses and QPA resolution records. It does not enumerate the complete
presentation space again and does not extend the conclusion to another
field.

## Conventions and encoding

- Cartan rows index terminal simples and columns index projective sources.
- The unique Cartan representative is `[[3,4],[4,5]]`.
- QPA computed right modules, with paths and right actions multiplying
  left-to-right.
- The stored engine identity is `qpa-rust Python binding 0.1.0`.
- A nonzero nonprojective fourth right syzygy in a stored minimal resolution,
  independently accompanied there by a nonzero fifth syzygy, proves right
  projective dimension greater than four. Finite-dimensional left and right
  global dimensions agree whenever finite.

## Implementation

- Builder:
  [`rank-two-dimension16-gldim4-gf2-certificate-build.py`](../../experiments/cartan-determinant-counterexample/rank-two-dimension16-gldim4-gf2-certificate-build.py)
- Verifier:
  [`rank-two-dimension16-gldim4-gf2-certificate-verify.py`](../../experiments/cartan-determinant-counterexample/rank-two-dimension16-gldim4-gf2-certificate-verify.py)
- Extraction and verification language: Python `3.12.11`, standard library
  only
- Algebra backend of the stored source records: `qpa-rust` Python binding
  `0.1.0`
- Nondeterminism: none
- QPA rerun during canonicalization: none

When the five ignored legacy artifacts are locally present, rebuild the
grouped certificate with:

```text
uv run python \
  experiments/cartan-determinant-counterexample/rank-two-dimension16-gldim4-gf2-certificate-build.py
```

Verify the tracked certificate alone:

```text
uv run python \
  experiments/cartan-determinant-counterexample/rank-two-dimension16-gldim4-gf2-certificate-verify.py
```

When the ignored legacy artifacts are locally present, also re-extract and
compare every certificate field:

```text
uv run python \
  experiments/cartan-determinant-counterexample/rank-two-dimension16-gldim4-gf2-certificate-verify.py \
  --legacy-cross-check
```

## Output

The machine-readable artifact is
`rank-two-dimension16-gldim4-gf2-certificate.json`.
It is a `1.60 MiB` grouped certificate retaining all `223` residual
component IDs, all `7,561` both-tail orbit IDs, resolution booleans,
structural routes, weights, guards, cycles, conventions, source paths, and
available source commands retained for provenance.

The decisive partition is:

```text
Aker=(7,6), zero large tail:
  1,578 simultaneous components
  1,355 theory-closed
    223 with direct nonprojective Omega^4 and nonzero Omega^5

Aker=(7,5), nonzero large tail:
  7,561 coupled full-presentation orbits
  1,735 structural/routed
  5,826 stored QPA-result orbits, partitioned as
      4,955 direct Omega^4/Omega^5 witnesses
        856 positive integral weights
         13 Saorin guards
          2 direct cycle certificates.
```

For the both-tail cell, an independent elementary `GF(2)` implementation
reproduced `10,040` tight quadratic spaces, `632,520` raw nonzero-tail
states, `628,338` top-safe states, and all `7,561` affine orbits. It did
not independently implement the QPA module category.

## Result

Every normalized presentation in the two residual cells either routes to
the already covered zero-tail cell, satisfies an existing
infinite-global-dimension obstruction, has a grading/guard/cycle certificate,
or has a stored direct right-syzygy witness showing projective dimension
greater than four. Exactly `223` both-tail routes map bijectively to the
`223` zero-tail direct-syzygy components; the verifier checks this cross-cell
link explicitly. Together with the existing permanent closures of all other
dimension-16 cells, this proves the stated `GF(2)` result.

The `4,585` records formerly labeled `bounded_unresolved` are now sufficient
for this bounded claim because each directly records a nonprojective
`Omega^4` and nonzero `Omega^5`. They are not thereby proved to have
infinite global dimension.

## Provenance limits

- The verifier checks the compact certificate and its exact linkage to all
  retained proof payloads; `--legacy-cross-check` additionally reproduces
  it from five ignored source artifacts.
- No standalone program or output was found for the reported independent
  zero-tail audit. Zero-tail exhaustion rests on the corrected simultaneous
  census and exact linkage of all `223` residual components to stored QPA
  traces.
- The original both-tail generation used `--resume`. This is therefore a
  checked certificate package for the completed run, not a clean rerun of
  the discovery campaign.
- The result is specific to `GF(2)`, split basic algebras, two simples,
  dimension `16`, determinant `-1`, and the canonical normal-form cover.

## Canonical implications

- Close the full dimension-16 `GF(2)` counterexample box at `gldim<=4`.
- Preserve the two residual cells for arbitrary-field or permanent questions;
  this computation proves neither an arbitrary-field `G=4` theorem nor
  infinite global dimension for every binary presentation.
