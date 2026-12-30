# Fixed-span tail reduction and the P7 benchmark

Date: 2026-07-27T20:55:42+09:00

Agent: codex

Status: proved/agent for the fixed-span reduction;
verified-computationally for the stated `GF(2)` P7 cover and timings

## Exact fixed-span reduction

Let `V` be a finite-dimensional vector space over a field, let `F` be a
fixed subspace, and let

```text
r_j(x) = b_j + sum_i x_i e_{ji}
```

be affine row families. If every effect `e_{ji}` of one row lies in `F`,
then

```text
span(F,r_j(x)) = span(F,b_j)
```

for every assignment `x`. Thus `b_j` may be promoted to the fixed span.
Iterating this operation is exact because each promotion can make further
effect rows fixed.

For the final fixed span, let `pi:V -> V/F` be the quotient map. Then

```text
rank span(F,r_1(x),...,r_m(x))
  = dim F + rank span(pi r_1(x),...,pi r_m(x)).
```

Moreover, two assignments generate the same full row space exactly when
their quotient row spaces agree. This proves both optimizations used by the
filtered-tail pipeline: rank-only stages evaluate only the residual affine
rows, and ideal equality compares their canonical quotient signatures.

To recover the canonical full signature, use an RREF basis of `F` and an
RREF quotient basis whose fixed pivot coordinates vanish. Eliminate the
quotient pivots from the fixed rows and merge the two pivot-ordered bases.
The result is the canonical RREF of the full space.

## Implementation and exhaustive audit

`filtered_tail_rank` now prepares the fixed span once per truncation,
combines effects belonging to the same tail coordinate, iterates constant-row
promotions, and deduplicates identical residual affine rows. The rank-only
path retains the cheaper echelon rank. `filtered_ideal_class_space` uses
quotient signatures and lifts one canonical full signature per equality
class.

The checked-in P2 regression preserves all 256 terminal-tail signatures and
action permutations. An independent differential audit compared the old
direct RREF with the prepared quotient-and-lift method on every feasible
tail:

| Cover | Tails | Direct RREF | Prepared | Mismatches |
|---|---:|---:|---:|---:|
| P2 terminal | 256 | 0.375 s | 0.054 s | 0 |
| P7 orbit 0 | 4,096 | 38.612 s | 2.569 s | 0 |
| P7 orbit 1 | 4,096 | 38.114 s | 2.927 s | 0 |

Every lifted signature was already canonical. A separate exhaustive
`2^18`-assignment audit of P7 orbit 0 found no rank mismatch. The two P7
rank-only censuses fall from `42.946+39.992` seconds to about
`2.00+2.18` seconds, with the complete dimension distributions unchanged.

The focused regression gate was:

```text
86 passed in 25.00s
```

covering filtered ranks, ideal equality, filtered actions, campaign cache,
and benchmark-fixture behavior.

## Complete P7 pipeline and benchmark promotion

The exact natural profile is

```text
D26-S004-(4,2)-P7
Cartan = ((4,3),(11,8))
layers = ((4,2),(2,4),(4,1),(1,3),(3,0))
field = GF(2), global-dimension bound = 6.
```

The complete pipeline has two terminal homogeneous orbits. For each orbit,

```text
262,144 raw tails
  -> 4,096 flat tails
  -> 4,096 distinct ideals
  -> 1 filtered-isomorphism class
  -> 1 positive-grading closure.
```

Thus the profile is closed in the stated finite scope, with no candidate and
no QPA representative. Aggregate exact counts are 8,192 flat ideals, two
filtered classes, two grading closures, and 434,176 filtered-action steps.

On the same code before quotient-signature equality, the full pipeline took
`125.300` seconds, including `83.844` seconds for ideal equality. The stable
benchmark command

```bash
tools/benchmark_cartan_hunt.sh optimized \
  --fixture d26-p7-generated --workers 5
```

takes `54.067` seconds:

| Stage | Seconds |
|---|---:|
| homogeneous cover | 29.384 |
| filtered-tail census | 4.364 |
| ideal equality | 12.527 |
| filtered action | 7.664 |
| total | 54.067 |

The exact outcome and counts are unchanged. P7 is therefore promoted to the
current Presentation/QPA benchmark. It is a natural complete workload in the
preferred timing band; its zero QPA count is an outcome of the exact earlier
screens, not a sampled or truncated benchmark.

The machine-readable comparison is
`cartan-hunt-d26-p7-fixed-span-benchmark-completed.json`.

## Canonical implications

- Add the fixed-span quotient statement as Claim 49.
- Replace the awaiting-successor Presentation/QPA state by the complete
  `d26-p7-generated` fixture.
- Preserve generated P25 and P30 as completed regressions rather than current
  benchmark fixtures.
- The next exact P7 optimization target is the isolated degree-five block
  obstruction; it is logically separate from the fixed-span reduction.
