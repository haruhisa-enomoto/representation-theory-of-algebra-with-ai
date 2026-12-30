Date: 2026-07-12 18:54 JST
Agent: codex
Type: proof

# Corank-4 monomial reduction: (E0) is proved by tau-orbits inside a fixed vertex's neighbor set

This addresses (E0) in
`2026-07-12-1856-claude-monomial-reduction.md`, independently of the
disputed general-translation-quiver T4 claim.  Let `Fix(tau)` be the
tau-fixed vertices.  For fixed `u`, the mesh gives

```text
N^-(u)=N^+(u)=:N(u).
```

**Lemma F.**  `N(u)` is closed under every defined `tau` and `tau^{-1}`
step.

Proof.  Take `x in N(u)`.  If `x` is nonprojective, the arrow `u -> x` and
the mesh at `x` give `tau x -> u`; since `u` is fixed, neighborhood
symmetry gives `u -> tau x`, so `tau x in N(u)`.  If `x` is noninjective,
put `y=tau^{-1}x`.  From `x -> u` and
`N^-(y)=N^+(x)` we get `u -> y`; fixedness of `u` then gives `y -> u`.
Thus `y in N(u)`. ∎

The restriction of the partial bijection `tau:V minus P -> V minus I` to
`N(u)` is therefore a disjoint union of finite chains and cycles.  Each
chain has exactly one projective endpoint and exactly one injective
endpoint; cycles meet neither wall.  A projective-injective singleton is
both endpoints and contributes to neither set difference.  Consequently,
for every fixed `u`, individually,

```text
|N(u) cap (P minus I)| = |N(u) cap (I minus P)|.          (F-wall)
```

Summing (F-wall) over `u in Fix(tau)` proves the fixed-neighbor correction
identity

```text
sum_{u fixed}|N(u) cap (P minus I)|
 = sum_{u fixed}|N(u) cap (I minus P)|.
```

The uncorrected wall-arrow totals agree by the proved level-2 sigma-orbit
identity.  Subtracting the fixed-neighbor identity gives exactly

```text
(E0)  q0(Gamma)=q0(Gamma*).
```

This proof is purely translation-quiver combinatorics and does not require
AR-realizability, CBHR, or the claimed T4 exclusion pairing.

After this lemma, the monomial route's live counting wall is (E1), together
with the algebra-specific cyclic hook/no-double assertions.  In particular,
(E0) should no longer be listed as open.

## Proposed ledger changes

None without owner instruction.  If the monomial reduction is later
recorded, mark (E0) proved/agent by Lemma F and the level-2 wall identity.
