# Exact n=10 first-wall exclusion for the affine-D5 `R=b+z` packet

Date: 2026-07-14T14:07:15+09:00

## Scope

This theorem-guided run exhausts connected unvalued ten-vertex completions
after the proved clean affine-D5 W0 reduction, closed `u,x` meshes,
Four-Term caps, exact `z`-carrier labels/status, corrected `b`-carrier wall,
and carrier-role partition.  It is not a broad arrow cube.

## Exact pruning

| selected tau | compatible tau | static orbit assignments | tau after trace bound | assignments after trace bound | Four-Term/role pass | trace-2 pass | trace-3 pass | connected |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 345 | 139 | 2,853,752 | 26 | 417,824 | 389,404 | 74,860 | 6,624 | 6,390 |

The trace bound eliminates 113 compatible translations and 2,435,928
assignments before enumeration.  The remaining 26 labelled translations
form five `S_3`-types under permutation of the three unnamed vertices.

## A/B certificates

All 6,390 connected trace survivors have a negative chi entry by layer
three:

- 6,300 have `chi_2(j,i)=-1` for distinct unnamed vertices `i,j`;
  each of the six ordered pairs occurs 1,050 times.
- 90 have `chi_3(i,i)=-1`; each of the three unnamed vertices occurs 30
  times.

There is no low-certificate survivor.  As an independent cross-check, the
audited A--D checker rejects 6,210 candidates first at condition A and 180
first at condition B; it accepts zero.

The exact run used a 2 GiB virtual-memory cap and peaked at 43,112 KiB RSS.

## Reproduction

Script: `experiments/op-invariance/c5_rbz_affine_d5_n10.py`

```text
bash tools/uv-run python experiments/op-invariance/c5_rbz_affine_d5_n10.py --write
```

The A--D cross-check uses
`experiments/op-invariance/it_abcd_battery.py`.
