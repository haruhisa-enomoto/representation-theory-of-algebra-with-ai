# Five-support curvature multiset obstruction

Date: `2026-07-14T15:43:40+09:00`

Command:

```text
uv run python experiments/op-invariance/c5_support_kappa_multiset_obstruction.py
```

Conventions: right modules over `GF(2)`; FAC uses joint direct-sum traces and SUB uses joint kernels.  For each existing control, the script regenerates both exact Horn systems and evaluates every five-support.  This is a mechanism discriminator, not a census extension.

| case | n | total Q=S | nonmatching kappa values | nonmatching induced-family types |
|---|---:|---:|---:|---:|
| `D4_hereditary` | 12 | 196 | 13 | 32 |
| `comm_square` | 11 | 168 | 0 | 0 |
| `loop_two_exits` | 11 | 205/2 | 9 | 24 |
| `star_tail` | 14 | 3031/6 | 15 | 38 |

The hereditary `D4` control already refutes supportwise scalar matching.  Its total curvature is `196` on both sides, but the nonzero value-count differences include:

| local kappa | Q count | S count | Q-S |
|---:|---:|---:|---:|
| 0 | 557 | 555 | 2 |
| 2/3 | 9 | 0 | 9 |
| 5/6 | 45 | 66 | -21 |
| 1 | 45 | 35 | 10 |
| 5/3 | 3 | 0 | 3 |
| 11/6 | 0 | 3 | -3 |
| 5/2 | 9 | 3 | 6 |
| 3 | 0 | 3 | -3 |
| 19/6 | 0 | 12 | -12 |
| 7/2 | 1 | 0 | 1 |
| 23/6 | 9 | 6 | 3 |
| 4 | 6 | 0 | 6 |
| 5 | 0 | 1 | -1 |

The multiset of induced five-ground antimatroids is finer still and also differs.  The largest `D4` mismatch exchanges the unique three-step feasible chain (canonical signature `0x8b`) against the branched root family `0xaf`; both have local curvature `1/6`, with differences `-60` and `+60`.  Thus even preserving the scalar seat does not preserve the local feasible-family type.

Consequently neither a bijection of local curvature values nor a bijection of unmarked induced feasible families can prove corank five.  The equal totals require decorated occurrence-component transport (root, contact, and return provenance).  The commutative square happens to match and is not representative.
