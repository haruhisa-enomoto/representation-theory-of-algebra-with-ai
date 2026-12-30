# Folded carriers are pairwise disjoint

Date: 2026-08-25T22:28:50+09:00
Agent: codex
Status: proved/agent after the folded-support repair
Restored: 2026-08-26T00:00:42+09:00

## Audit correction and restoration

An earlier audit retained Sections 1--2 but retracted Section 3 because its
relative-arrow sentence had not justified retaining a proposed common
vertex.  The repaired argument below is different and shorter.  If a full
cycle segment factors through the other base, substitute that factorization
inside the cycle.  The new cycle path is properly interlaced with the old
one, so it is still the competing side of the same essential order-two fold.
Claim 34 applies directly to this new side and forbids the other carrier's
base loop at its nonbase vertex.  Thus the segment cannot factor, and the
affine-`Ã₅` residue is unconditional.  No invalid common-cut inference is
used.

## Proposition 134

Two distinct completed folded carriers in the ray category of a basic
finite-dimensional representation-finite algebra over an algebraically
closed field have disjoint vertex supports.

Here a completed folded carrier means, as a hypothesis, an oriented simple
cycle, a unique loop `ρ` at its base, no other arrows between its support
vertices, and cycle return `ρ²` with
`ρ³≠0` and `ρ⁴=0`.

The proof uses only the full-generator property of cycle segments and two
six-vertex separated graphs.  It does not use the BGRS disjointness theorem.

## 1. Preliminary reductions

If the base of one carrier were an interior vertex of another carrier, its
loop would be a loop at a nonbase support vertex of the second.  Claim 34
excludes this.  Thus an overlap of carriers with distinct bases can only be
an interior vertex of both.

We repeatedly use the following relative-arrow observation.  Let `a→b` be a
proper directed segment of a folded cycle.  Claim 34 says that its ray is the
full generator of `P(a,b)`.  In a corner obtained by retaining its endpoints
and one further vertex `c`, this generator is a relative quiver arrow unless
it factors through `c`.  If it did, replacing the segment by that
factorization inside the cycle return would be a proper path-fibre
replacement.  Hence any such factorization is visible directly in the
essential folded contour and may be tested by ray cancellation.

Corners inherit representation-finiteness by the induction argument in
Proposition 133.  Their radical-square-zero quotients therefore have Dynkin
separated graphs.

## 2. Two carriers cannot have the same base

Suppose two distinct carriers have the same base `x`.  Their base loops have
the same ray, because the corner radical has one generator.  Write their
cycle arrows as

```text
α₁,…,αₙ                 and                 β₁,…,βₘ,
```

starting at `x`.  Both returns represent `ρ²`.  Let `i` be the first place
where the cycles differ.  Their first `i-1` arrows agree, while `αᵢ` and
`βᵢ` have distinct endpoints, say `a` and `b`; parallel arrows have already
been excluded by representation-finiteness.

Consider the corner on `{x,a,b}`.  The prefix of the second cycle cannot
factor through `a`.  Otherwise, since both prefixes are full Hom generators,
ray cancellation along their common initial part would give

```text
βᵢ=αᵢξ
```

for a positive ray `ξ`, contradicting irreducibility of the distinct quiver
arrow `βᵢ`.  Thus there is a relative arrow `x→b`; symmetrically there is an
arrow `x→a`.

Suppose the return segment `b→x` were not a relative arrow.  Its only new
factorization in the three-object corner would pass through `a`.  Substitute
that factorization into the second cycle return and compare with the first
return `ρ²`.  Fullness of the two return segments cancels every endpoint
unit, and ray cancellation along the common initial part again yields
`βᵢ=αᵢξ`, the same contradiction.  Hence `b→x` is an arrow, and dually so is
`a→x`.

The relative quiver therefore contains

```text
                 a
                 ⇅
             ρ ↻ x
                 ⇅
                 b.                                      (134.1)
```

Its separated graph is affine `D̃₅`; in the vertex order used by the checker
its null root is

```text
(2,1,1,2,1,1).
```

This contradicts the Dynkin separated-graph condition.  Distinct carriers
cannot share a base.

## 3. Distinct bases cannot share an interior vertex

Let the bases be `x≠y`, with loops `ρ` and `σ`, and suppose that `z` is an
interior vertex of both cycles.  Cut the first cycle at `z`.  Its two proper
segments are the full generators

```text
s:x→z,                         t:z→x,
```

and `st=ρ²`.  The contour `(st,ρ²)` is the original essential fold after
replacing each segment inside its path-fibre component.

Neither `s` nor `t` can factor through `y`.  If one did, choose such a path
representative and substitute it in `st`.  The resulting closed path `u′`
is properly interlaced with the original cycle and still represents `ρ²`.
Consequently `(u′,R²)` is the same nondeep essential order-two fold at the
level of path-fibre components.  But `u′` passes through the nonbase vertex
`y`, which carries the second carrier's quiver loop `σ`.  Claim 34 forbids a
quiver loop at a nonbase vertex of the competing cycle.  This contradiction
shows that neither factorization exists.  Hence `s` and `t` are relative
arrows in the corner on `{x,z,y}`.

Apply the same argument to the second carrier.  The relative quiver contains

```text
             ρ ↻ x  ⇄  z  ⇄  y ↺ σ.                    (134.2)
```

The separated graph of `(134.2)` is the six-cycle `Ã₅`, with null root

```text
(1,1,1,1,1,1).
```

Again the radical-square-zero quotient is representation-infinite.  This
excludes the last possible overlap.

## Exact finite audit

The command

```text
uv run python \
  experiments/normalization-form-theory/three_point_base_loop_shapes.py
```

checks both separated Cartan matrices with exact rational LDL arithmetic.  It
asserts the two displayed positive null roots and verifies that deleting any
one vertex gives a positive-definite principal Cartan matrix.  Thus the
graphs are exactly affine `D̃₅` and `Ã₅`, not merely nonpositive numerical
approximations.

## Canonical implications

- Admit pairwise vertex-disjointness of all completed folded carriers.
- The local characteristic-two cubic marks therefore have disjoint supports;
  simultaneous local changes at distinct folded sites commute.
- Keep disjointness from ordinary nonfolded comparison circuits and the
  global collision-to-zero-boundary theorem open.
