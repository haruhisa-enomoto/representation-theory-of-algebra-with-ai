# Radical-tail projective-cover inequalities

Date: 2026-07-29T01:37:25+09:00

Agent: codex

Status: proved/agent

## Statement

Let `A` be a finite-dimensional split-basic algebra, let `J=rad A`, and let
`M` be a finitely generated left module. Write

```text
d_m(j)=[J^m M/J^(m+1)M:S_j],

H_r(k,j)=[J^r(Ae_j)/J^(r+1)(Ae_j):S_k].
```

Then, for every `m,r>=0` and every vertex `k`,

```text
d_(m+r)(k) <= sum_j H_r(k,j)d_m(j).                  (1)
```

For right modules, replace `Ae_j` by `e_jA`; the hunter realizes this by
transposing its Cartan, arrow, and radical-layer matrices. No finite
projective-dimension hypothesis is needed.

## Proof

Put `N=J^mM`. Its top multiplicities are the `d_m(j)`, so its projective
cover is

```text
P=direct_sum_j (Ae_j)^(d_m(j)) -> N.
```

The cover maps `J^rP` onto

```text
J^rN=J^(m+r)M
```

and maps `J^(r+1)P` onto `J^(m+r+1)M`. It therefore induces a surjection

```text
J^rP/J^(r+1)P ->
J^(m+r)M/J^(m+r+1)M.
```

Comparing the multiplicity of `S_k` proves (1).

In the loopless rank-two case, the adjacent rows reduce to

```text
d_(m+1)(1-j) <= a_j d_m(j),
```

where `a_j` is the number of arrows `j->1-j`.

## Relation to Route 1

The maintained `radical_layer_capacity` constraints are exactly the case
`m=0`; they use the projective cover of `M` itself. The rows with `m>0` use a
new projective cover of `J^mM`. They are not added to the hot solver path at
this checkpoint because no durable end-to-end pruning measurement yet
justifies their additional rows.

## Canonical implications

- Strengthen Claim 13 by (1).
- Do not integrate the `m>0` rows into Route 1 until a later natural frontier
  shows pruning that justifies their solver cost.
