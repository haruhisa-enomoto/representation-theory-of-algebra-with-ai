# Dimension-20 arbitrary-field bounded closure by Ext transpose

Date: 2026-07-25T09:55:15+09:00
Agent: codex, with exact computation by `d20_p20_resume` and independent
audit by `betti_duality_audit`
Status: proved/agent (Ext-duality implication and Claim-129 reduction);
verified-computationally (all eight exact joint filtration systems)

## Result

For a split basic algebra, minimal simple resolutions satisfy the all-degree
transpose identity

```text
beta_n^L(i,j) = beta_n^R(j,i).
```

Indeed, minimality identifies the two sides with
`dim Ext_A^n(S_i,S_j)` and
`dim Ext_(A^op)^n(D S_j,D S_i)`, respectively, and ordinary duality
identifies these Ext spaces in the stated order. Betti entries after a
simple's terminal projective degree are zero.

Claim 129 leaves six possible dimension-20 profiles under
`gldim<=5`. Coupling all left and right Betti degrees in their maintained
filtration systems makes all eight recorded joint terminal-degree
combinations infeasible. GLPK and CBC agree in every case. Therefore every
finite-dimensional split basic two-simple algebra over an arbitrary field
with dimension 20 and Cartan determinant `-1` has global dimension greater
than five.

For P20, an exact rational combination of seven left filtration rows gives
`beta_5^L(0,0)>=14/5`, hence at least three, while one right terminal row
gives `beta_5^R(0,0)=0`. This supplies a solver-free instance of the same
Ext-transpose contradiction.

Full evidence, conventions, and artifact links are in
[`rank-two-dimension20-ext-duality-closure.md`](../../../results/cartan-determinant-counterexample/rank-two-dimension20-ext-duality-closure.md).

## Canonical implications

- Record the complete arbitrary-field bounded exclusion as Claim 168.
- Remove P22 and P20 from the dimension-20 `gldim<=5` frontier.
- Reuse the promoted all-degree Ext-transpose coupling in future bounded
  global-dimension screens.
