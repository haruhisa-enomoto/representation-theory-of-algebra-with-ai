# Dimension-22 exclusion at global dimension at most three

Date: 2026-07-24T13:28:29+09:00
Agent: codex, with independent audits by `dim21_arithmetic_pilot` and
`dim21_independent_math`
Status: proved/agent, with exact Cartan arithmetic verified computationally

## Outcome

There is no split basic finite-dimensional algebra over any field with two
simple modules, dimension `22`, Cartan determinant `-1`, and global
dimension at most three. Equivalently, every such algebra has

```text
gldim(A)>3.
```

This is a bounded-global-dimension exclusion, not a proof of infinite global
dimension.

## Complete Cartan and arrow frontier

Write

```text
C=[[a,b],[c,d]],       a+b+c+d=22,       ad-bc=-1.
```

For row sums `r=a+b` and `t=c+d=22-r`, the determinant equation is

```text
at-rc=-1.
```

It has one positive-entry solution for each `r in {2,...,20}` coprime to
`22`, hence eight labeled matrices. Under opposition and simultaneous
vertex interchange they form two orbits represented by

```text
[[2,1],[13,6]],       [[2,3],[7,10]].
```

The first admits no Claim-14 arrow pair: its one-dimensional off-diagonal
corner leaves no degree-four radical-layer room. For

```text
C=[[2,3],[7,10]],
```

the eight second-syzygy inequalities and `J^4!=0` leave, up to the standard
symmetries,

```text
(m,n)=(4,2),(5,2),(6,2).
```

## Coarse Betti contradiction

The inverse transpose is

```text
C^(-T)=[[-10,7],[3,-2]].
```

For left-simple resolutions at `gldim<=3`, Euler therefore requires

```text
B2_01>=m+7,       B2_10>=n+3.                   (1)
```

The diagonal radical budgets are `(1,9)`, so the sum of common even-layer
dimensions is at most one. The off-diagonal budgets are `(7,3)`.
First/last deletion and initial-degree filtration consequently give

```text
B2_01<=m-(7-m)=2m-7,
B2_10<=n-(3-n)=2n-3.                            (2)
```

For the three arrow pairs, (1) and (2) read

| Arrows | Required | Coarse upper bound |
|---|---:|---:|
| `(4,2)` | `(11,5)` | `(1,1)` |
| `(5,2)` | `(12,5)` | `(3,1)` |
| `(6,2)` | `(13,5)` | `(5,1)` |

Every pair is impossible. No radical-layer profile or field-specific
presentation enumeration is needed.

## Exact arithmetic record

The exact command was

```text
uv run python experiments/cartan-determinant-counterexample/rank-two-dimension22-gldim3-frontier.py > data/cartan-determinant-counterexample/rank-two-dimension22-gldim3-frontier.json
```

The run used Python `3.12.11` and the maintained Cartan-frontier and coarse
Betti libraries. It checks all eight labeled matrices, both full symmetry
orbits, the unique Claim-14 orbit, its three normalized arrow pairs, and
their strict Betti deficits. No QPA computation is used.

Evidence:

- `rank-two-dimension22-gldim3-frontier.json`
- [`rank-two-dimension22-gldim3-frontier.py`](../../../experiments/cartan-determinant-counterexample/rank-two-dimension22-gldim3-frontier.py)
- [`frontier.py`](../../../lib/cartan_rank_two/frontier.py)
- [`betti.py`](../../../lib/cartan_rank_two/betti.py)

## Canonical implications

- Close the complete split-basic rank-two dimension-22 frontier at
  `gldim<=3` over every field.
- Do not enumerate its radical-layer profiles or finite-field
  presentations; the profile-free bound is exhaustive.
- Continue using the coarse screen before profile enumeration at later
  dimensions.
