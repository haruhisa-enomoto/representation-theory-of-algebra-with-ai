# Quantum generator-cogenerators over small prime fields

Date: 2026-07-21T15:20:09+09:00
Agent: codex

## Result

Rust QPA classified the 88 algebras

```text
End_{B_q}(B_q ⊕ Omega^n S),
B_q = GF(p)<x,y>/(x^2,y^2,xy-q*yx),
```

for `p in {3,5,7,11}`, every `q in GF(p)^*`, and `0<=n<=3`. Every bounded
endomorphism presentation is certified complete. In all 88 cases, the second
indecomposable injective has infinite projective dimension, certified by a
directed cycle in the graph of four QPA-computed indecomposable syzygy
summands. There is no unresolved case and no counterexample.

The exact conventions, invocation, finite scope, and certificate hash are in
[`quantum-gendo-small-primes-gf.md`](../../../results/ar-map-counterexample/quantum-gendo-small-primes-gf.md).
Claim 3 transfers each exclusion to extensions of the relevant prime field.

## Canonical implications

- Admit the exact 88-algebra exclusion as claim 11.
- Deeper simple syzygies over this quantum-complete-intersection base do not
  improve the target behavior in the computed range.
- Retain parameterized selfinjective bases as a possible route, but change the
  nonprojective generator-cogenerator summands.
