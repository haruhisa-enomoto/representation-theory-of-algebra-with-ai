# Scalarized separated correction supports are forests

Date: 2026-08-25T15:34:29+09:00
Agent: codex

## Purpose

Proposition 84 places every separated correction matrix inside one
finite-type matrix problem. A one-dimensional residual parameter might still
have only two orbits if endpoint scalars act nontrivially, as happens for a
single off-diagonal correction line. This note computes the scalar action on
a connected support.

Tree coefficients normalize by vertex scalings. Every chord leaves one
cycle-holonomy invariant, and radical morphisms cannot alter its leading
coefficient. Since the ground field is infinite, a cycle would give
infinitely many fixed-size isomorphism classes. Thus a scalarized separated
support is necessarily a forest.

The argument needs no indecomposability calculation: finite spectroid plus
Krull–Schmidt already makes the number of fixed-size total objects finite.

## Top-scalarized separated blocks

Use the correction bimodule `C` of Proposition 84. Filter its source and
target aggregates by their categorical radicals. A **top-scalarized block**
means a block subproblem in which:

1. every chosen source and target coordinate is one-dimensional in an
   associated radical layer;
2. distinct vertices come from pairwise nonisomorphic indecomposable source
   or target objects;
3. every nonzero matrix entry is a scalar between its chosen source and
   target coordinate; and
4. all radical source and target morphisms act trivially on these leading
   coordinates.

Claims 23–25 supply the local lines, short radical chains, and finite matrix
problem needed for this reduction. For any subsystem in which those choices
have been made compatibly, Claim 24 identifies the remaining binary relations
with gain edges. Constructing that compatible scalarization for the actual
Ext correction table remains the interface stated below.

For a fixed zero/nonzero support, let `Γ` be the bipartite multigraph whose
vertices are the chosen source and target coordinates and whose edges are the
nonzero scalar matrix entries. Parallel edges are allowed.

### Proposition 85 — Separated forest theorem

If the correction matrix problem has finite type, every support-minimal
connected top-scalarized block has a forest as its support graph.

Equivalently, a separated scalarized block containing a graph cycle yields a
one-parameter family of pairwise nonisomorphic objects of fixed size.

#### Proof

Assume `Γ` is connected and contains a cycle. Choose a spanning tree `S` and
one chord `e₀` on a fundamental cycle. For each `λ∈k×`, form a correction
matrix `H_λ` with coefficient one on every tree edge, coefficient `λ` on
`e₀`, and fixed nonzero coefficients on any remaining edges. These are
objects of the same source and target multiplicities in `El(C)`.

Suppose `H_λ≅H_μ`. Pass the isomorphism equation to the associated top
layers. Because all vertices correspond to pairwise nonisomorphic
indecomposables, the semisimple parts of the source and target
automorphisms are vertex scalars

`x_v∈k×`.

Radical blocks vanish on the selected top coordinates. For an oriented edge
`e:t→h`, the leading coefficient therefore transforms by

`c_e↦x_h c_e x_t⁻¹`.                               `(85.1)`

The equations on the tree edges propagate every `x_v` from one root scalar.
Multiplying `(85.1)` around a closed walk cancels all vertex scalars. Hence
the cycle holonomy

`hol_C(H)=∏_{e∈C}c_e^{ε_e}`,  `ε_e∈{+1,−1}`,       `(85.2)`

is an isomorphism invariant. For the fundamental cycle of `e₀`, all tree
coefficients are one, so `(85.2)` determines `λ` up to the fixed orientation
convention. Thus `H_λ≅H_μ` forces `λ=μ`.

Parallel edges give the same argument with their coefficient ratio as the
two-edge holonomy. Therefore the objects `H_λ`, `λ∈k×`, are pairwise
nonisomorphic.

They all have one fixed source and target multiplicity vector. A category
with a finite spectroid has only finitely many isomorphism classes at fixed
size, because every object is a direct sum of finitely many indecomposable
types and their multiplicities are bounded by that size. This contradicts
Proposition 84. Hence `Γ` has no cycle. ∎

## Gain and fold interpretation

The proof includes arbitrary fixed edge gains. Switching vertex bases
normalizes all gains on a spanning tree, while the product around a chord is
the invariant `(85.2)`. A separated cycle cannot escape by a nontrivial
endpoint weight: its only possible endpoint action has already cancelled in
the holonomy.

Therefore, once the actual correction table has been scalarized:

- every separated tree clears successively;
- every separated cycle is forbidden by Proposition 85; and
- any finite two-orbit residue must involve a repeated semisimple block, not
  merely independent source and target scalings.

That last alternative is exactly absent from Proposition 85's hypotheses.
Claim 26 shows that one repeated-object line still clears. A primitive
survivor must therefore return through at least two coupled columns; Claim 27
computes the loop-square return once it has been recognized.

## Remaining interface

Proposition 85 proves the carrier-rigidity half of the nonfolded terminal
theorem. One step remains before it applies to the original Ext flag:

> choose the quotient action coordinates and the separated correction
> coordinates simultaneously so that every actual zero/collision correction
> is a top-scalarized binary block of the correction bimodule.

Claim 25 supplies finite type and rank-at-most-two coordinates on the
correction side, while Claims 2–3 supply the same bounds on the quotient
side. The unresolved problem is now a bounded two-flag basis-selection
theorem. No unbounded carrier or cycle analysis remains in the separated
case.

## Canonical implications

- Endpoint scalings act trivially on separated cycle holonomy.
- Every scalarized separated correction support is a forest.
- All separated tree corrections clear, and all separated cycles contradict
  finite constrainedness.
- A surviving finite two-orbit residue must use repeated source–target
  semisimple blocks and hence lies in the diagonal fold analysis.
