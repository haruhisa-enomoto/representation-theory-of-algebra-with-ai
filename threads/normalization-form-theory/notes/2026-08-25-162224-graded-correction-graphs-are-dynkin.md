# Graded correction graphs are Dynkin

Date: 2026-08-25T16:22:24+09:00
Agent: codex

## Purpose

Proposition 88 showed directly that the intrinsic incidence graph of every
graded separated correction layer is a forest. The complete matrix problem at
one layer is even simpler: after quotienting nilpotent source and target maps,
it is exactly the representation category of that bipartite graph. Gabriel's
theorem therefore upgrades “forest” to “Dynkin”.

This matters for the filtered lifting theorem. Same-grade branching has
valency at most three and only the `A`, `D`, and `E` local shapes occur. Long
arms may remain, but they have no new local types and can be handled by
propagation rather than case enumeration.

## Independent source

The load-bearing external statement is the primary Bernstein–Gelfand–
Ponomarev proof of Gabriel's theorem:

I. N. Bernstein, I. M. Gel'fand, and V. A. Ponomarev, *Coxeter Functors and
Gabriel's Theorem*, Russian Math. Surveys 28:2 (1973), 17–32.

The Benson original was prepared without modifying it. The page-delimited
derivative is
`references/derived/text/bernstein-gelfand-ponomarev-coxeter-gabriel.txt`.
Theorem 3.1 is stated on derivative page 12, corresponding to published page
28, and its proof occupies published pages 28–30. It says that a finite graph
representation problem has finitely many indecomposable isoclasses only if
the graph is `Aₙ`, `Dₙ`, `E₆`, `E₇`, or `E₈`, and proves the converse and
positive-root classification. This theorem is independent of BGRS.

## Semisimple reduction of one correction layer

Use the setup of claim 8. Thus `C` is the separated correction bimodule,

`F⁰C=C`,

`Fⁿ⁺¹C=(rad 𝒴)FⁿC+FⁿC(rad 𝒜)`,

and `Lₙ=FⁿC/Fⁿ⁺¹C`.

For indecomposable `X∈𝒜` and `Y∈𝒴`, claim 8 gives

`dimₖLₙ(X,Y)≤1`.

Let `Γₙ` be the bipartite graph with source vertices `ind 𝒜`, target vertices
`ind 𝒴`, and one edge `X—Y` when `Lₙ(X,Y)≠0`. Orient every edge from the
source side to the target side.

### Proposition 89 — Dynkin graded-correction theorem

Every connected component of `Γₙ` is one of

`A_m`, `D_m`, `E₆`, `E₇`, `E₈`.

More precisely, the residue functor from the element category `El(Lₙ)` to the
ordinary representation category `repₖ Γₙ` is full and dense and has a
nilpotent ideal as kernel. Hence it preserves and reflects isomorphism and
indecomposability.

**Status:** `proved/agent`, using the independently audited Gabriel theorem.

### Proof

Write objects of `𝒜` and `𝒴` as sums of chosen indecomposables. An element of
`Lₙ` is then a block matrix. Because every nonzero endpoint component is a
line, choosing one generator for each edge of `Γₙ` identifies that block
matrix with the matrices of a representation of the oriented graph `Γₙ`:
the multiplicity spaces at source and target indecomposables are the vertex
spaces, and the scalar blocks are the arrow maps.

A morphism in `El(Lₙ)` is a pair of source and target object morphisms
satisfying the usual matrix-intertwining equation. Passing every diagonal
endomorphism block to its residue matrix over `k` and discarding all
off-diagonal and diagonal-radical blocks gives a morphism of graph
representations. Radical morphisms act trivially on `Lₙ` by definition of the
two-sided filtration, so the intertwining equation descends exactly.

Conversely, every morphism of graph representations lifts by using its vertex
matrices as matrices of scalar identity morphisms at the corresponding
indecomposable objects. Thus the residue functor is full. It is dense because
every graph representation supplies an element matrix after the edge
generators have been chosen.

The kernel consists entirely of matrices of radical source and target
morphisms. The radicals of the finite aggregates are nilpotent, so this kernel
is a nilpotent ideal. Consequently an idempotent, isomorphism, or local
endomorphism ring is detected after residue; in particular the functor
preserves and reflects indecomposability and isomorphism classes.

The element category `El(Lₙ)` has finite type: it is the full invariant
subproblem inside the finite-type quotient `El(C/Fⁿ⁺¹C)`. Density and the
nilpotent kernel therefore imply that `repₖ Γₙ` has only finitely many
indecomposable isoclasses. Gabriel's theorem now gives the displayed Dynkin
list component by component. ∎

## Structural consequences

1. Every same-grade endpoint graph is a tree of maximum valency three.
2. A branching vertex has only three arms. Four independent incident arms
   would already contain the classical four-subspace cross-ratio problem.
3. All connected one-dimensional coefficients on a graded support normalize
   along the tree; no cycle holonomy exists.
4. Any unbounded combinatorics left for a computer-assisted classification is
   propagation along `A`- or `D`-type arms. Local branching data are bounded;
   a finite checker need not enumerate arbitrary-valency stars.

This does not yet clear deeper corrections between different grades. Those
corrections form an extension of Dynkin matrix problems, and their gauge
complex may identify vertices belonging to different grades. The next human
step is to prove that every primitive cross-grade return either contracts
along the Dynkin arms to a free signed cycle, which finite constrainedness
forbids, or to the repeated loop-square return.

## Canonical implications

- Claim 8 strengthens from a thin forest grading to a thin Dynkin grading.
- The local branching part of the filtered compatibility theorem is bounded
  without importing any BGRS contour classification.
- Exact computation, if used next, should enumerate only cross-grade
  identifications at vertices of valency at most three; arbitrary arm length
  is a propagation issue and must be reduced mathematically rather than capped.
