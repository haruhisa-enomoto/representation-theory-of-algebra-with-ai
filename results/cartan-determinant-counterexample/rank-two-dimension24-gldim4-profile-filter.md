# Rank-two dimension-24 global-dimension-four exclusion

Date: 2026-07-24T17:51:31+09:00
Agent: codex, with independent arithmetic, screen, and symmetry audits by
`rank2_g4_theory` and `rank2_g4_independent_audit`
Status: proved/agent (structural reduction);
verified-computationally (exact profile census)

## Result and scope

Let `A` be a finite-dimensional split basic algebra over an arbitrary field
with exactly two simple modules,

```text
dim_k A=24,       det C(A)=-1.
```

Then

```text
gldim(A)>4.
```

This is a strict bounded-global-dimension exclusion. It does not prove
infinite global dimension and does not include nonsplit basic algebras.

## Structural screen

Claim 94 already excludes `gldim(A)<=3`, so a hypothetical algebra in the
box would have global dimension exactly four. The dimension-free terminal
argument in Claim 95 then imposes:

1. unequal Loewy lengths for the two left projectives;
2. unequal Loewy lengths for the two right projectives;
3. opposite left-long and right-long vertices; and
4. the quadratic-shift relation bound on both module sides.

The last bound uses the initial quadratic relation space of `gr_J A`.
Therefore it remains necessary for filtered relations with arbitrary
higher-degree tails; no gradedness hypothesis is introduced.

## Exact dimension-24 census

There are six labeled determinant-minus-one Cartan matrices, in three
orbits represented by

```text
[[1,4],[4,15]],   [[2,5],[5,12]],   [[5,6],[6,7]].
```

The first has no Claim-14 arrow pair. The other two give `40` labeled
Cartan-arrow states and `13` normalized state orbits. Exact necessary
radical-layer enumeration and the sequential screen give:

| Cartan | Arrows | Profiles | Loewy tie | Same long vertex | Quadratic failure | Survivors |
|---|---:|---:|---:|---:|---:|---:|
| `[[2,5],[5,12]]` | `(3,3)` | 5 | 0 | 5 | 0 | 0 |
|  | `(3,4)` | 3 | 0 | 3 | 0 | 0 |
|  | `(4,4)` | 4 | 0 | 4 | 0 | 0 |
| `[[5,6],[6,7]]` | `(2,2)` | 208 | 70 | 72 | 66 | 0 |
|  | `(2,3)` | 176 | 59 | 63 | 54 | 0 |
|  | `(2,4)` | 76 | 24 | 26 | 26 | 0 |
|  | `(2,5)` | 16 | 4 | 4 | 8 | 0 |
|  | `(3,3)` | 161 | 57 | 60 | 44 | 0 |
|  | `(3,4)` | 81 | 28 | 28 | 25 | 0 |
|  | `(3,5)` | 23 | 6 | 5 | 12 | 0 |
|  | `(4,4)` | 51 | 19 | 16 | 16 | 0 |
|  | `(4,5)` | 22 | 8 | 6 | 8 | 0 |
|  | `(5,5)` | 14 | 8 | 6 | 0 | 0 |
| **Total** |  | **840** | **283** | **298** | **259** | **0** |

All `283` Loewy ties are simultaneous left/right ties. Every one of the
`259` final rows fails both quadratic bounds. The left slack range is
`-17..-1` and the right range is `-15..-1`, so there is no ceiling or
boundary-equality ambiguity.

The wording “840 profiles over 13 normalized states” is intentional. The
normalization retains `118` harmless duplicates from residual opposition
stabilizers. The full labeled frontier has `2,474` profiles and `722` full
profile orbits. Exact transport under opposition and vertex interchange
shows that no profile is omitted.

## Verification

The maintained computation independently regenerates:

```text
6 labeled Cartans,
40 labeled Cartan-arrow states,
13 normalized state orbits,
840 profiles over the normalized states,
2,474 fully labeled profiles,
722 full state-profile orbits.
```

It stores every layer profile and complete screen record. A separate
weak-composition enumerator, an independently implemented arithmetic screen,
and an independent symmetry transport audit reproduce the exact sets,
counts, partitions, and zero-survivor conclusion.

## Implementation

- Program:
  [`rank-two-dimension24-gldim4-profile-filter.py`](../../experiments/cartan-determinant-counterexample/rank-two-dimension24-gldim4-profile-filter.py)
- Machine-readable result:
  `rank-two-dimension24-gldim4-profile-filter.json`
- Maintained screen:
  [`lib/cartan_rank_two/gldim_four.py`](../../lib/cartan_rank_two/gldim_four.py)
- Backend: deterministic Python integer and finite combinatorial arithmetic,
  Python `3.12.11`
- Field scope: arbitrary
- Nondeterminism: none
- Exact command:

```text
uv run python \
  experiments/cartan-determinant-counterexample/rank-two-dimension24-gldim4-profile-filter.py \
  --output data/cartan-determinant-counterexample/rank-two-dimension24-gldim4-profile-filter.json
```

## Canonical implications

- Extend the split-basic rank-two determinant-minus-one `gldim>4` boundary
  through dimension `24` over every field.
- Any split-basic two-simple counterexample with global dimension at most
  four has dimension at least `25`.
- Keep rank-three profile 47 and rank-two dimension 25 as the next measured
  bounded-search alternatives.
