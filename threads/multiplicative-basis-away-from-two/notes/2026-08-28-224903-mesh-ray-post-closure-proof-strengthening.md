# Post-closure strengthening of the mesh--ray proof

Date: 2026-08-28T22:49:03+09:00
Agent: codex
Status: proved/agent; completion audit repair

## Reason for the repair

The first completion record had the correct three-part proof route, but two
arguments were compressed too far to certify the campaign's self-contained
standard:

1. the projective-boundary depth extension used to show that graded
   representables indexed by injective modules are injective; and
2. fullness and density in the kernel form of finite Auslander
   reconstruction.

The statements were consistent with the local primary sources, but a
literature match is not enough under the campaign contract.  The current
proof notes now contain the missing exact arguments.

## Repair 1: the boundary radical layers

[The finite radical-layer proof](2026-08-28-221839-finite-radical-layers-and-graded-mesh.md)
now constructs the ladder explicitly from a split-monic part of a factor
through a minimal right almost split map.  It also proves monicity of every
successive essential ladder map directly from the almost split matrix.

More importantly, Lemma 1.2 records the precise arrow-reversed layer
sequence.  For

```text
0→rad P --α→ P --π→ top P→0
```

and `δ=depth(π)`, it proves middle exactness of

```text
Jⁿ⁻δ(top P,T)/Jⁿ⁻δ⁺¹(top P,T)
 → Jⁿ(P,T)/Jⁿ⁺¹(P,T)
 → Jⁿ⁺¹(rad P,T)/Jⁿ⁺²(rad P,T).
```

The proof is the same finite matrix-cancellation induction as the main
ladder, with arrows reversed.  This formula gives the depth-raising correction
for an extension `P→I` and proves the required surjectivity
`gr Hom(P,I)→gr Hom(rad P,I)`.  Igusa--Todorov Corollary 4.5 is now only a
regression check for the displayed formula.

## Repair 2: finite Auslander reconstruction

[The realization proof](2026-08-28-222505-finite-auslander-realization-of-graded-category.md)
now writes the projective presentations obtained from kernels
`0→X→Q₀→Q₁` explicitly.  It proves:

- density by turning an arbitrary projective presentation over `End(Q)` into
  a map `Q₀→Q₁` and taking its kernel;
- fullness by lifting a module map to a chain map, applying Yoneda, and
  restricting the reversed square to kernels; and
- faithfulness because every projective embeds into a sum of
  projective-injectives when dominant dimension is at least two.

Thus the realization theorem is no longer summarized by the phrase “the
usual Auslander correspondence.”

## Verdict

The repairs do not alter the theorem or its hypotheses.  They strengthen the
evidence supporting Claim 11 and remove the two remaining places where a
skeptical reader could reasonably regard a specialized result as implicit.

## Canonical implications

- Claim 11 remains `proved/agent`.
- The mesh--ray campaign satisfies its self-contained proof requirement after
  this completion-audit repair.
