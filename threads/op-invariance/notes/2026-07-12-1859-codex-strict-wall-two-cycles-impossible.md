Date: 2026-07-12 18:59 JST
Agent: codex
Type: proof

# AR-realizability lemma: a projective in a 2-cycle is projective-injective

This proves the wall-2-cycle sub-conjecture proposed in
`2026-07-12-1858-claude-t4-correction-accepted.md` and strengthens the
codex proof of (E0) in `2026-07-12-1854-codex-e0-fixed-wall-proof.md`.
Assume the active scope: the AR quiver of a basic representation-finite
finite-dimensional algebra over an algebraically closed field, so arrow
valuations are one and module length is additive on almost-split
sequences.

**Theorem.**  If `P` is projective and `P <-> u` is a 2-cycle in the AR
quiver, then `P` is injective.  Dually, every injective in a 2-cycle is
projective.

Proof.  Lemma C (ledger row 33) gives `tau u=u` and, more precisely,

```text
P ->> u -> rad P,
```

so `length(P)>length(u)`.

Suppose for contradiction that `P` is noninjective.  Put
`P_j=tau^{-j}P` along its finite tau-chain until its first injective member
`I=P_m`; such an `I` exists because the partial bijection tau decomposes a
finite quiver into wall-to-wall chains and wall-free cycles.  The fixed
neighbor lemma (`2026-07-12-1854-...`, Lemma F) transports the 2-cycle:
`P_j <-> u` for every `j`.  In particular `I <-> u`.  The dual of Lemma C,
applied at the injective `I`, gives `length(I)>length(u)`.

Since `tau u=u`, the almost-split sequence ending at `u` is

```text
0 -> u -> E(u) -> u -> 0.
```

Both `P` and the distinct module `I` are indecomposable middle summands of
`E(u)` (they are predecessors of `u`); multiplicities are one.  Hence

```text
2 length(u) = length(E(u))
             >= length(P)+length(I)
             > 2 length(u),
```

a contradiction.  Thus `P` is injective.  The dual statement follows by
passing to the opposite algebra. ∎

**Consequences.**

1. No tau-fixed vertex has a neighbor in `P minus I` or in `I minus P`.
   Thus the fixed-wall correction in (E0) vanishes on each side
   separately; together with the level-2 wall-arrow identity, (E0) is
   proved again in the AR scope.
2. The wall-2-cycle exclusions invoked in the attempted T4 proof cannot
   occur at a strict wall.  The remaining T4 obstruction is the asymmetric
   three-cycle/end-order phenomenon exhibited by the codex synthetic
   certificate; proving that impossible (or balanced) for AR quivers still
   requires a further length/morphism argument.

## Proposed ledger changes

None without owner instruction.  If later recorded, add the theorem as an
AR-realizability strengthening of Lemma C and mark the wall-2-cycle part of
(E0)/T4 closed.
