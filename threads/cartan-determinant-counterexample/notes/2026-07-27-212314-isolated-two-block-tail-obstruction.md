# Isolated two-block filtered-tail obstruction

Date: 2026-07-27T21:23:14+09:00

Agent: codex

Status: proved/agent for the block-rank theorem;
verified-computationally for the stated `GF(2)` P7 cover and audits

## Exact block-rank theorem

Let `B`, `C`, and `T` be matrices over a field, with compatible sizes, and
consider

```text
M(T) = [ B  T ]
       [ 0  C ].
```

Let the rows of `L` form a basis of the left kernel of `B`, and let the
columns of `N` form a basis of the right kernel of `C`. Then

```text
rank M(T)
  = rank B + rank C + rank(L T N).
```

In particular,

```text
rank M(T) = rank M(0)
```

if and only if `L T N=0`.

### Proof

Perform invertible row operations on the top block so that the rows of `B`
split into a basis of its row space followed by a basis of its dependencies.
The rows with nonzero first block contribute `rank B` independently. The
dependent combinations have zero first block and target components spanning
the rows of `L T`.

Now quotient the target block by the row space of `C`. The target rows
contribute `rank C`, while the remaining contribution is the rank of the
image of `L T` in that quotient. Multiplication by `N` realizes this quotient
map: a row kills `N` exactly when it belongs to the row space of `C`.
Consequently the remaining rank is `rank(L T N)`, proving the formula.

For a direct sum of path-block components of this form, the rank defects add.
This includes shared tail parameters: the evaluated component rows have
disjoint path-block support even when their coefficients use the same
parameters.

## Exact `GF(2)` implementation

The maintained row templates encode a homogeneous base row and linear effects
of binary tail coordinates. At a truncation degree, the implementation:

1. labels every base and effect by its unique homogeneous path block;
2. constructs the incidence graph `base block -> effect block`;
3. accepts the shortcut only when every nontrivial connected component is one
   directed two-block edge;
4. computes a basis of dependencies among the source rows;
5. reduces their tail effects modulo the target homogeneous row span; and
6. evaluates only the resulting symbolic obstruction rows.

Flattening the obstruction gives homogeneous equations in the tail bits.
Equations are keyed by the pair

```text
(source dependency, target quotient coordinate).
```

They are never merged merely because two dependencies use the same quotient
coordinate. This corrects the earlier defective P7 probe.

The stagewise census retains a linear parameter family until an exact
nonlinear fallback is needed. Intersecting that family with the obstruction
kernel produces only the surviving tails; rejected assignments are not
materialized. The full quotient-dimension distribution is still exact:
project the parameter family to the tail coordinates occurring in the
symbolic obstruction, enumerate that smaller image, compute its tiny ranks,
and multiply by the kernel multiplicity.

The gate is intentionally conservative. A within-block effect, a component
with more than two blocks, opposing edges, or a target block that emits a
further tail uses the previous exact fixed-span rank evaluator. A chain such
as `2->4->6` can acquire quadratic Schur-complement terms and is not covered
by the two-block formula as a one-step linear obstruction.

## Exact P7 obstruction

For each of the two terminal homogeneous orbits of

```text
D26-S004-(4,2)-P7,
```

the degree-five incidence graph has isolated edges

```text
2->4,  3->5
```

on each applicable vertex component. The degree-two source block has full
row rank, so its obstruction is zero. The nonzero degree-three obstruction
depends on precisely the zero-based tail slots

```text
1, 3, 5, 6, 7, 8
```

and has reduced equation masks

```text
256, 128, 64, 32, 8, 2.
```

Thus its equation rank is six and its kernel has dimension twelve. It cuts
out exactly `2^12=4,096` of the `2^18=262,144` tail assignments in each
orbit. On the 64 effective assignments, the obstruction-rank distribution is

```text
rank 0: 1
rank 1: 7
rank 3: 56.
```

Multiplying by `2^12` gives the complete quotient-dimension distribution

```text
dimension 26:   4,096
dimension 25:  28,672
dimension 23: 229,376.
```

At degree six the graph contains `2->4->6`; the new method correctly declines
and the fixed-span evaluator checks all 4,096 survivors. Every one remains of
dimension 26.

## Differential audit

The old exact rank evaluator and the new obstruction method were compared
assignment-by-assignment.

- P7 orbit 0: all 262,144 degree-four and 262,144 degree-five assignments,
  followed by all 4,096 degree-six survivors, agree.
- P7 orbit 1: the same complete three-stage comparison agrees.
- P2: all 9,728 staged direct evaluations agree, including the exact
  historical terminal-tail tuple order.
- Random component audit: 1,999 accepted two-component fixtures and 127,936
  tails agree on rank defect and equation zero locus.
- Random linear-family audit: 1,000 families and 41,181 assignments agree on
  ordered kernel survivors and complete defect distributions.

No mismatch was found. The P7 terminal stage dictionaries and terminal-tail
tuples are exactly those of the fixed-span reference.

## Performance and benchmark

On the stable P7 benchmark, the fixed-span implementation took `4.364`
seconds for the full two-orbit tail census. The first block implementation
took `0.996` seconds. Lazy linear-family propagation reduces it further to
`0.512` seconds, with per-orbit scratch measurements of about `0.230` and
`0.240` seconds. Thus the affected stage falls by `88.3%` from the fixed-span
baseline.

The current complete run remains the smallest natural workload exercising all
of the affected downstream stages:

```text
homogeneous cover       32.180 s
filtered-tail census     0.512 s
ideal equality          13.921 s
filtered action          8.681 s
total                   55.440 s
```

Every decision and count is unchanged: two terminal homogeneous orbits,
8,192 flat and distinct ideals, two filtered-isomorphism classes, 434,176
action steps, two positive-grading closures, no QPA representative, and no
candidate. Whole-process time varies by several seconds in unrelated stages;
the performance claim is the exact work elimination and measured tail-stage
reduction, not a claimed `54.067 -> 55.440` total regression or speedup.

The stable command is

```bash
tools/benchmark_cartan_hunt.sh optimized \
  --fixture d26-p7-generated --workers 5
```

The tracked manifest is
[`cartan-hunt-presentation-qpa-benchmark-frontier.md`](../../../results/cartan-determinant-counterexample/cartan-hunt-presentation-qpa-benchmark-frontier.md).
The local machine-readable comparison is
`data/cartan-determinant-counterexample/cartan-hunt-d26-p7-isolated-two-block-benchmark-completed.json`.

## Canonical implications

- Add the arbitrary-field block-rank statement as Claim 50.
- Use the isolated two-block obstruction before assignment-wise fixed-span
  ranks, with exact fallback on every rejected incidence graph.
- Keep P7 as the current Presentation/QPA benchmark because it remains a
  natural complete workload exercising the affected stages.
- Treat partial-component elimination and height-one stars as possible later
  extensions, not as consequences of the present production gate.
