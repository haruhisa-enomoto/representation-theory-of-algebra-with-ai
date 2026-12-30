# B4 raw reassembly control

Date: `2026-07-13T19:43:18+09:00`

Command:

```text
bash tools/uv-run python experiments/op-invariance/b4_raw_reassembly_control.py
```

Conventions: basic representation-finite algebra over an algebraically closed field; right modules; loop-free, multiplicity-free AR quiver; `tau` is defined on nonprojectives.  `B4` is the literal both-returns four-set count.

Every tested side satisfies

```text
B4 = eligible chain wall positions - raw tau-marked descent events
ptau = 0, and Q/S descent indicators agree chain-orbit by chain-orbit.
```

| case | n | raw Q/S | descent Q/S | ptau Q/S | B4 Q/S | folds |
|---|---:|---:|---:|---:|---:|---:|
| `fixed::A3_fork` | 6 | 0/0 | 0/0 | 0/0 | 0/0 | 0 |
| `fixed::A3_line` | 6 | 1/1 | 0/0 | 0/0 | 1/1 | 0 |
| `fixed::A3_rad2` | 5 | 0/0 | 0/0 | 0/0 | 0/0 | 0 |
| `fixed::A4_line` | 10 | 2/2 | 0/0 | 0/0 | 2/2 | 0 |
| `fixed::A4_mixed` | 10 | 3/3 | 0/0 | 0/0 | 3/3 | 0 |
| `fixed::A5_zigzag` | 15 | 4/4 | 0/0 | 0/0 | 4/4 | 0 |
| `fixed::D4_star` | 12 | 3/3 | 0/0 | 0/0 | 3/3 | 0 |
| `fixed::comm_square` | 11 | 2/2 | 0/0 | 0/0 | 2/2 | 0 |
| `fixed::crossing` | 13 | 2/2 | 0/0 | 0/0 | 2/2 | 0 |
| `fixed::kx4` | 4 | 0/0 | 0/0 | 0/0 | 0/0 | 0 |
| `fixed::kx5` | 5 | 0/0 | 0/0 | 0/0 | 0/0 | 0 |
| `fixed::lollipop_dual` | 7 | 1/1 | 1/1 | 0/0 | 0/0 | 1 |
| `fixed::loop_two_exits` | 11 | 3/3 | 0/0 | 0/0 | 3/3 | 1 |
| `fixed::nak2c3` | 6 | 0/0 | 0/0 | 0/0 | 0/0 | 0 |
| `fixed::poset_n5_a` | 18 | 3/3 | 0/0 | 0/0 | 3/3 | 0 |
| `fixed::poset_n5_b` | 19 | 4/4 | 0/0 | 0/0 | 4/4 | 0 |
| `folded::general_m4_00018` | 16 | 3/3 | 0/0 | 0/0 | 3/3 | 1 |
| `periodic::general_m4_00197` | 20 | 3/3 | 1/1 | 0/0 | 2/2 | 0 |

Total sides checked: **36**; eligible wall positions: **68**; descent events: **4**; ptau events: **0**; folded eligible words: **6**.

The computation is a handedness/fold/endpoint control, not an input to the proof.
