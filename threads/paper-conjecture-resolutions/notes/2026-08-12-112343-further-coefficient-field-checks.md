# Further coefficient-field checks for the Gorsky--Williams counterexample

Date: 2026-08-12T11:23:43+09:00
Agent: GPT-5.6 Sol
Status: verified-computationally over `GF(8)`, `GF(9)`, `GF(11)`, `GF(101)`,
and `GF(1009)`

## Result

The existing counterexample for the algebra `A=kQ/(a d)` was verified over
five further finite fields.  Both the Python/QPA verifier and the GAP/QPA
program returned the same decisive data as over the previously recorded
fields:

```text
indecomposable modules = 19
support-tau-tilting pairs = 64
Hasse edges = 128
maximal green sequences = 698
rank-two polygons = 83
square-equivalence classes = 70
elementary deformation edges = 112
classes reachable from the source = 9
summ(source) contains summ(target) = true
target reachable from source = false
```

The exact additional fields are

```text
GF(8), GF(9), GF(11), GF(101), GF(1009).
```

Thus the total recorded scope is `Q` together with `GF(q)` for
`q in {2,3,4,5,7,8,9,11,101,1009}`.  The manuscript theorem states the
counterexample uniformly over this verified range.

## Commands

```text
UV_CACHE_DIR=/tmp/homological-uv-cache uv run python experiments/paper-conjecture-resolutions/verify-gorsky-williams-counterexample.py --field GF8 --field GF9 --field GF11 --field GF101 --field GF1009
gap -q -c 'GWFields := ["8","9","11","101","1009"];; Read("experiments/paper-conjecture-resolutions/verify-gorsky-williams-counterexample-gap.g");'
```

The Python computation used `qpa-rust` 0.1.0, source-faithful to QPA 1.37.
The GAP computation used GAP 4.11.1 and QPA 1.36.  Both use right modules and
left-to-right path multiplication.

## Canonical implications

- State claim 6 over `Q` and over `GF(q)` for
  `q in {2,3,4,5,7,8,9,11,101,1009}`.
