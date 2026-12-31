# Joint Nakayama counts

Date: 2026-12-31 JST
Agent: Codex
Status: verified-computationally for the finite checks below

The [joint recurrence](../../threads/nakayama-algebras/CLAIMS.md#12-rank-defect-and-global-dimension) was evaluated with exact integer series through rank 30. The computation counts connected lines and numbered oriented cycles, both without and with the Auslander condition, by exact finite global dimension and defect. It uses Python 3.12.11, standard library only. From the repository root run

```sh
uv run python experiments/nakayama-algebras/joint_counts.py --limit 30 --direct 10
uv run python experiments/nakayama-algebras/joint_counts.py --limit 30 --direct 10 --verify
```

Both commands passed. The first writes `data/nakayama-algebras/joint-counts.json` (SHA-256 `dc8cd7ba6c59d634be541906122d0716f2d0442f8868645a84eb08842e015ee5`). Each row has a rank and four sorted lists of nonzero triples (global dimension, defect, count). The second command recomputes and compares the full JSON.

Through rank ten the direct check enumerates weakly increasing periodic lifts by stars and bars, with minimum gap between one and the rank. It retains one cut in the prescribed last position for a line or no cuts for a cycle. It interleaves adjacent endpoint iterates and uses the leaf rule at successive images for regularity. This checks the insertion and generating-function counts against direct word statistics. The word characterizations themselves are shared mathematical inputs. There are no field-specific computations.

| Rank | Lines | Regular lines | Cycles | Regular cycles |
|---:|---:|---:|---:|---:|
| 6 | 42 | 21 | 1,124 | 251 |
| 10 | 4,862 | 736 | 339,532 | 13,362 |
| 30 | 1,002,242,216,651,368 | 102,323,131,682 | 458,196,170,738,562,064 | 2,812,152,217,746 |

At each rank the unrestricted totals are checked against the Catalan number of index one less than the rank and 4ⁿ/2−binom(2n,n) respectively. Every regular count lies between zero and the corresponding unrestricted count.
