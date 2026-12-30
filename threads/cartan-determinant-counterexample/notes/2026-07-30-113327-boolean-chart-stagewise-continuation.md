# Boolean-chart continuation for stagewise flat tails

Date: 2026-07-30T11:33:27+09:00

Agent: codex

Status: verified-computationally for the exact P9666 orbit-3 workload;
maintained exact implementation with completion-safe fallbacks.

## Problem

The stagewise filtered-tail census already retained linear flat families as
bases and split the first nonlinear rank condition into active and inactive
coordinates. On P9666 orbit 3, degree seven produced 256 flat states in a
16-dimensional active cube, with a 13-dimensional inactive fiber. The old
continuation expanded this nonlinear graph times fiber to `2^21` tail
integers, added four degree-eight coordinates, and streamed `2^25` exact
rank evaluations.

The deployed stable run remained in this stage after more than 41 minutes
and used about 2.4 GiB. It was stopped under the standing background-hunt
contract once the exact replacement was validated.

## Exact continuation

The maintained census now:

1. detects when the first nonlinear survivor set has power-of-two size and
   admits an injective coordinate graph;
2. retains it as Boolean ANF expressions times its inactive linear fiber;
3. adds later tail coordinates as fresh Boolean parameters;
4. forms each later filtered ideal matrix directly over that Boolean chart;
5. enumerates only parameters occurring in the residual rank matrix;
6. restricts a power-of-two flat locus to another injective coordinate graph;
   and
7. uses the prior exact streamed enumeration whenever a work limit, graph
   cardinality, or coordinate-projection condition misses.

No miss is a closure or a coverage cap.

For orbit 3, the degree-seven family becomes an 8-parameter nonlinear graph
times a 13-parameter fiber. Adding the four degree-eight coordinates gives
25 parameters, but the degree-eight rank condition uses only 11. Exactly
512 of its 2,048 active assignments are flat, so the complete locus has
`2^23` points and is reparametrized by a 23-parameter Boolean chart.
Degree nine uses only eight parameters, and all 256 active assignments are
flat.

The terminal Boolean functions are evaluated by a vectorized subset
transform. Their historical raw-assignment order is recovered by the same
tail-bit permutation as before, using a vectorized stable integer order
rather than millions of Python key calls.

## Exact audit

The optimized full orbit-3 census returned:

```text
degree  input branches  flat survivors
4       2^18            2^18
5       2^24            2^14
6       2^32            2^26
7       2^29            2^21
8       2^25            2^23
9       2^23            2^23
```

The raw tail cube has size `2^49`; the terminal family contains exactly
`2^23=8,388,608` distinct tails in historical order. The completed
production-API run took `252.59` CPU seconds and `252.05` wall seconds with
maximum resident set size `1,581,892` KiB. The preceding implementation
with a Python terminal sort took `276.68` wall seconds and `1,845,028` KiB.

Focused Boolean-chart and stagewise tests pass (`44` tests), including the
established P2 exact terminal-tail regression. The broader filtered-family,
presentation, and campaign-cache suite passes (`125` tests).

The remaining cost is preparation of the degree-nine symbolic filtered
ideal matrix, not enumeration of its active rank cube.

## Canonical implications

- The exact runner may retain nonlinear flat graphs through later radical
  degrees instead of expanding them immediately.
- This is a generic exact optimization; it proves no new algebraic closure.
- P9666 orbit 3 is separately recurrence-closed by a stronger mathematical
  certificate, so the deployed runner will normally skip this particular
  census altogether.
