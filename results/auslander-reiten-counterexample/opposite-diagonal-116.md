# The two oppositions on the rational ten-dimensional seed

The [verification program](../../experiments/auslander-reiten-counterexample/opposite_diagonal_116.py) constructs the enveloping algebra of the ten-dimensional seed and the two basic algebras obtained by transposing its factors. The signs distinguish the two ways of reversing multiplication on the seed. In each case the basic algebra has dimension 116 and five simple modules. Write Δ for its diagonal module and M for its second syzygy.

| Sign | Dimension vector of Δ | Dimension vector of M | dim End(M) | dim rad End(M) | dim stable End(M) |
|---|---|---|---:|---:|---:|
| + | (3,1,2,2,0) | (8,8,10,3,3) | 10 | 9 | 1 |
| − | (3,1,2,1,1) | (6,10,10,2,4) | 12 | 11 | 1 |

The vertices are ee+, ee−, ef, ff+, ff−. In degrees one through eight over ℚ, Δ has zero self-Ext, and its only regular-target Ext is one-dimensional in degree two at ff+ for the positive sign and ff− for the negative sign. Both syzygies have zero regular-target Ext in all eight degrees. Their self-Ext dimensions are 1, 0, 0, 0, 0, 0, 0, 0. In the unfolded enveloping algebra the diagonal has self-Ext dimensions 1, 1, 0, 0, 0, 0, 0, 0 and one regular-target dimension at ff in degree two. The [stratifying ideal argument](../../threads/auslander-reiten-counterexample/notes/2026-12-06-052050-opposition-on-the-diagonal-of-the-quantum-endomorphism-algebra.md) gives the bounds beyond the computed range.

Run from the repository root. The inputs are deterministic. QPA uses right modules, row-vector actions and paths in traversal order.

```bash
uv run python experiments/auslander-reiten-counterexample/opposite_diagonal_116.py --output data/auslander-reiten-counterexample/opposite-diagonal-116.json
```

Codex ran the rational calculation on 2026-12-06T05:15:18.745943+09:00 with Python 3.12.11 and qpa-rust 0.2.1. The local JSON contains the quivers, relations, action matrices and Ext tables. Its SHA-256 for this run, including recorded time, is `95e2f7ef1b7f4735cc0a78a43c2b13022c43f19a52e9d2331d829bcf75138545`.
