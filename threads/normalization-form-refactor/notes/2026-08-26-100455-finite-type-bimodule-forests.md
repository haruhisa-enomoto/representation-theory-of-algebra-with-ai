# Finite-type correction bimodules have forest graded support

Date: 2026-08-26T10:04:55+09:00
Agent: codex
Status: proved/agent

## Purpose

The ordinary carrier problem may be easier than a contour-by-contour
classification suggests.  If all distinct-port corrections are realized in
one finite-type bimodule, its two-sided radical layers have forest support.
Every ordinary gain system on that support is therefore solved by tree
propagation.  The filtered elimination theorem then absorbs all higher-order
feedback.

This note proves the abstract finite-type theorem from scratch.  It does not
assert the still-open realization of the actual normalization complex inside
this bimodule; that interface is isolated in Section 4.

## 1. Setup

Let `k` be an algebraically closed field.  Let `𝒜` and `𝒴` be finite
Krull--Schmidt `k`-categories such that the residue division algebra of every
indecomposable object is `k`.  Let `C` be a finite-dimensional
`𝒴`--`𝒜` bimodule.  Its category of elements has objects

```text
(X,Y,h),                 h∈C(X,Y),
```

allowing finite direct sums and hence block matrices.  A morphism is a pair
of endpoint morphisms satisfying the usual intertwining equation.

Assume that `El(C)` has only finitely many indecomposable isomorphism classes.
Define the two-sided radical filtration

```text
F⁰C=C,
Fⁿ⁺¹C=(rad 𝒴)FⁿC+FⁿC(rad 𝒜),
Lₙ=FⁿC/Fⁿ⁺¹C.                                      (1.1)
```

Both category radicals are nilpotent, so this filtration is finite.  They act
trivially on every `Lₙ`.

## 2. Thinness

### Lemma 1

For every subbimodule `D⊆C`, finite type of `El(C)` implies finite type of
`El(C/D)`.

#### Proof

Choose a linear lift in `C` of each matrix entry over `C/D`.  If an
indecomposable quotient object had a decomposable chosen lift, projecting the
decomposition would decompose the quotient object.  No nonzero summand can
vanish under projection: the projection changes the bimodule entry but leaves
both endpoint objects and their multiplicity spaces unchanged.  Thus every
indecomposable quotient object has an indecomposable lift.  An isomorphism of
chosen lifts projects to an isomorphism, so distinct quotient isomorphism
classes have distinct lift classes.  There are only finitely many. ∎

### Proposition 2

For every `n` and every pair of indecomposables `X∈𝒜`, `Y∈𝒴`,

```text
dimₖ Lₙ(X,Y)≤1.                                      (2.1)
```

#### Proof

View `Lₙ` as a subbimodule of `C/Fⁿ⁺¹C`.  Its element category is a full
subproblem, so Lemma 1 makes it finite type.

Fix `X,Y`.  Nonzero vectors `h∈Lₙ(X,Y)` are classified, at these fixed
endpoints, by their projective lines.  Indeed, radical endpoint endomorphisms
annihilate `Lₙ`, while the two residue scalars act by

```text
h↦μhλ⁻¹.                                             (2.2)
```

The object `(X,Y,h)` is indecomposable: the residue of its endomorphism ring
consists of pairs `(λ,μ)` satisfying `μh=hλ`, hence `λ=μ`; the remaining
endomorphisms form a nilpotent ideal.  Its endomorphism ring is therefore
local.

If `dim Lₙ(X,Y)≥2`, the projective space of its lines is infinite and gives
infinitely many pairwise nonisomorphic indecomposable objects.  This
contradicts finite type and proves (2.1). ∎

## 3. The forest theorem

Let `Γₙ` be the bipartite graph whose vertices are the indecomposable objects
of `𝒜` and `𝒴`, with one edge `X--Y` when `Lₙ(X,Y)≠0`.  Proposition 2 makes
this a graph rather than a multigraph.

### Proposition 3

Every `Γₙ` is a forest.

#### Proof

Suppose a `Γₙ` contains a cycle.  Take one copy of every vertex of that cycle
and choose a nonzero generator on each edge line.  For `λ∈k×`, let `H_λ` be
the element having coefficient one on every cycle edge except one, where its
coefficient is `λ`.

An endomorphism of `H_λ`, modulo the nilpotent endpoint radicals, is a scalar
at every cycle vertex.  The nonzero edge equations force the two scalars at
the ends of each edge to agree.  Connectivity forces one common scalar on the
whole cycle.  Hence `End(H_λ)` is a scalar local algebra modulo a nilpotent
ideal, so `H_λ` is indecomposable.

Under an isomorphism, an edge coefficient changes by the target vertex scalar
times the inverse source vertex scalar.  Number the edges cyclically.  The
alternating product

```text
(c₁c₃⋯c₂ₘ₋₁)/(c₂c₄⋯c₂ₘ)                            (3.1)
```

cancels every vertex scalar and is therefore an isomorphism invariant.  It is
`λ` or `λ⁻¹` for `H_λ`, according to the distinguished edge parity.  The
objects `H_λ` are pairwise nonisomorphic.  Since every algebraically closed
field is infinite, this contradicts finite type.  Thus no cycle exists. ∎

### Corollary 4

Let a degree-`n` ordinary correction system be a gain-incidence subgraph of
`Γₙ`: its variables are some vertices, its defect coordinates are some edges,
and an edge equation has nonzero leading form

```text
x_h−g_e x_t,                 g_e∈k×.                 (3.2)
```

Then its leading correction map is surjective.  Moreover its variables can be
ordered so that each nonroot vertex gives a unit pivot and affects only its
own or later defect coordinates.

#### Proof

Every component is a tree by Proposition 3.  Choose a root and solve (3.2)
recursively away from it; equivalently, eliminate leaves toward the root.
Each step has coefficient `1` or `g_e`, hence a unit.  Ordering the edges by
this elimination order gives the triangular statement. ∎

Together with Claim 2, Corollary 4 clears the complete filtered nonlinear
system whenever higher substitutions strictly raise the radical degree.

## 4. Exact remaining interface

The abstract theorem replaces all ordinary bridge and diamond interaction
analysis if the following **separated realization lemma** is proved:

> At every radical correction degree, the distinct-port part of the
> zero-preserving normalization complex is a gain-incidence subgraph of the
> graded support of one finite-type correction bimodule, and changing a
> degree-`n` representative produces only degree `>n` terms outside its
> displayed edge equations.

This is a functorial statement, not a carrier classification.  It asks that
the actual contour-defect and singular-zero rows be represented by the graph
lift of the constrained extension flag using the same quotient action basis.
Once established, Propositions 2--3 and Claim 2 remove all separated
ordinary carriers simultaneously.  The complementary repeated-object locus
is then the only place where the graph-realization kernel need not be
nilpotent; it must be analyzed as a corner-power block.

## Canonical implications

- Ordinary same-degree correction support is automatically a forest whenever
  the separated realization lemma is available.
- Cross-degree terms require no additional compatibility classification;
  radical-degree triangularity and Claim 2 suffice.
- The carrier campaign splits cleanly into one functorial separated
  realization lemma and one repeated-corner classification.
