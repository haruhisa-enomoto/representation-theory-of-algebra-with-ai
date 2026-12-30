# Rank-two dimension 25 closes by the depth-two terminal tail

Date: 2026-07-24T18:21:09+09:00
Agent: codex, with independent audits by `rank2_g4_theory` and
`rank2_g4_independent_audit`
Status: proved/agent (structural reduction);
verified-computationally (exact profile census)

## Result

Let `A` be a finite-dimensional split basic algebra over an arbitrary field
with exactly two simple modules, `dim_k A=25`, and `det C(A)=-1`. Then

```text
gldim(A)>4.
```

This is a strict bounded-global-dimension result, not an
infinite-global-dimension conclusion.

## New structural input

In the global-dimension-four setup of Claim 95, let `P_u` be the long
projective and `P_v` the short one. Put

```text
a=C[u,u],       b=C[u,v],       r=dim Ext^1(S_v,S_u).
```

The short simple's terminal differential injects

```text
Q_3=P_v^(a+1+y)
  -> J(P_u^(b+r) direct-sum P_v^y)=JQ_2.
```

Restricting to radical powers gives `J^tQ_3 -> J^(t+1)Q_2`. At `t=2`,
comparison of the long simple gives the `y`-independent necessary condition

```text
(a+1)(b-r) <= (b+r)(a-1-h_2(u)).
```

Apply the same condition to `A^op`. The argument uses actual radical tails,
so filtered higher-degree relations remain allowed over arbitrary fields.

## Exact closure

The dimension-25 frontier has `31` normalized Cartan-arrow states and
`1,345` necessary profiles. The previous screen partitions them as

```text
391 Loewy ties + 430 same-order + 510 quadratic failures + 14 residuals.
```

Seven residuals fail the new depth-two inequality on both module sides and
seven fail it on the right side. None remains. The fully labeled census has
`5,048` profiles and `1,299` full profile orbits; the 14 normalized
residuals are distinct orbits representing 50 labeled profiles.

The maintained run and two independent audits agree on the complete census,
symmetries, conventions, terminal-tail constraints, and zero-survivor
conclusion.

## Canonical implications

- Add Claim 102.
- Extend the arbitrary-field split-basic rank-two `gldim>4` frontier through
  dimension 25.
- Raise the dimension floor for a rank-two global-dimension-four
  counterexample to 26.
- Reuse the full family `J^tQ_3 -> J^(t+1)Q_2` in later rank-two screens.
