# Dimension-24 Ext-duality frontier

Date: 2026-07-25T10:33:18+09:00
Agent: codex
Status: proved/agent (Ext-transpose necessity);
verified-computationally (all 107 joint terminal-degree systems)

## Result

Claim 140 leaves 51 arbitrary-field numerical profiles under
`gldim<=5`. Reconstructing every recorded left and right filtration system
and imposing

```text
beta_n^L(i,j) = beta_n^R(j,i)
```

in every degree leaves exactly 11 profile/terminal-degree boxes. The exact
list and the 107-system certificate are in
[`rank-two-dimension24-ext-duality-frontier.md`](../../../results/cartan-determinant-counterexample/rank-two-dimension24-ext-duality-frontier.md).
GLPK and CBC agree on all statuses.

Intersecting the 11 survivors with Claims 149, 154, 158, 162, and 167 leaves
exactly six unresolved profiles over `GF(2)`:

```text
D24-S04-(2,2)-P1, P22, P30, P117
D24-S05-(2,3)-P93, P117.
```

Survival means only that these necessary integer systems are feasible; it does
not establish realizability or finite global dimension.

## Canonical implications

- Record the exact reduction as Claim 170.
- Use the six-profile binary intersection as the dimension-24 presentation
  frontier.
