# Rank-two dimension-25 P2 binary bounded closure

Date: 2026-07-25T12:41:50+09:00
Agent: codex, with exact pilot computation by `d25_g5_ext_pilot`
Status: proved/agent (complete cover, structural and filtered-isomorphism
implications); verified-computationally (exact staged ranks, QPA ideal/action
checks, and a sixth-syzygy witness)

## Result and scope

Every finite-dimensional split basic algebra over `GF(2)` with exactly two
simple modules and Claim-171 profile

```text
D25-S12-(2,2)-P2
layers=(2,2);(2,2);(3,1);(2,2);(4,1);(0,2)
C=[[5,4],[9,7]]
```

has global dimension greater than five.

This is a bounded binary exclusion. It does not address another field or
another dimension-25 profile.

## Complete staged cover

The nine homogeneous flags form one arrow-change orbit. Its 17 complete
same-parity tail coordinates give 131,072 assignments. Because a tail first
appearing in degree `d` cannot alter the quotient below degree `d`, exact
truncated-ideal ranks eliminate nonflat branches as soon as they occur:

| Maximum path degree | Branches tested | Dimension distribution | Survivors |
|---:|---:|---|---:|
| 4 | 256 | `18:256` | 256 |
| 5 | 8,192 | `19:2816, 20:2304, 21:3008, 23:64` | 64 |
| 6 | 1,024 | `24:768, 25:256` | 256 |
| 7 | 256 | `25:256` | 256 |

Thus exactly 256 terminal-flat tails can realize the target. QPA checks all
256: every quotient is admissible, 25-dimensional, has Loewy length seven,
the stated Cartan matrix, and the prescribed radical layers. Canonical ideal
row spaces in `GF(2)Q/J^7` agree with QPA's completely reduced
Gröbner-basis partition and give 256 singleton ideal classes.

## Filtered orbits and bounded exclusion

The order-four homogeneous stabilizer has two selected generators. Together
with all 18 elementary arrow lifts into quotient degrees three and five,
these generate 12 exact filtered-isomorphism orbits; one QPA ideal image per
generator audits the action.

Eleven orbits contain a positive grading, quadratic top-socle recurrence, or
Saorin guard. The sole residual orbit has 16 raw tails and representative
`9984`. For its right simple `S0`, QPA computes a nonprojective
`Omega^6(S0)` with dimension vector `[94,165]`. Hence that orbit also has
global dimension greater than five. No candidate remains.

## Maintained computation boundary

P2, P5, and P18 use the shared tested engine
[`d25_filtered_cover.py`](../../lib/cartan_rank_two/d25_filtered_cover.py).
P2's stagewise rank program remains a profile-specific experiment because
that pruning interface has not yet recurred.

The machine-readable records are:

- `complete-cover cost`; and
- `complete P2 closure`.

The driver and cross-artifact verifier are in
[`rank-two-dimension25-p2-gf2`](../../experiments/cartan-determinant-counterexample/rank-two-dimension25-p2-gf2/).
Run the verifier from the repository root:

```text
uv run python experiments/cartan-determinant-counterexample/\
rank-two-dimension25-p2-gf2/verify.py
```

The computation used Python 3.12.11, the Python `qpa` binding /
`qpa-rust 0.1.0`, `GF(2)`, right modules for the bounded resolution, and
left-to-right path multiplication. The QPA preflight, complete canonical run,
focused library tests, P2/P5/P18 cross-artifact verifiers, Ruff, and syntax
checks pass.

## Canonical consequence

P2, P5, and P18 are eliminated from the six profiles in Claim 171 over
`GF(2)`. Exactly three binary dimension-25 numerical profiles remain:
`S15 P79`, `S15 P96`, and `S20 P67`. The arbitrary-field six-profile
frontier is unchanged.
