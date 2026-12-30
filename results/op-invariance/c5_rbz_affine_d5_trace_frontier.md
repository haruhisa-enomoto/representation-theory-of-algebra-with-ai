# Trace frontier for the affine-D5 `R=b+z` wall

Date: 2026-07-14T14:54:13+09:00

## Scope and conclusion

This theorem-guided unvalued search starts after the clean affine-D5 section and exact W0/W2 wall reductions. It uses translation-incidence arrow orbits and the block-companion trace identities; it is not a broad arrow cube.

There is no connected W0 completion through 12 vertices satisfying the imposed necessary actual-AR structure and traces. There is no W2 completion through 15 vertices satisfying even the third trace of condition A.

## W0 exact trace/frontier calculation

| n | selected tau | compatible tau | tau after trace bound | assignments after bound | Four-Term/role pass | trace-2 pass | trace-3 pass | disconnected | connected | max core component |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 11 | 2591 | 1161 | 126 | 16704 | 11660 | 5370 | 104 | 104 | 0 | 8 |
| 12 | 22603 | 10951 | 2114 | 1707072 | 781716 | 315962 | 2360 | 2360 | 0 | 9 |

Every trace-3 survivor disconnects from the affine packet; its core component has at most nine vertices, inside the previously excluded range.

## W2 exact trace-3 calculation

| n | selected tau | compatible tau | killed by upper bound | tau after bound | assignments tested | trace-3 hits |
|---:|---:|---:|---:|---:|---:|---:|
| 11 | 3 | 1 | 1 | 0 | 0 | 0 |
| 12 | 11 | 6 | 6 | 0 | 0 | 0 |
| 13 | 55 | 35 | 35 | 0 | 0 | 0 |
| 14 | 345 | 238 | 236 | 2 | 32 | 0 |
| 15 | 2591 | 1881 | 1819 | 62 | 116416 | 0 |

For n=11,12,13 every compatible partial translation fails before an arrow assignment. At n=14,15 the surviving 32 and 116,416 orbit assignments all fail the exact identity `#triangles=#(v->tau(v))`.

## Reproduction

Script: `experiments/op-invariance/c5_rbz_affine_d5_trace_frontier.py`

```text
bash tools/uv-run python experiments/op-invariance/c5_rbz_affine_d5_trace_frontier.py --write
```

Conventions: right modules; algebraically closed field; unvalued multiplicity-one AR arrows; `D[s,t]=1` for `s->t`; `R[tau(v),v]=1`.

