# Binary dimension-23 profile P24 is nonrealizable

Date: 2026-07-25T04:16:13+09:00
Agent: codex, with exact orbit computation by `d20_p4_p6_equality`
Status: proved/agent (universal-layer obstruction);
verified-computationally (complete homogeneous flag cover)

## Result and scope

There is no finite-dimensional split basic algebra over `GF(2)` with the
Claim-141 profile

```text
D23-S08-(3,2)-P24.
```

The profile has repository Cartan matrix `[[3,4],[7,9]]`, arrow counts
`(3,2)`, and positive radical layers
`[[3,2],[2,3],[4,2],[0,5]]`.

## Exact homogeneous cover

The stagewise quotient-dual flag enumeration uses the full
`GL(3,2) x GL(2,2)` arrow-change group of order 1,008:

```text
degree    labelled flags    arrow-change orbits
2                908,145                   1,147
3                 15,099                      56
4                      0                       0
```

The verifier independently recovers the degree-two and degree-three labelled
counts from the recorded stabilizer distributions.

For the 56 cubic orbit representatives, the dimensions of the universal
quartic layer are distributed as

```text
universal dimensions    representatives
(2,4)                                41
(3,4)                                11
(4,4)                                 4
```

Every cubic representative therefore has only four dimensions available in
the start-1 quartic layer, whereas P24 requires five. No quartic extension
exists. Consequently the terminal homogeneous cover, filtered-presentation
cover, and QPA workload are all empty.

## Durable computation

- [`homogeneous.py`](../../experiments/cartan-determinant-counterexample/rank-two-dimension23-gldim5/p24/homogeneous.py)
  and `homogeneous.json`
- [`verify.py`](../../experiments/cartan-determinant-counterexample/rank-two-dimension23-gldim5/p24/verify.py)
  and `cover-audit.json`

The canonical computation and independent audit reproduce the empty cover.
Ruff and bytecode compilation pass.
