# Exact `GF(4)` nonsplit-pencil tail probe

Date: 2026-07-24T00:13:25+09:00
Agent: codex
Status: verified-computationally for one fixed dimension-16 anchor

For the fixed nonsplit quadratic pencil in the residual
`G=(8,6), Aker=(7,5)` cell, the exact normalized gauge quotient of all
`4095` nonzero `GF(4)` tails has `149` orbits.

Every representative is an admissible dimension-16 algebra of Loewy length
five with repository Cartan matrix `[[3,4],[4,5]]`. The outcomes are:

```text
23  positive-grading certificates,
 9  syzygy-recurrence certificates only,
117 bounded unresolved through depth four,
 0  terminated simple traces.
```

This is a negative targeted probe, not a closure. The `117` bounded orbits
remain open, and the fixed pencil is only one anchor in the residual cell.

Full scope, conventions, and caveats are recorded in
[`2026-07-24-001325-dimension16-gf4-nonsplit-pencil-probe.md`](../../threads/cartan-determinant-counterexample/notes/2026-07-24-001325-dimension16-gf4-nonsplit-pencil-probe.md).

Durable artifacts:

- `rank-two-dimension16-gf4-nonsplit-pencil-depth4.json`
- [`rank-two-dimension16-gf4-nonsplit-pencil-all-tails-python-qpa.py`](../../experiments/cartan-determinant-counterexample/rank-two-dimension16-gf4-nonsplit-pencil-all-tails-python-qpa.py)
- [`merge-rank-two-dimension16-gf4-nonsplit-pencil-shards.py`](../../experiments/cartan-determinant-counterexample/merge-rank-two-dimension16-gf4-nonsplit-pencil-shards.py)
