# Dimensions 21 and 23 arbitrary-field bounded closures by Ext transpose

Date: 2026-07-25T10:10:03+09:00
Agent: codex, with exact computation by `ext_coupling_d21_d23`
Status: proved/agent (all-degree Ext transpose and prior frontier
reductions); verified-computationally (all eight exact joint filtration
systems)

## Result

Claims 131 and 141 leave respectively three dimension-21 and five
dimension-23 profiles under `gldim<=5`. Reconstructing every recorded left
and right terminal-degree system and imposing

```text
beta_n^L(i,j) = beta_n^R(j,i)
```

in every degree makes all eight joint systems infeasible. GLPK and CBC agree
on every source and coupled system. The dimension-23 P6 case has terminal
degrees `(4,5,5,5)` and directly audits zero-padding beyond the shorter
resolution.

Therefore every finite-dimensional split basic two-simple algebra over an
arbitrary field with Cartan determinant `-1` and dimension 21 or 23 has
global dimension greater than five.

Full evidence and artifact links are in
[`rank-two-dimension21-dimension23-ext-duality-closure.md`](../../../results/cartan-determinant-counterexample/rank-two-dimension21-dimension23-ext-duality-closure.md).

## Canonical implications

- Record the combined bounded exclusion as Claim 169.
- Remove the three dimension-21 and five dimension-23 arbitrary-field
  profiles from the active `gldim<=5` frontier.
