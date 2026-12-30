# Terrain theta pattern-series certificate v1

Date: 2026-08-13T18:15:10+09:00
Agent: codex

## Scope and verdict

The deterministic symbolic experiment constructs every one-cycle terrain
theta template with `7<=r<=14` core vertices.  For each core it computes the
complete forbidden-subsequence language of its bridge decorations and its
exact rational generating series in the outer-tree coordinate `B`.

Put

```text
a=1-B,       p=1-2B,       h=a^2+B^2.
```

If `D_H(B)` is the decoration series of a core `H` on `[r]`, the normalized
weight is `a^2 p^(r+3)D_H`.  In every checked size the cores have exactly the
following twelve weight types and multiplicities:

| weight | multiplicity |
|---|---:|
| `ap` | `2` |
| `aph` | `2` |
| `a^2` | `1+binom(r-5,2)` |
| `a^2h` | `r-3` |
| `a^3p` | `2(r-5)` |
| `a^4` | `(r-4)(r-3)` |
| `a^6` | `r(r-3)/2` |
| `ph` | `2` |
| `a^2p` | `2(r-6)` |
| `a^2ph` | `2` |
| `a^4p` | `2(r-4)` |
| `h` | `r-5` |

Exactly two reflected cores in every checked size have one cross-gap
forbidden pair; every other core factors gap-by-gap.  No core has more than
one cross-gap pair.

The twelve types sum to

```text
S_r(B)=P_r(B)/{(1-B)^2(1-2B)^(r+3)}                 (r>=7),
```

where

```text
P_r=
 r(r-3)B^6/2+(-3r^2+5r+8)B^5
 +(17r^2-11r-100)B^4/2+(-14r^2+2r+124)B^3
 +(14r^2-5r-139)B^2+(-8r^2+12r+52)B
 +2r^2-6r-2.
```

The experiment verifies this identity exactly, not coefficientwise to a
truncation, for every `7<=r<=14`.  It also recomputes the three exceptional
aggregates `S_4,S_5,S_6` directly.

## Corrected genus-one formula

Symbolically summing the stable table and the three exceptional sizes gives

```text
C(x)=B^3(4-15B+26B^2-26B^3+12B^4)
       /{(1-B)^4(1-2B)^4},

A_1(x)=B^3(4-15B+26B^2-26B^3+12B^4)
         /{(1-B)^6(1-2B)^3(1-4B)},

B=x/(1-2B).
```

The earlier finite-data conjecture differs from the corrected theta-outer
series by

```text
B^11(2-B)/{(1-B)^4(1-2B)^4}.
```

Equivalently, the corrected positive reduced series is

```text
(1-2B)^4 C/B^3
 =4+B+6B^2+8B^3+8B^4+7B^5+6B^6/(1-B)
  +B^8/{(1-B)^3}+B^8/{(1-B)^4}.
```

Thus the old and corrected formulas agree through the previously certified
range and first differ by two at

```text
[x^11]A_1(x)=529371964.
```

## Independent audit against canonical growth

The experiment reads the earlier Rust certificate and compares every
available split by total vertex count and theta-core size.  All core-size
strata agree through total vertex count `11`, not only the aggregate genus-one
rows.  This audit covers the full previously enumerated range.

The finite template scan is a certificate for the displayed range.  The
all-rank status comes from the gap-word and path-template proof recorded in
the companion mathematical note, not from extrapolating these checks.

## Reproduction

From repository root:

```text
bash tools/uv-run python \
  experiments/type-a-pretorsion-combinatorics/terrain_theta_pattern_series.py \
  --through 14 \
  --audit-core-strata \
    data/type-a-pretorsion-combinatorics/terrain_genus_one_series_v1.json \
  --output-json \
    data/type-a-pretorsion-combinatorics/terrain_theta_pattern_series_v1.json
```

Backend: Python `3.12.11`, SymPy `1.14.0`; runtime recorded in the JSON
artifact: `59.763` seconds.

Artifacts:

- `lib/python/subcat/terrain_theta.py`
- `lib/python/subcat/test_terrain_theta.py`
- `experiments/type-a-pretorsion-combinatorics/terrain_theta_pattern_series.py`
- `data/type-a-pretorsion-combinatorics/terrain_theta_pattern_series_v1.json`
