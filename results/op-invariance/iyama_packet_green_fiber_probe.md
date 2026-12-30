# Iyama-packet Green-height fiber probe

- Date: 2026-07-13
- Command: `bash tools/uv-run python experiments/op-invariance/iyama_packet_green_fiber_probe.py --all-fixed`
- Source: `data/op-invariance/ladder_law_full_verification_v1.json` plus the explicit four-vertex source cap.
- Field/conventions: right modules over GF(2); Fac uses all Hom-image spans from arbitrary finite direct sums; Sub uses the exact joint-kernel Horn system; Green arithmetic is exact over Q
- Scope: cases ['A3_fork', 'A3_line', 'A3_rad2', 'D4_star', 'lollipop_dual', 'crossing', 'kx4', 'kx5', 'nak2c3', 'loop_two_exits', 'comm_square', 'A4_line', 'A4_mixed', 'A5_zigzag', 'poset_n5_a', 'poset_n5_b', 'source_cap_fork']; every bi-closed residual whose rejectable complement has size <= 5; every exact closed residual base; both Q and S
- Exact packet/base/side fibers checked: 24364

A residual `K` is used only when it is both Fac- and Sub-closed; hence `S=ind(A)-K` is an Iyama two-sided rejectable packet. For every closed base `B` in `K`, the exact fiber is `{T subset S : B union T is closed}`. The packet statistic is the principal Green vector for `D=ind(A)-B`, restricted first to `S` and then to the closed AR-arrow shell `N[S]`.

| case | n | packet sides Q/S | nonuniform Q/S | packet-height collisions Q/S | one-shell collisions Q/S | resolution radii Q/S |
|---|---:|---|---|---|---|---|
| `A3_fork` | 6 | 11/11 | 10/8 | 10/8 | 0/0 | `{'0': 1, '1': 10}` / `{'0': 3, '1': 8}` |
| `A3_line` | 6 | 12/12 | 10/10 | 8/8 | 0/0 | `{'0': 4, '1': 8}` / `{'0': 4, '1': 8}` |
| `A3_rad2` | 5 | 12/12 | 9/9 | 7/7 | 0/0 | `{'0': 5, '1': 7}` / `{'0': 5, '1': 7}` |
| `D4_star` | 12 | 3/3 | 3/3 | 3/3 | 0/0 | `{'1': 3}` / `{'1': 3}` |
| `lollipop_dual` | 7 | 7/7 | 7/7 | 4/5 | 0/0 | `{'0': 3, '1': 4}` / `{'0': 2, '1': 5}` |
| `crossing` | 13 | 23/23 | 23/23 | 23/23 | 0/0 | `{'1': 23}` / `{'1': 23}` |
| `kx4` | 4 | 4/4 | 3/3 | 0/0 | 0/0 | `{'0': 4}` / `{'0': 4}` |
| `kx5` | 5 | 5/5 | 4/4 | 0/0 | 0/0 | `{'0': 5}` / `{'0': 5}` |
| `nak2c3` | 6 | 8/8 | 8/8 | 4/4 | 0/0 | `{'0': 4, '1': 4}` / `{'0': 4, '1': 4}` |
| `loop_two_exits` | 11 | 3/3 | 3/3 | 3/3 | 0/0 | `{'1': 3}` / `{'1': 3}` |
| `comm_square` | 11 | 13/13 | 12/12 | 12/12 | 0/0 | `{'0': 1, '1': 12}` / `{'0': 1, '1': 12}` |
| `A4_line` | 10 | 16/16 | 15/15 | 14/14 | 0/0 | `{'0': 2, '1': 14}` / `{'0': 2, '1': 14}` |
| `A4_mixed` | 10 | 8/8 | 8/8 | 8/8 | 0/0 | `{'1': 8}` / `{'1': 8}` |
| `A5_zigzag` | 15 | 4/4 | 4/4 | 4/4 | 0/0 | `{'1': 4}` / `{'1': 4}` |
| `poset_n5_a` | 18 | 4/4 | 4/4 | 4/4 | 0/0 | `{'1': 4}` / `{'1': 4}` |
| `poset_n5_b` | 19 | 3/3 | 3/3 | 3/3 | 0/0 | `{'1': 3}` / `{'1': 3}` |
| `source_cap_fork` | 8 | 23/23 | 22/22 | 21/22 | 0/0 | `{'0': 2, '1': 21}` / `{'0': 1, '1': 22}` |

## Minimal certified collision

In the source cap, QPA indices are `P0=0`, `S0=4`, and `S1=7`. The singleton `S={P0}` is a two-sided rejectable packet.

- Q side: bases `empty` and `{S0}` have the same packet Green height `(2)`, but exact fibers `{empty}` and `{empty,{P0}}`.
- S side: bases `empty` and `{S1}` have the same packet Green height `(2)`, with the same two different fibers.

Thus even the full integer Green height on a rejectable packet does not determine whether the rejected projective-injective can be restored. This is stronger than merely observing unequal fiber cardinalities: the two residual states have identical marked-packet Euler data.

The matched enlarged rows pass exactly: `{P0,S0}` has one common Q fiber consisting of its three quotient prefixes, and `{P0,S1}` has the dual common S fiber. The missing state is therefore carried by the immediate quotient/socle neighbor, not by `P0` alone.

## Candidate bridge from the battery

For every tested packet and both sides, adjoining the principal Green values on the closed one-arrow neighborhood `N[S]` removes every collision and determines the entire exact fiber, not only its rank polynomial. The shell values already incorporate arbitrarily remote residual information through the Green solve; this is a finite boundary-state candidate, not a locality theorem.

The experiment proves only its displayed finite scope. A general proof would have to derive the fiber from the Schur-complement boundary equations and must retain the zero entries marking which shell vertices lie in the selected base.
