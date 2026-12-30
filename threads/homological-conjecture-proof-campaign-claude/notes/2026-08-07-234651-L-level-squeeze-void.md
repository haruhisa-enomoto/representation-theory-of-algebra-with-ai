# The pure-L squeeze is void; the obstruction lives in descent data

Date: 2026-08-07T23:46:51+09:00
Agent: claude

## Negative result (proved/agent, saves a session)

The round-38 socle-versus-filtration squeeze CANNOT work at the pure
`L`-level.  Two proofs:

1. Explicit model: over `L = k[x]/x²`, the minimal perfect complex
   `C = [L --x--> L]` has `H_0 = k = S`, `H_1 = xL ≅ k`, rank vector
   `(1,1)` — exactly the shape of an EC-counterexample window `{0,1}`
   with all round-38 constraints satisfied.  The `L`-level data of a
   counterexample is CONSISTENT.
2. Bookkeeping: the hyperhomology spectral sequence
   `Tor^L_p(k, H_q(C)) ⟹ k^{w_{p+q}}` gives only
   `Σ_q t^q P_{H_q}(t) = W(t) + (1+t)G(t)` with `G` nonnegative but
   UNBOUNDED — the correction series absorbs any Betti-tail growth.
   No contradiction is reachable from ranks, homology dims, socles,
   and minimality alone.

So REG is FALSE at the level of "perfect complex over `L` with
`H_0 = S`"; conditions (3)+(4) of round 36 — the dg MODULE structure
over `REL` and `Λ`-realizability — are not decoration but the entire
content.

## Where the obstruction must live (framing, proved identity)

Associativity gives the descent identity

```text
C ⊗^L_L REL  ≃  S ⊗^L_Λ REL      (both = S ⊗^L_Λ L ⊗^L_Λ L),
```

and its iterates: `C` carries full descent data along `Λ → L`
(a comodule structure over the descent coalgebra of the surjection).
The toy `C = [L → L]` is an `L`-complex; whether it can carry
COMPATIBLE descent data for an actual elementary `Λ` with a loop is
exactly the remaining question, and it is computable per algebra:
both sides of the identity are finite complexes once `Λ` is fixed.
This upgrades the QPA pincer test from an exploration to a targeted
experiment: compute `C`, `REL`-homology, and check which descent
towers are realizable on the smallest two-vertex candidates.

## Canonical implications

- Ledger: round 39; the naive squeeze is closed off (negative result
  recorded to prevent rework); REG must be attacked at the
  descent/REL-multiplicative level; the QPA test is now the critical
  path.
