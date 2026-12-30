# D5 shuffle frontier and Dynkin propagation boundary

- Date: `2026-07-20`
- Timestamp: `2026-07-20T18:19:57+09:00`
- Command: `bash tools/uv-run python experiments/image-closed/li_shuffle_d5_frontier.py`
- Script: `experiments/image-closed/li_shuffle_d5_frontier.py`
- Conventions: `{"field": "GF(2)", "module_labels": "dimension vectors in vertex order 0,1,2,3,4", "orientation": "O follows edges (0,1),(0,2),(0,3),(3,4); I reverses", "search": "exact BFS on reachable (P,F), lazy exact closure queries", "vertices": "D5 branch 0, short leaves 1,2, long arm 0-3-4"}`

This package gives an exact GF(2) frontier census for all 16
labelled orientations of hereditary D5.  The closure oracle is lazy but
exact: every query is evaluated from trace/reject linear algebra on the
certified indecomposable list.

## Conclusions

- Every D5 orientation fails the shuffle property.
- Fourteen orientations already contain a bad connected rank-four quotient
  (an A4 orientation other than alternating, or a D4 orientation other
  than a source/sink star).
- The only orientations not covered that way are `OOOI` and `IIIO`, the
  two bipartite/source--sink orientations.  Both have shortest bad-prefix
  length 8, and their displayed terminal step is dual stem-transversal
  leakage.
- Combined with quotient descent and the A5 census, this supplies the
  missing local computation for all connected ADE Dynkin diagrams of
  rank at least five.

## Exact orientation table

`O` follows `(0,1),(0,2),(0,3),(3,4)` and `I` reverses it.  Thus
D5 has branch vertex 0, short leaves 1,2, and long arm `0-3-4`.

| orientation | bad rank-4 quotient? | min bad | frontier colours | states | transitions | witness |
|---|---:|---:|---|---:|---:|---|
| `OOOO` | yes | 7 | `Q/QQ/QQS/QQSS/QQSSS/QQSSSQ/empty` | 10835 | 105876 | `d(1,1,1,1,1), d(1,0,1,1,1), d(1,0,0,1,1), d(2,1,1,1,1), d(2,1,1,2,1), d(1,1,1,1,0), d(1,0,1,1,0)` |
| `OOOI` | **no** | 8 | `Q/QQ/QQQ/QQQQ/QQQQQ/QQQQQS/QQQQQSS/empty` | 21781 | 212229 | `d(1,1,1,1,0), d(1,0,1,1,0), d(1,1,0,1,0), d(2,1,1,2,1), d(2,1,1,1,0), d(1,0,1,0,0), d(2,1,1,1,1), d(1,1,1,0,0)` |
| `OOIO` | yes | 7 | `Q/QQ/QQQ/QQQQ/QQQQQ/QQQQQS/empty` | 12520 | 118543 | `d(1,1,1,1,1), d(2,1,1,1,1), d(1,1,0,1,1), d(1,0,1,1,1), d(2,1,1,2,1), d(1,0,1,1,0), d(2,1,1,1,0)` |
| `OOII` | yes | 5 | `Q/QQ/QQQ/QQQQ,QQQS/empty` | 2222 | 20764 | `d(1,1,1,1,1), d(2,1,1,1,1), d(2,1,1,2,1), d(1,0,1,1,1), d(1,0,1,1,0)` |
| `OIOO` | yes | 5 | `Q/QQ/QQQ/QQQQ,QQQS/empty` | 2069 | 19607 | `d(1,1,1,1,1), d(2,1,1,2,1), d(2,1,1,1,1), d(1,0,1,1,1), d(1,0,0,1,1)` |
| `OIOI` | yes | 6 | `Q/QQ/QQS/QQSQ/QQSQS/empty` | 5261 | 50227 | `d(1,1,1,1,0), d(2,1,1,2,1), d(1,1,1,0,0), d(2,1,1,1,0), d(2,1,1,1,1), d(1,1,0,0,0)` |
| `OIIO` | yes | 6 | `Q/QQ/QQQ/QQQS/QQQSS/empty` | 4974 | 47088 | `d(1,1,1,0,0), d(2,1,1,1,1), d(2,1,1,1,0), d(1,1,1,1,0), d(2,1,1,2,1), d(1,1,0,1,0)` |
| `OIII` | yes | 5 | `Q/QQ/QQQ/QQQQ,QQQS/empty` | 2223 | 20958 | `d(1,1,0,1,1), d(2,1,1,1,1), d(2,1,1,2,1), d(1,1,1,1,1), d(1,1,1,1,0)` |
| `IOOO` | yes | 5 | `Q/QQ/QQQ/QQQQ,QQQS/empty` | 1922 | 18403 | `d(1,1,1,1,1), d(2,1,1,2,1), d(2,1,1,1,1), d(1,1,0,1,1), d(1,0,0,1,1)` |
| `IOOI` | yes | 6 | `Q/QQ/QQS/QQSQ/QQSQS/empty` | 4926 | 47325 | `d(1,1,1,1,0), d(2,1,1,2,1), d(1,1,1,0,0), d(2,1,1,1,0), d(2,1,1,1,1), d(1,0,1,0,0)` |
| `IOIO` | yes | 6 | `Q/QQ/QQQ/QQQS/QQQSS/empty` | 4551 | 43225 | `d(1,1,1,0,0), d(2,1,1,1,1), d(2,1,1,1,0), d(1,1,1,1,0), d(2,1,1,2,1), d(1,0,1,1,0)` |
| `IOII` | yes | 5 | `Q/QQ/QQQ/QQQQ,QQQS/empty` | 2223 | 20958 | `d(1,0,1,1,1), d(2,1,1,1,1), d(2,1,1,2,1), d(1,1,1,1,1), d(1,1,1,1,0)` |
| `IIOO` | yes | 5 | `S/SS/SSS/SSSQ,SSSS/empty` | 2396 | 22337 | `d(1,1,1,1,1), d(2,1,1,1,1), d(2,1,1,2,1), d(1,1,0,1,1), d(1,1,0,1,0)` |
| `IIOI` | yes | 7 | `Q/QQ/QQQ/QQQQ/QQQQQ/QQQQQS/empty` | 10766 | 101852 | `d(1,1,0,1,0), d(2,1,1,2,1), d(1,1,0,1,1), d(2,1,1,1,0), d(2,1,1,1,1), d(1,1,1,1,1), d(1,0,1,1,1)` |
| `IIIO` | **no** | 8 | `Q/QQ/QQQ/QQQQ/QQQQQ/QQQQQS/QQQQQSS/empty` | 21442 | 204783 | `d(1,1,0,0,0), d(2,1,1,1,1), d(1,1,0,1,1), d(2,1,1,1,0), d(2,1,1,2,1), d(0,0,0,1,1), d(1,1,1,1,1), d(1,0,1,1,1)` |
| `IIII` | yes | 7 | `Q/QQ/QQQ/QQQQ/QQQQS/QQQQSS/empty` | 12688 | 121934 | `d(1,0,0,1,1), d(2,1,1,1,1), d(2,1,1,2,1), d(1,1,0,1,1), d(1,1,1,1,1), d(1,1,1,1,0), d(1,1,0,1,0)` |

