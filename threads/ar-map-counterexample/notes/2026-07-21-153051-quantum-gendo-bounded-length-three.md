# Bounded small modules over quantum complete intersections

Date: 2026-07-21T15:30:51+09:00
Agent: codex

## Result

For `p in {3,5,7,11}` and every `q in GF(p)^*`, Rust QPA enumerated every
nonprojective indecomposable right module `M` of length at most three over

```text
B_q = GF(p)<x,y>/(x^2,y^2,xy-q*yx)
```

and classified `End_{B_q}(B_q⊕M)`. The exact 266-case scope has:

| `dim M` | count | outcome |
|---:|---:|---|
| 1 | 22 | certified infinite pd |
| 2 | 200 | Auslander--Gorenstein |
| 3 | 44 | certified infinite pd |

Every infinite-pd result has a directed-cycle certificate in a four-class QPA
syzygy-summand graph. All endomorphism presentations are complete, with no
unresolved case and no counterexample. Exact conventions and the certificate
hash are in
[`quantum-gendo-bounded-length-three-gf.md`](../../../results/ar-map-counterexample/quantum-gendo-bounded-length-three-gf.md).

## Canonical implications

- Admit the exact 266-algebra exclusion as claim 12.
- Treat single nonprojective summands of length at most three as exhausted for
  these base parameters.
- Prioritize pairs of the two-dimensional modules, whose singleton
  endomorphism algebras are all Auslander--Gorenstein.
