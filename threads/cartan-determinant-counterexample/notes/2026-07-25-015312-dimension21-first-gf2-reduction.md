# Dimension-21 first `GF(2)` reduction

Date: 2026-07-25T01:53:12+09:00
Agent: codex
Status: verified-computationally

## Result

Complete homogeneous quotient-dual flag enumeration for the three
Claim-131 profiles gives

```text
profile   raw flags   GL(2,2)^2 orbits
P2                0                   0
P4              279                  13
P9            3,321                 123.
```

P2 has 525 quadratic flags, but none supports its required cubic layer.
Therefore the binary dimension-21 `gldim<=5` frontier consists only of P4
and P9.

The exact source, program, and updated report are

- `rank-two-dimension21-gldim5-gf2-homogeneous-flags.json`;
- [`rank-two-gf2-homogeneous-flag-cost.py`](../../../experiments/cartan-determinant-counterexample/rank-two-gf2-homogeneous-flag-cost.py); and
- [`rank-two-dimension21-gldim5-frontier.md`](../../../results/cartan-determinant-counterexample/rank-two-dimension21-gldim5-frontier.md).

## Canonical implications

- Record the P2 impossibility and the P4/P9 binary frontier as Claim 132.
- Enumerate P4 before P9.
