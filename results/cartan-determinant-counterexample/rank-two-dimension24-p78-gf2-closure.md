# Rank-two dimension-24 P78 binary bounded closure

Date: 2026-07-25T08:15:30+09:00
Agent: codex, with exact computation by `d24_p4_p14`
Status: proved/agent (cover, structural, filtered-isomorphism, and
sixth-syzygy implications); verified-computationally (complete finite
censuses and QPA checks)

## Result and scope

Every finite-dimensional split basic algebra over `GF(2)` with exactly two
simple modules and Claim-140 profile

```text
D24-S04-(2,2)-P78
layers=(2,2);(2,3);(2,4);(2,3);(2,0)
C=[[5,6],[6,7]]
```

has global dimension greater than five.

This is a bounded exclusion. The calculation does not assert infinite global
dimension for every P78 algebra.

## Complete presentation cover

There are 1,107 homogeneous quotient-dual flags. Their exact
`GL(2,2) x GL(2,2)` arrow-change quotient has 64 orbits. Every representative
has nine complete same-parity tail coordinates: seven into degree four and
two into degree five. Thus the redundant raw cover has

```text
64 * 2^9 = 32,768
```

assignments. Since the degree-six radical layer is zero, there are no omitted
later same-parity corrections. Exact two-sided ideals retain 30,976
dimension-24 target presentations.

The exclusive structural partition is:

| Certificate | Presentations |
|---|---:|
| Positive integral grading | 29,189 |
| Quadratic top-socle recurrence | 256 |
| Saorin guard only | 75 |
| Structural residual | 1,456 |

The first three rows close 29,520 targets with infinite global dimension.

## Exact filtered action and QPA bound

Residuals occur in only seven homogeneous orbits. The filtered action is
computed exactly in `GF(2)Q/J^6` from the homogeneous stabilizer generators
and elementary degree-three arrow lifts. Every generator permutes the target
ideal classes.

| Homogeneous orbit | Targets | Residuals | Closed by action | QPA classes | QPA tail weight |
|---:|---:|---:|---:|---:|---:|
| 1 | 256 | 178 | 118 | 8 | 60 |
| 2 | 256 | 200 | 104 | 8 | 96 |
| 60 | 256 | 199 | 151 | 3 | 48 |
| 61 | 256 | 193 | 105 | 11 | 88 |
| 62 | 256 | 236 | 60 | 11 | 176 |
| 63 | 256 | 219 | 83 | 10 | 136 |
| 64 | 256 | 231 | 103 | 6 | 128 |
| **Total** | **1,792** | **1,456** | **724** | **57** | **732** |

Exact filtered isomorphisms therefore transport structural certificates to
another 724 residual tails. As a compatibility check, QPA independently
verifies three source classes for every one of the 90 recorded action
generators, giving 270 matching transformed ideals.

The remaining 57 filtered-isomorphism representatives cover the final 732
tails. QPA rebuilds every quotient as an admissible dimension-24 algebra of
Loewy length six with repository Cartan matrix `[[5,6],[6,7]]`. For each
representative, the right simple at vertex zero has a nonzero,
nonprojective sixth syzygy. Hence each has right global dimension greater
than five.

## Durable computation

The main records are:

- `homogeneous flags`;
- `complete tail capacity`;
- `exact presentation census`;
- `QPA action audit`; and
- `bounded QPA audit`.

The seven exact filtered-action records use the common filename prefix
`rank-two-dimension24-p78-gf2-filtered-orbit`. The promoted drivers and
cross-artifact verifier are in
[`rank-two-dimension24-p78-gf2`](../../experiments/cartan-determinant-counterexample/rank-two-dimension24-p78-gf2/).
The exact generation commands are retained in the artifacts. Run the
canonical verifier from the repository root:

```text
uv run python experiments/cartan-determinant-counterexample/\
rank-two-dimension24-p78-gf2/verify.py
```

The computation used Python 3.12.11, the Python `qpa` binding /
`qpa-rust 0.1.0`, `GF(2)`, left-to-right path multiplication, and right
modules. The QPA preflight, the cross-artifact verifier, Ruff, and Python
compilation pass.

## Canonical consequence

P78 is the eighth Claim-140 profile eliminated over `GF(2)`. At most 43
binary dimension-24 boxes remain. The 51-profile arbitrary-field numerical
frontier is unchanged.
