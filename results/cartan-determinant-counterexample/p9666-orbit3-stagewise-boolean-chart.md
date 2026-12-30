# P9666 orbit-3 stagewise Boolean chart

Status: exact `GF(2)` runner optimization.

The P9666 orbit-3 tail chart has `2^49` raw assignments. At degree seven its
flat family is a nonlinear 8-parameter Boolean graph times a 13-parameter
linear fiber. The previous implementation expanded those `2^21` points and
then streamed `2^25` degree-eight rank evaluations.

The maintained census now carries the Boolean graph across later degrees.
At degree eight only `2^11` active assignments are evaluated; the flat set
is reparametrized as a 23-parameter chart. At degree nine only `2^8` active
assignments occur, and all are flat. Completion-safe misses fall back to the
prior exact streamed method.

The exact survivor counts are:

```text
degree 4: 2^18
degree 5: 2^14
degree 6: 2^26
degree 7: 2^21
degree 8: 2^23
degree 9: 2^23
```

The full production API returned all `8,388,608` distinct terminal tails in
historical order in `252.05` wall seconds, with maximum resident set size
`1,581,892` KiB. The former stable attempt was still inside the degree-eight
stream after more than 41 minutes.

Validation: `44` focused Boolean/stagewise tests and `125` broader
filtered-family, presentation, and cache tests pass.

The detailed algorithm and audit are in
[`2026-07-30-113327-boolean-chart-stagewise-continuation.md`](../../threads/cartan-determinant-counterexample/notes/2026-07-30-113327-boolean-chart-stagewise-continuation.md).
