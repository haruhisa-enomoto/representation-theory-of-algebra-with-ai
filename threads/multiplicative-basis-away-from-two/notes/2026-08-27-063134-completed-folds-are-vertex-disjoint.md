# Completed folds are vertex-disjoint

Date: 2026-08-27T06:31:34+09:00
Agent: codex
Status: proved/agent

## Statement

In the mild minimal-counterexample setting, two completed order-two folds
cannot have the same base, and folds with different bases have disjoint
cycle supports.  Thus completed fold supports are pairwise vertex-disjoint.

The same-base case is one separated hereditary `D̃₅` occurrence.  The
different-base case is one directly protected six-ray occurrence in the
zero-detecting algebra.  No overlap census is used.

## 1. Every path in the competing interlacing class is noiseless

We first make explicit a consequence of Claim 55.  Let `u` be the simple
cycle side of a completed fold `ρ²∼u`, and let `u'` be any stable path
interlaced with `u`.  Then `u'` is simple.  Otherwise Claim 55 migrates
`u'` to the endpoint power `ρ²`, and transitivity would interlace `u` with
the other fold side.  The proper-segment argument of Claim 55 applies
verbatim to `u'`: every proper segment is full, and no nonbase vertex of
`u'` has a quiver loop.

We use this strengthened form whenever a neighboring factorization replaces
one segment of a fold cycle.

## 2. Two folds cannot have one base

Suppose two distinct fold contour classes have the same base `x` and base
loop `ρ`.  Cut their simple cycles at nonbase vertices:

```text
u₁=a₁b₁,                 u₂=a₂b₂,                 uᵢ=ρ². (2.1)
```

All four segments are full Hom generators.  Pass to the standard
representation-finite quotient `P/⟨ρ²⟩`.  The five rays

```text
ρ,                 a₁,b₁,                 a₂,b₂
```

survive by Claim 48.  As a radical-square-zero source--sink occurrence,
their separated graph has the two occurrence copies of `x` joined by `ρ`,
with two leaves at each copy.  Give both central vertices dimension `2` and
the four leaves dimension `1`; then

```text
q(d)=2·2²+4·1²−(2·2+4·2·1)=12−12=0.                  (2.2)
```

The occurrence is protected.  A loop ray cannot factor through an
off-diagonal segment because `ρ` is an ordinary-quiver arrow, while a full
segment cannot be a positive endpoint multiple of `ρ`.  If, say, `a₁`
factors through `a₂`, substitute that factorization in `(2.1)` and cancel
the common prefix `a₂`; the two cycle paths become interlaced.  The same
argument handles the reverse source factorization and the two target
factorizations of `b₁,b₂`.  Since the two contour classes were assumed
distinct, none occurs.

Claim 38 gives the Hom retraction, and Claims 12 and 4 contradict finite
type via `(2.2)`.  Hence at most one fold contour class has a given base.

## 3. Different bases cannot share a cycle vertex

Let folds based at distinct objects `x,x'` have loops `ρ,σ` and suppose
their cycles share a vertex `y`.  Neither base can be a nonbase vertex of
the other cycle, by Claim 55; hence `y` is nonbase for both.  Cut

```text
u=ab,          a:x→y,   b:y→x,
u'=cd,         c:x'→y,  d:y→x'.                         (3.1)
```

The six rays

```text
ρ,a,c,σ,d,b
```

form the source--sink hexagon

```text
x⁺—x⁻—y⁺—x'⁻—x'⁺—y⁻—x⁺.                              (3.2)
```

We verify the neighboring nonfactorizations.  At the four
loop--segment corners, fullness excludes a segment as a positive loop
multiple, and irreducibility excludes a loop as a factor through the
segment.

At the common target `y`, suppose for example that `a` factors through
`c`.  Replacing `a` by that path inside the nonidentity suffix `b` gives a
path interlaced with `u` which passes through the other base `x'`.  Section
1 says this path is simple and has no loop at a nonbase vertex, contradicting
the loop `σ` at `x'`.  The reverse factorization is symmetric.  The same
argument at the common source `y` excludes factorizations between `b,d`.

The occurrence is protected in the stronger algebra-level sense.  The loops
`ρ,σ` are ordinary-quiver arrows, so a forbidden radical composite cannot
endpoint-generate their first radical layers.  The four segments are full
Hom generators, so every nonidentity endpoint insertion lies strictly below
them.  Claim 37 therefore gives a natural Hom retraction onto the
radical-square-zero hexagon.  Its explicit monodromy family (Claim 3) and
Hom transfer contradict finite type.  Distinct fold cycles have no common
vertex, and Section 2 already excludes a common base.

## Canonical implications

- Completed fold loop changes have pairwise disjoint arrow and vertex
  supports, so they commute.
- A correction network can meet a completed fold only through external
  bridge or contour incidence at its base; it cannot run through the cycle
  interior or through a second fold on that support.
