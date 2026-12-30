# One-point-extension amplifier: selected exact controls

Date: `2026-07-11T16:46:57+09:00`
Field: `GF(2)` (field-independence unchecked). Right modules.
Quotient closure uses the full trace of direct sums; Sub uses the independent joint-kernel computation.
Command: `bash tools/uv-run python experiments/op-invariance/one_point_extension_amplifier_probe.py --out-json data/op-invariance/one_point_extension_amplifier_probe.json --out-md results/op-invariance/one_point_extension_amplifier_probe.md --timeout 900`

## Representation-finite extensions

| case | module | #ind | #closed | palindromic | Q=S=Q(op) | prediction |
|---|---|---:|---:|---|---|---|
| `A3_fork_S2` | `S_2` | 12 | 192 | True | MATCH | profile equals hereditary D4 (PASS) |
| `D4_S0` | `S_0` | 14 | 576 | True | MATCH | [3]_q times D4 (simple-injective compensation theorem) (PASS) |
| `D4_S1` | `S_1=P_1` | 20 | 1920 | True | MATCH | profile equals hereditary D5 (PASS) |
| `lollipop_P1` | `P_1` | 12 | 120 | True | MATCH | [6]_q times the lollipop profile (PASS) |
| `crossing_P1` | `P_1` | 18 | 3120 | False | MATCH | none |
| `bowtie_P1` | `P_1` | 20 | 1920 | False | MATCH | none |

Exact profiles:

- `A3_fork_S2`: `[1, 4, 9, 16, 23, 28, 30, 28, 23, 16, 9, 4, 1]`
- `D4_S0`: `[1, 5, 14, 29, 48, 67, 81, 86, 81, 67, 48, 29, 14, 5, 1]`
- `D4_S1`: `[1, 5, 14, 30, 54, 85, 120, 155, 185, 205, 212, 205, 185, 155, 120, 85, 54, 30, 14, 5, 1]`
- `lollipop_P1`: `[1, 3, 6, 10, 14, 17, 18, 17, 14, 10, 6, 3, 1]`
- `crossing_P1`: `[1, 6, 20, 50, 102, 176, 263, 346, 405, 424, 398, 335, 252, 168, 98, 49, 20, 6, 1]`
- `bowtie_P1`: `[1, 4, 11, 25, 48, 80, 119, 160, 196, 220, 227, 216, 189, 152, 112, 75, 45, 24, 11, 4, 1]`

The monomial string cases carry an independent string/no-band certificate and exact string-module count in the JSON.
The remaining finite cases are hereditary Dynkin or radical-square-zero with Dynkin separated quiver.

## Natural marked amplifiers outside finite type

| case | marked module | finite type | obstruction |
|---|---|---|---|
| `D4_P0` | the unique Q singleton cone of size 5, P_0=(1,1,1,1) | `false` | underlying quiver is affine D4 (four-arm star) |
| `D4_highest_root` | the unique S singleton cone of size 4, H=(2,1,1,1) | `false` | killing the three leaves gives the Kronecker algebra on star=>0 |
| `lollipop_P2` | lollipop projective P_2=(0,3) | `false` | QPA Bongartz test certifies infinite type |
| `lollipop_N13` | largest lollipop Q-cone module N=(1,3) | `false` | QPA Bongartz test certifies infinite type |

The D4 rows are structural: the Q exceptional point produces affine D4, while the S exceptional point has a Kronecker quotient.
For the two lollipop rows, QPA's Bongartz test returns `false`, a sufficient infinite-type certificate.
