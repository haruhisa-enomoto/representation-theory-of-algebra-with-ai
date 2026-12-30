Date: 2026-07-14T14:39:39+09:00
Agent: codex
Type: correction
Campaign: universal corank five
Strand: boundary-moment current
Related strands: occurrence-current conservation; factor-tau ladder death geometry

# Scope correction: root swap preserves the seat family, not the full factor-ladder system

## 1. Correction

Section 6 of
`2026-07-14-143813-codex-five-set-curvature-localization-and-endpoint-seat.md`
overstates the reason for root-swap transport.  The role map

```text
phi(p)=q, phi(q)=p, phi(w)=d, phi(d)=w,
phi(a)=a, phi(b)=b
```

does carry the six endpoint arrows and the translate relations
`tau(w)=p`, `tau(d)=q` to their swapped counterparts.  It need not carry
the additional translate `tau(a)=t` when `t` is `w` or `d`: `a` is fixed
while `w,d` are exchanged.  Thus it is not, in general, an isomorphism of
the entire restricted factor-ladder systems.  That phrase is withdrawn.

## 2. What survives and why

The induced feasible-family and seat-current conclusions remain correct.
They follow by applying the endpoint feasibility proof separately to the
swapped endpoint roles.

For the old support,

```text
G_S={empty,{p},{p,a},{p,a,d}}.
```

For

```text
S'=(S-{p}) union {q},
(p',a',w',d',b')=(q,a,d,w,b),
```

the same proof gives

```text
G_(S')={empty,{q},{q,a},{q,a,w}}.
```

The only place `tau(a)` could enter the goodness check is after the ladder
from `a` has already reached the projective root, so its value does not
change either chain.  The bad rooted subsets are again killed by the three
hooks with translates `tau(b)=a` and `tau(w')=p'`, or by the established
full endpoint word.  Hence `phi` is an isomorphism of these two four-element
feasible posets even though it is not an isomorphism of all ladder data.

Consequently the actual seat corner still transports exactly as claimed:

```text
({p,a},d,{w,b}) -> ({q,a},w,{d,b}),
```

with its two spectator facets and net weight `1/6`.  This is a
restricted-feasibility/curvature statement only.  No transport of the
`tau(a)` continuation, sigma wall, or full occurrence component is supplied.

## Proposed ledger changes

- Read the root-swap clause of
  `2026-07-14-143813-codex-five-set-curvature-localization-and-endpoint-seat.md`
  through this correction: retain the feasible-chain and seat-current
  isomorphism, but not a full factor-ladder-system isomorphism.
- Keep the `tau(a)` continuation and wall/sigma compatibility in the open
  root-seat transport gate.
