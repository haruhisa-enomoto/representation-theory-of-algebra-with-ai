# Rank-two dimension 29 closes at global dimension four

Date: 2026-07-24T21:37:34+09:00
Agent: codex, with independent audit by `rank2_d29_g4_audit`
Status: proved/agent (structural reductions);
verified-computationally (exact profile census)

## Result

Every finite-dimensional split basic algebra `A` over an arbitrary field
with exactly two simple modules,

```text
dim_k A=29,       det C(A)=-1,
```

satisfies `gldim(A)>4`.

## Evidence

The exact census directly enumerates 28,294 labeled necessary
radical-layer profiles in 8,266 full opposition/vertex orbits. The previous
Loewy-order and quadratic screen leaves 179 orbits; every one has
`C=[[7,5],[10,7]]`. All terminal radical-tail inequalities leave exactly
three orbits.

One survivor has arrows `(5,1)`, quartic quotient-dual lines
`H_4^0,H_4^1`, and `dim H_5^0=2`. Degree-one generation requires

```text
H_5^0 <= (H_4^0 tensor V) intersect (V tensor H_4^1),
```

but the intersection of the two indicated line products has dimension at
most one over any field. This profile is unrealizable.

The other two have arrows `(7,1)`. On source-indexed right modules, the
strict unique-arrow cover of the simple `T` at the unique-arrow source
gives `K=Omega^2(T)` with a filtration-one three-space in `K e_1` and
`dim K e_0=2`. The three-space injects into `top(K)` and maps through the
only outgoing arrow into the two-space. Its nonzero kernel is a top-socle
copy of `T`, so `T|Omega^2(T)` and `pd(T)=infinity`. Opposition and vertex
exchange cover the other labeled orbit members.

The maintained computation records the complete exact census and all
numerical structural premises. A separate implementation reproduced the
census and independently audited both characteristic-free arguments. Full
counts, conventions, proof, command, and links are in
[`rank-two-dimension29-gldim4-closure.md`](../../../results/cartan-determinant-counterexample/rank-two-dimension29-gldim4-closure.md).

## Canonical implications

- Add Claim 110.
- Extend the arbitrary-field split-basic rank-two `gldim>4` boundary through
  dimension 29.
- Raise the dimension floor for a rank-two global-dimension-four
  counterexample to 30.
