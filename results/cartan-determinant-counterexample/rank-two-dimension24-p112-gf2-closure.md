# Rank-two dimension-24 P112 binary bounded closure

Date: 2026-07-25T07:40:08+09:00
Agent: codex, with exact computation by `d24_p4_p14` and independent
audit by `d31_rankone_s1_r2`
Status: proved/agent (cover, structural, filtered-isomorphism, and
sixth-syzygy implications); verified-computationally (complete finite
censuses and QPA checks)

## Result and scope

Every finite-dimensional split basic algebra over `GF(2)` with exactly two
simple modules and Claim-140 profile

```text
D24-S04-(2,2)-P112
layers=(2,2);(3,2);(2,3);(1,2);(2,1);(0,2)
C=[[5,6],[6,7]]
```

has global dimension greater than five.

This is a bounded exclusion. The calculation does not prove that every
P112 algebra has infinite global dimension.

## Complete presentation cover

There are 63 homogeneous quotient-dual flags. Their exact
`GL(2,2) x GL(2,2)` arrow-change quotient has four orbits, with raw flag
weights 9, 18, 18, and 18.

Keeping every reduced correction from each minimal homogeneous relation
into every later nonzero same-parity quotient layer gives 17,408 tail
assignments on the four orbit representatives. Exact two-sided ideals
leave 3,072 terminal target presentations. Untruncated QPA verifies that
all 3,072 are admissible dimension-24 algebras of Loewy length seven with
the stated Cartan matrix.

The exclusive structural partition is:

| Certificate | Presentations |
|---|---:|
| Path-length grading | 2 |
| Other positive integral grading | 173 |
| Quadratic top-socle recurrence | 32 |
| Saorin guard only | 40 |
| Structural residual | 2,825 |

## Exact filtered action and QPA bound

Because every target algebra has `J^7=0`, filtered arrow substitutions can
be computed exactly in the finite algebra `GF(2)Q/J^7`. Every retained
action generator is a permutation of the full target slice; no image leaves
the slice.

| Homogeneous orbit | Targets | Structural residuals | Action components | Closed by action | QPA components | QPA tail weight |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 2,048 | 1,925 | 60 | 677 | 31 | 1,248 |
| 2 | 512 | 444 | 36 | 188 | 16 | 256 |
| 3 | 256 | 201 | 14 | 153 | 2 | 48 |
| 4 | 256 | 255 | 14 | 7 | 13 | 248 |
| Total | 3,072 | 2,825 | 124 | 1,025 | 62 | 1,800 |

Thus exact filtered isomorphisms transport structural certificates to
another 1,025 residual presentations. QPA checks one representative of
each of the remaining 62 components, which cover the final 1,800 tails.
For every representative, right simple zero has a nonprojective sixth
syzygy. Hence every remaining algebra also has global dimension greater
than five.

A preliminary action computed by transforming presentations directly in
untruncated QPA was discarded because some transformed presentations left
the target slice. The canonical action evidence is the exact
`GF(2)Q/J^7` action. The bounded-QPA representative sets for orbits 2--4
agree exactly with the corrected action partitions; the final verifier
checks this equality.

## Durable computation

The homogeneous and presentation records are:

- `capacity.json`
- `census.json`
- `QPA structures`

The four canonical filtered-action records are:

- `orbit 1`
- `orbit 2`
- `orbit 3`
- `orbit 4`

The corresponding bounded-QPA records are:

- `orbit 1`
- `orbit 2`
- `orbit 3`
- `orbit 4`

The promoted drivers and cross-artifact verifier are in
[`rank-two-dimension24-p112-gf2`](../../experiments/cartan-determinant-counterexample/rank-two-dimension24-p112-gf2/).
The exact original stage commands are retained in the artifacts. Run the
canonical verifier from the repository root:

```text
uv run python experiments/cartan-determinant-counterexample/\
rank-two-dimension24-p112-gf2/verify.py
```

The computation used Python 3.12.11, the Python `qpa` binding /
`qpa-rust 0.1.0`, `GF(2)`, left-to-right path multiplication, and right
modules. QPA preflight, the cross-artifact verifier, and an independent
audit pass.
