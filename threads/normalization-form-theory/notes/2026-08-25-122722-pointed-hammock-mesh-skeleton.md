# The mesh skeleton of the pointed radical hammock

Date: 2026-08-25T12:27:22+09:00
Agent: codex

## Purpose

The finite functor `K_ξ` is not an arbitrary action problem. Its dimension
function on the Auslander–Reiten quiver is controlled by the two modules in
the pointed radical extension. This gives a compact combinatorial skeleton for
the remaining normal-form analysis.

## A two-term presentation

Retain the exact sequence from Claim 42,

`0→t→E_ξ→^pΩ→0`,

where `Ω=Ω¹_B(s)`. Applying `Hom_B(-,X)` gives

`Hom_B(Ω,X)→^{p*}Hom_B(E_ξ,X)→Hom_B(t,X)`.

By Claim 42 the image of the last map is `K_ξ(X)`. Therefore there is a
projective presentation in the category of finitely presented covariant
functors:

`Hom_B(Ω,-) → Hom_B(E_ξ,-) → K_ξ → 0`.

Equivalently, `K_ξ` is the covariant defect of the short right exact sequence

`E_ξ→^pΩ→0`.

### Proposition 45

Let `h(X)=dim_k K_ξ(X)` on the Auslander–Reiten quiver of `B`.

1. Every isolated source of `h` is an indecomposable summand of `E_ξ`.
2. Every isolated noninjective sink `A` would have `τ⁻¹A` as a summand of the
   zero third term, so no such sink exists; isolated sinks are injective.
3. Every isolated tangent whose mesh ends at a nonzero module `C` has `C` as
   an indecomposable summand of `Ω`, unless the starting vertex of that mesh is
   injective.
4. On every mesh ending at a module which is not a summand of `E_ξ⊕Ω`, the
   function is additive:

   `h(τC)+h(C)=Σ_{Y→C}h(Y)`.

For a representation-finite socle extension, all values of this function are
in `{0,1,2,3}` by Claim 41.

**Status:** `proved/literature` for the mesh assertions and `proved/agent` for
their specialization to `K_ξ`.

**Source:** Markus Schmidmeier, *Hammocks to Visualize the Support of Finitely
Presented Functors*, arXiv:2111.06525v3. The functor presentation convention
is at source lines 448–457. The hammock theorem is at lines 554–572. Apply it
to `X=E_ξ`, `Y=Ω`, and `Z=0`.

## Why this helps

Once the indecomposable summands of `E_ξ` and `Ω` are marked, the integer
function `h` propagates through every other mesh by one additive recurrence.
The proven value bound `{0,1,2,3}` supplies immediate exclusions: any proposed
source/tangent pattern whose recurrence forces a negative value or a value at
least four cannot arise from a representation-finite socle extension.

This produces a suitable human/computer division of labor:

1. the human proof reduces the relation-functional problem to pointed modules
   `t↪E_ξ` and proves the mesh recurrence and the bound;
2. an exact program may enumerate the finitely many integral hammock patterns
   on a fixed finite Auslander–Reiten quiver; and
3. the human proof must still show how each surviving pattern constrains the
   actual embedding `t↪E_ξ` and hence the scalar Ext² class.

The last qualification is essential. The hammock function records dimensions,
not the prime/double action maps or their parameters. Two nonisomorphic
pointings can have the same function `h`. Proposition 45 is therefore a finite
skeleton, not yet the pointed basis-lifting theorem of Claim 44.

## Canonical implications

- The remaining local census can be organized by sources, tangents, and
  additive mesh propagation rather than arbitrary contour diagrams.
- Any computational enumeration has a proved finite state set `{0,1,2,3}` at
  each vertex and must retain the marked summands of `E_ξ` and `Ω`.
- After the dimension skeleton is fixed, only the rank-two action maps and the
  pointing scalar data remain to be normalized.
