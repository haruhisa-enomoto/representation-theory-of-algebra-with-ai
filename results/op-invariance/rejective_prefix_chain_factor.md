# Independent rejective prefix-chain factors

- Date: 2026-07-13
- Command: `bash tools/uv-run python experiments/op-invariance/rejective_prefix_chain_factor.py`
- Source corpus: `data/op-invariance/ladder_law_full_verification_v1.json`
- Field/conventions: GF(2); right modules; Fac uses all Hom-image spans from arbitrary finite direct sums; Sub uses the joint-kernel Horn system; QPA module indices are shared between the two sides
- Search scope: all layer subsets of size <=4, every nontrivial Horn dependency component, and every forward/dual composition-factor hammock

A layer `R=(r1,...,rm)` is accepted only when every closed-set fiber over the complement contains exactly the same `m+1` prefixes. This is the semantic trace-orthogonality condition, stronger than the existence of a rejective deletion chain.

| case | n | Q factor lengths | S factor lengths | common `[m+1]_q` lengths | same coordinate layer | bad top singleton Q/S |
|---|---:|---|---|---|---|---|
| `A3_fork` | 6 | `[1]` | `[1, 1]` | `[1]` | 0 | `[0, 2]` / `[4]` |
| `A3_line` | 6 | `[1, 2, 3]` | `[1, 2, 3]` | `[1, 2, 3]` | 0 | `[0, 1]` / `[0, 4]` |
| `A3_rad2` | 5 | `[1, 2, 2]` | `[1, 2, 2]` | `[1, 2]` | 0 | `[0, 1]` / `[0, 1]` |
| `D4_star` | 12 | `[1, 1, 1]` | `[1]` | `[1]` | 0 | `[0]` / `[5, 6, 7]` |
| `lollipop_dual` | 7 | `[1]` | `[]` | `[]` | 0 | `[1]` / `[2, 3]` |
| `crossing` | 13 | `[1, 1]` | `[1, 1]` | `[1]` | 0 | `[0, 1, 2]` / `[1, 2, 5]` |
| `kx4` | 4 | `[4]` | `[4]` | `[4]` | 1 | `[0]` / `[0]` |
| `kx5` | 5 | `[5]` | `[5]` | `[5]` | 1 | `[0]` / `[0]` |
| `nak2c3` | 6 | `[3, 3]` | `[3, 3]` | `[3]` | 0 | `[0, 1]` / `[0, 1]` |
| `loop_two_exits` | 11 | `[1, 1]` | `[]` | `[]` | 0 | `[0]` / `[3, 4, 5]` |
| `comm_square` | 11 | `[1]` | `[1]` | `[1]` | 0 | `[0, 1, 2]` / `[0, 5, 6]` |
| `A4_line` | 10 | `[1, 2, 3, 4]` | `[1, 2, 3, 4]` | `[1, 2, 3, 4]` | 0 | `[0, 1, 2]` / `[0, 5, 6]` |
| `A4_mixed` | 10 | `[1, 1]` | `[1, 1]` | `[1]` | 0 | `[0, 2]` / `[5, 7]` |
| `A5_zigzag` | 15 | `[1, 1]` | `[1, 1, 1]` | `[1]` | 0 | `[0, 2, 4]` / `[6, 8]` |
| `poset_n5_a` | 18 | `[1, 1]` | `[1]` | `[1]` | 0 | `[0, 1, 2]` / `[6, 7, 8, 9]` |
| `poset_n5_b` | 19 | `[1, 1]` | `[1]` | `[1]` | 0 | `[0, 1, 2]` / `[6, 7, 8, 9]` |

## Multiplicity-one simple-top hammock criterion

| case | side | projective/simple | hammock size | internal prefix | trace-orthogonal factor |
|---|---|---|---:|---|---|
| `A3_line` | Q | `0/3` | 3 | `[3, 4, 0]` | True |
| `A3_line` | S | `0/2` | 3 | `[2, 1, 0]` | True |
| `A3_rad2` | Q | `0/3` | 2 | `[3, 0]` | True |
| `A3_rad2` | S | `1/2` | 2 | `[2, 1]` | True |
| `A4_line` | Q | `0/4` | 4 | `[4, 5, 6, 0]` | True |
| `A4_line` | S | `0/3` | 4 | `[3, 2, 1, 0]` | True |

Every row in this table has a multiplicity-one composition-factor hammock, a unique simple top on the Q side (simple socle dually), and an internal quotient prefix chain. `trace-orthogonal` is the additional condition needed for a global q-chain factor.

## Verdict

The long independent factors occur in the expected A-type/Nakayama controls. Outside those classes, the scan finds only length-one common multipliers, already explained by the simple projective/injective Boolean factor. No proper nontrivial same-coordinate layer works simultaneously for Q and S in the fixed corpus; the whole-ground Nakayama chains are the only same-coordinate rows.

A top cosemisimple/rejective deletion is far weaker: every listed `bad top singleton` can be removed from the full closed set, but is not an independent toggle over lower fibers. The minimal universal example is `k[x]/(x^2)`, whose two indecomposables have closure family `empty < {S} < {S,P}` and profile `1+q+q^2`, not `(1+q)^2`.
