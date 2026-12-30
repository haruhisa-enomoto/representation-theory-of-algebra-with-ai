# Terrain-core lexicographic matching through eight vertices

Date: 2026-08-11
Agent: codex

## Question

After removing the freely toggleable path edges from a terrain-like graph,
does the simplest possible single-edge matching explain the residual
`q=-1` behavior of the second-kind q-Gandhi polynomial?

## Conventions and method

A terrain-like graph on `[m]` satisfies

```text
{a,c},{b,d} in E and a<b<c<d  =>  {a,d} in E.
```

The closed stratum consists of **all** terrain-like graphs on `[m]` containing
no path edge `{i,i+1}`, for every `2<=m<=8`.  Non-path edges `(a,b)` are
scanned lexicographically.  At a scan step, all still-unmatched pairs of valid
cores which differ exactly at that edge are matched.  The enumeration is a
deterministic exhaustive bit-mask calculation.

Exact invocation from repository root:

```text
python3 experiments/type-a-pretorsion-combinatorics/terrain_qneg_matching.py --max-m 8
```

Backend: CPython 3.12.11.  Runtime for the recorded run was 10.21 seconds.
There is no random input.  The verifier independently checks that restoring
the `m-1` free path edges gives the already certified q-Gandhi/image-closed
rank row for `A_(m-1)`.

## Results

| `m` | cores | matched pairs | critical ranks | signed core sum |
|---:|---:|---:|---|---:|
| 2 | 1 | 0 | `0:1` | 1 |
| 3 | 2 | 1 | none | 0 |
| 4 | 7 | 3 | `1:1` | -1 |
| 5 | 38 | 19 | none | 0 |
| 6 | 295 | 146 | `2:1, 4:2` | 3 |
| 7 | 3,098 | 1,549 | none | 0 |
| 8 | 42,271 | 21,127 | `3:1, 5:6, 7:4, 9:5, 11:1` | -17 |

Thus the matching is perfect for every tested odd `m=3,5,7`.  For every
tested even `m=2,4,6,8`, all critical cores have parity `m/2-1 mod 2`, and
their numbers are `1,1,3,17`, the relevant ordinary Genocchi numbers.  The
matching therefore realizes, in this exact finite scope, both the extra
odd-`m` cancellation and the normalized even-`m` Genocchi evaluation.

The verifier also checks the proved first-row reduction.  After the first
`m-2` edge coordinates, the survivor counts for `m=2,...,8` are

```text
1, 0, 1, 2, 19, 116, 1567.
```

Every such survivor has vertex `1` isolated, and the exact survivor set agrees
with the down-set recursion `epsilon_d=epsilon_(g(d)-1)-epsilon_(d-1)` from
the proof note.

## Evidence scope

This is `verified-computationally` only for `2<=m<=8`.  The all-rank statement
is a conjecture.  In particular, the calculation does not prove that the
matching is perfect for every odd `m` or characterize the critical cores for
every even `m`.

Machine-readable output:
`data/type-a-pretorsion-combinatorics/terrain_qneg_matching_v1.json`.
