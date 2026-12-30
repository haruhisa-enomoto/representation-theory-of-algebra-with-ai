# Target-aware quotient ranks and the D28 binary closure

Date: 2026-07-28T01:08:30+09:00

Agent: codex

Status: proved/agent (quotient-rank construction and stopping logic);
verified-computationally (exact `GF(2)` P452 and D25--D28 covers)

## Exact quotient-rank construction

Fix one primary quadratic component and one quotient-subspace fiber. In
either cubic compatibility test, let `F` be the tensor-extension space fixed
by the primary component and let `V` be the extension space determined by a
graph map. If `pi:E -> E/F` is the quotient map, rank-nullity on `V` gives

```text
dim(F intersection V) = dim(V) - rank(pi(V)).
```

Therefore the required cubic intersection dimension can be tested by
reducing the variable extension rows modulo a reduced basis of `F` and
checking one small binary rank bound. For each quotient basis vector, all
variants obtained by adding a primary vector are precomputed once. A graph
map is canonicalized only after both cubic rank bounds pass.

This is exactly the former universal-intersection test: it changes neither
the admissible graph maps nor their stabilizer action. Exact comparisons
against the former evaluator cover both primary orientations, unequal arrow
dimensions, the complete P7 retained cover, signatures, raw weights,
stabilizer orders, and stabilizer generators.

## Monotone work certificate

The target-aware constructor has four positive operational limits:

```text
factorized subspace choices
graph-rank tests
compatible graph choices
output orbits
```

Primary and quotient Grassmannian cardinalities are checked before their
subspaces are materialized. The graph-test limit is checked before a whole
fiber, while compatible graphs are yielded and capped incrementally.
Hitting any limit raises a typed incomplete-cover stop and can only park a
profile; it cannot certify closure. The recorded stop includes exact current
limits, phase, excess count, and all counts before stopping. Cache validation
accepts such a park only when this complete structure and the current graph
limit match; older conservative full-transverse parks and stale work-limit
parks are requeued.

Before any work limit, the elementary capacity

```text
h_3(s) <= arrows(s) * min(h_2(0), h_2(1))
```

closes a cubic target that is already dimensionally impossible. Thus an
empty exact target cover is never converted into an operational park.

## P452 closure

For

```text
D28-S012-(2,4)-P452
C=((6,7),(7,8))
h=((2,4),(3,5),(3,2),(1,2),(2,1),(1,0)),
```

the full transverse quadratic raw count is 3,183,575,040. Its orbit-count
lower bound 26,320 exceeded the former 20,000 output cap, so schema v10
parked it before cubic lookahead.

The factorized target-aware calculation is:

| Quantity | Exact value |
|---|---:|
| primary subspaces | 97,155 |
| primary orbits | 17 |
| quotient choices/orbits over primary representatives | 17 / 17 |
| graph-rank tests | 557,056 |
| cubic-compatible graph choices | 43,080 |
| quadratic output orbits | 530 |
| quadratic output raw weight | 43,614,720 |

The degree-three stage has 24,472 representative extensions, 15,360 output
orbits, and raw weight 1,736,824,320. The degree-four stage has 1,254
representative extensions, 1,206 output orbits, and raw weight 124,830,720.
Degree five has no extension. Hence the profile is nonrealizable before
filtered tails or QPA.

The maintained isolated fixture completed in 75.559 seconds. The production
runner then reused 4,707 exact D28 profile results, recomputed P452 in 122.0
seconds, and certified all 4,708 D28 profiles closed. A final contiguous
D25--D28 run revalidated 7,608 exact profiles with no parked, error, or
candidate row.

Commands, conventions, software, exact dimension counts, and local data
paths are recorded in
[`rank-two-gf2-gldim5-through-dimension28.md`](../../../results/cartan-determinant-counterexample/rank-two-gf2-gldim5-through-dimension28.md).

## Canonical implications

- Strengthen the binary rank-two `gldim<=5` certified frontier from algebra
  dimension 24 to algebra dimension 28.
- Retain the arbitrary-field D24 and D25 numerical frontiers independently.
- Replace the conservative target-aware full-transverse cap by the bounded
  factorized quotient-rank certificate.
- Make P452 the current homogeneous-construction benchmark while retaining
  D20/P20 as the complementary downstream/QPA fixture and P7 as a regression.