## The two new source--sink witnesses

### `OOOI`

The shortest witness is

```text
d(1,1,1,1,0), d(1,0,1,1,0), d(1,1,0,1,0), d(2,1,1,2,1), d(2,1,1,1,0), d(1,0,1,0,0), d(2,1,1,1,1), d(1,1,1,0,0)
```

Its unique surviving colours are `Q, QQ, QQQ, QQQQ, QQQQQ,
QQQQQS, QQQQQSS`, then empty. At the final root
`d(1,1,1,0,0)`, the Q-history misses the q-stem
`d(1,1,1,1,1)`, while the S-history
misses the s-stem `d(2,1,1,1,0)`.
The whole prefix hits every s-stem but leaves the displayed q-stem
untouched, so dual Lemma STL applies.

### `IIIO`

The shortest witness is

```text
d(1,1,0,0,0), d(2,1,1,1,1), d(1,1,0,1,1), d(2,1,1,1,0), d(2,1,1,2,1), d(0,0,0,1,1), d(1,1,1,1,1), d(1,0,1,1,1)
```

Its unique surviving colours are `Q, QQ, QQQ, QQQQ, QQQQQ,
QQQQQS, QQQQQSS`, then empty. At the final root
`d(1,0,1,1,1)`, the Q-history misses the q-stem
`d(1,0,1,0,0), d(1,0,0,1,1)`, while the S-history
misses the s-stem `d(2,1,1,2,1)`.
The whole prefix hits every s-stem but leaves the displayed q-stem
untouched, so dual Lemma STL applies.

## Certification guards

- The D5 indecomposable dimension vectors equal the independently
  enumerated 20 positive Tits roots at every orientation.
- `RepAlgebra` checks local endomorphism rings and pairwise
  non-isomorphism before every search.
- The lazy automaton was regressed on all eight D4 orientations against
  the permanent full-closure census, including the exact 9,540-state /
  38,800-transition positive counts.
- Every D5 bad prefix is BFS-shortest, is h-feasible, exhausts all of its
  colourings independently, and is extended to a full 20-letter h-word.

Total runtime: `15.99884` seconds.
