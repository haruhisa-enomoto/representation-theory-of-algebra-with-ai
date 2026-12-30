# Source-projective toggle for terminal wall charge

Date: 2026-07-15T10:21:44+09:00

Command:

```bash
uv run python experiments/op-invariance/terminal_source_projective_toggle.py
```

Conventions: connected acyclic binary exact translation-incidence
presentations with topological labelling; terminal charge is
`(-1)^(|C|+#sink SCCs)`.

The minimal four-vertex residue fails the nonempty-mesh condition:
its graph source `0` is tau-defined. The first forward-covered wall
control has terminal masks `22` and `23`, paired by toggling source
projective `0`; its only wall fiber has `K(z)=z+z^2` and `kappa=0`.

## Targeted existing sector

| n | nonempty-mesh | with wall terms | forward-covered | forward-covered with wall terms | source-toggle failures |
|---:|---:|---:|---:|---:|---:|
| 2 | 1 | 0 | 1 | 0 | 0 |
| 3 | 5 | 0 | 5 | 0 | 0 |
| 4 | 49 | 1 | 48 | 0 | 0 |
| 5 | 926 | 11 | 917 | 7 | 0 |
| 6 | 32857 | 171 | 32703 | 129 | 0 |

This is the same bounded topologically labelled sector as the
wall-priority counterexample, used only as a targeted regression
check for the structural source toggle. The proof, not this table,
gives the unbounded acyclic theorem.
