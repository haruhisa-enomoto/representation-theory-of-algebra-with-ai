# Computation: first breakdown of signed terrain decimation

Date: 2026-08-13T08:50:34+09:00
Agent: codex
Status: verified-computationally

## Question and scope

For a path-edge-free terrain graph `G` on `[m]`, let `delta_m(G)` be the
induced graph on the one-based even vertices, compressed by `2i -> i`, and
put

```text
Z_m(H)=sum_(delta_m(G)=H)(-1)^|E(G)|.
```

The previous closed computation proved through `m<=8` that every odd fiber
vanishes and that an even fiber is nonzero exactly when `H` is right-covered.
This computation determines every fiber at `m=9` and `m=10`, using all
`42271` path-edge-free terrain cores on eight vertices. It also directly
enumerates the two new rows in each exceptional `m=10` fiber.

## Conventions and encoding

A graph is terrain-like when

```text
{a,c},{b,d} in E and a<b<c<d  =>  {a,d} in E.
```

Path edges are absent. Edge sets use integer masks in lexicographic edge
order. Implementation vertices are zero-based; displayed edges are
one-based. A graph on `[r]` is right-covered when every `i<r` has a neighbor
to its right.

## Implementation

- Program:
  `experiments/type-a-pretorsion-combinatorics/terrain_decimation_breakdown.py`
- Backend: exhaustive Python bit-mask enumeration with exact ancestor-forest
  and two-row transfers
- Python: 3.12.11
- Exact command from repository root:

  ```text
  bash tools/uv-run python experiments/type-a-pretorsion-combinatorics/terrain_decimation_breakdown.py
  ```

- Deterministic; no seed or sampling.

For `m=9`, every eight-vertex core is extended by the lower ideals of its
last-vertex ancestor forest. The full ideal polynomial is accumulated, not
only its value at `-1`.

For `m=10`, delete the first two vertices. The remaining eight-vertex core
has fixed even projection. Edges from the second new vertex to old even
vertices are prescribed by `H`; its remaining edges are summed directly,
and the first-row alternating sum is evaluated by the proved interval-downset
recursion. For each exceptional fiber, all choices in both new rows are then
enumerated directly, producing its complete rank polynomial.

## Output

- Machine-readable artifact:
  `data/type-a-pretorsion-combinatorics/terrain_decimation_breakdown_v1.json`
- Verifier:
  `experiments/type-a-pretorsion-combinatorics/terrain_decimation_breakdown.py`

The decisive distributions are

```text
m=9:   56 fibers, values {-1:1, 0:54, 1:1}, global sum 0;
m=10: 608 fibers, values {-1:2, 0:449, 1:157}, global sum 155.
```

## Result

The signed even-vertex decimation conjecture is refuted at its first untested
rank. At `m=9`, precisely two fibers are nonzero:

```text
Z_9(empty)      = -1,
Z_9({{1,4}})    =  1.
```

Thus the assertion that every odd fiber vanishes is already false. The two
exceptions cancel after toggling the base edge `{1,4}`, so the global signed
sum remains zero.

At `m=10`, all `155` right-covered graphs on `[5]` still have signed fiber
value `1`, but four additional non-right-covered fibers occur:

```text
H={{1,5},{2,5}}                         Z_10(H)=-1,
H={{1,4},{1,5},{2,5}}                   Z_10(H)= 1,
H={{1,5},{2,5},{4,5}}                   Z_10(H)= 1,
H={{1,4},{1,5},{2,5},{4,5}}             Z_10(H)=-1.
```

They form two sign-opposite pairs under toggling `{1,4}`. Consequently the
four corrections again cancel globally and

```text
sum_H Z_10(H)=155=G_10.
```

The right-covered class therefore remains the positive Genocchi core, but it
is not the full signed support. The hidden Genocchi number requires a second
cancellation on the projection graphs beginning at `m=9`, rather than a
fiberwise delta identity.

## Canonical implications

1. Refute the signed even-vertex decimation conjecture and replace the old
   fiberwise-positive route.
2. Retain right-covered terrain graphs and their q-Gandhi grading as the
   positive core, which remains correct.
3. Make the induced secondary cancellation on projection graphs the active
   QNEG problem; the first correction pairs are toggled by `{1,4}`.
