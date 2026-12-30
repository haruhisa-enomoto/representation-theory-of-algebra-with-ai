# Arrow obstructions from rank-three corners

Date: 2026-09-06T08:22:33+09:00
Agent: Codex
Status: verified-computationally

The [minimum formula and graph obstructions](../../threads/g-fan-classification/notes/2026-09-06-082233-global-arrows-from-cyclic-corners.md)
prove the arbitrary-field algebraic implications of this finite calculation.
It uses all 2,105 normal-lift-passing corner collections, without a field
specialization or algebra/module computation.

```sh
uv run python experiments/g-fan-classification/rank_four_arrow_obstructions.py --out data/g-fan-classification/rank-four-arrow-obstructions.json
uv run python experiments/g-fan-classification/verify_arrow_obstructions.py --out data/g-fan-classification/rank-four-arrow-obstructions-verification.json
```

Both runs completed on 2026-09-06 at 08:21:18 and 08:21:19+09:00,
respectively. Backend: Python 3.12.11; deterministic finite combinatorics.
The source matrices are read from arXiv:2508.18678v1 under
`references/items/arxiv/2508.18678v1/source/Tables/Figures_61alg_poly/`.
Other inputs are `rank-three-data.json`, `rank-four-products.json`, and
`rank-four-corner-atlases.json` under `data/g-fan-classification/`.

The original matrix and fan coordinate labels give a bijection between
486 labelled source fans and 486 admitted numerical tuples. Its tuple
set agrees with the independently enumerated rank-three numerical census.
The global `h_ij` is the minimum of its values in the two containing
rank-three corners; `l_ij,r_ij` agree in both corners.

| Necessary graph condition | Excluded connected collections |
|---|---:|
| At most two incoming and two outgoing neighbours | 670 |
| Every nonzero Peirce bimodule pair is reachable | 196 |
| Both exclusions apply | 18 |
| Either exclusion applies | 848 |

Exactly 1,169 connected collections and all 88 product collections pass.
The global graph's maximum in/out degree has histogram
`0:3, 1:210, 2:1222, 3:670` before the reachability test.

The output stores the labelled fan/data bijection, all twelve ordered
global entries for every passing-normal collection, degree lists, degree
witnesses, unreachable nonzero pairs, and the combined obstruction flag.
All indices are zero-based. The verifier checks every row's corner minima
and exclusions. It uses enumeration of all simple directed paths rather
than the generator's transitive-closure algorithm.

The 227 unique geometric completions in the first two strata all pass
these graph tests. Among the remaining passing collections, 212 already
have no geometric completion and 730 have not been completed. Passing
the graph conditions establishes neither geometry nor algebra realization.
Both generated JSON files are local ignored outputs at the paths in the
commands above.
