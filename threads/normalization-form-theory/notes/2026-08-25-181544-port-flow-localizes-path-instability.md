# Endpoint-port flow localizes path instability

Date: 2026-08-25T18:15:44+09:00

Agent: codex

## Purpose

Claim 21 replaces transit and cotransit by one-endpoint control of a cyclic
morphism bimodule.  This note applies that fact along a path.  Unit changes
flow along controlling orientations and can stop only at inward-facing
sinks.  A path which admits a sink-free orientation therefore has
representative-independent zero/nonzero status and ray, and
every minimal unavoidable port conflict becomes one binary middle-unit
problem after a chain of bitransit morphisms is contracted.

This is a localization theorem, not yet the bicycle theorem.  An unavoidable
port sink is necessary for instability but need not itself produce a nonzero
defect.

## Control orientations

Consider a composable sequence of nonzero morphism-ray generators

```text
x₀ --α₁→ x₁ --α₂→ ⋯ --αₙ→ xₙ.                    (112.1)
```

For each `α_i`, claim 21 gives at least one controlling endpoint.

- If the target `x_i` controls, allow the **forward** orientation
  `x_{i-1}→x_i`.
- If the source `x_{i-1}` controls, allow the **backward** orientation
  `x_i→x_{i-1}`.
- A bitransit morphism allows both orientations.

Once one allowed orientation is selected on every edge, an internal vertex
`x_i` is a **sink** when both adjacent control arrows point toward it.  In the
forward/backward word this is precisely the adjacent pattern `FB`.

### Proposition 112 (unit-flow normal form)

Fix a control orientation of `(112.1)`.  Replace each `α_i` by an arbitrary
generator of the same endpoint bimodule.  In the total product, all resulting
unit changes can be transported along the control arrows and combined so that
only the following remain:

1. invertible endpoint factors at `x₀` and `xₙ`; and
2. one invertible middle factor at each internal sink.

In particular, if the chosen orientation has no internal sink, every product
of alternative ray generators is obtained from the original product by
invertible endpoint multiplication.  Its zero/nonzero status and its ray are
independent of all representative choices.

#### Proof

Orient an edge toward a controlling endpoint.  By claim 21, a new generator
on that edge is the old generator multiplied by a unit at the head of the
control arrow.

Suppose such a unit lies at an internal vertex from which an adjacent control
arrow points outward.  The corresponding transit or cotransit equality moves
the unit across that adjacent morphism to the next vertex.  The transported
factor is again a unit: multiplication by the original unit takes a generator
of the cyclic morphism bimodule to another generator, so its image in the
effective truncated-polynomial endpoint algebra has nonzero constant term.

Repeat this move in the direction of the arrows.  The path is finite, so each
factor reaches a boundary vertex or a sink.  Factors which meet at one vertex
multiply inside its commutative truncated-polynomial corner.  This gives the
announced normal form.  With no sink, only invertible endpoint factors remain,
and those preserve both vanishing and the generated ray.  ∎

### Corollary 113 (the exact combinatorics of an unavoidable sink)

A sink-free control orientation exists if and only if no forward-only edge
occurs before a backward-only edge.  Every interval minimal with respect to
failure of this condition has the word

```text
F  D  D  ⋯  D  B,                                  (113.1)
```

where `F` is forward-only, `B` is backward-only, and every intervening edge
`D` is bitransit.

#### Proof

A control word has no sink exactly when it avoids the adjacent pattern `FB`.
Such a word is necessarily of the form

```text
B⋯B F⋯F.
```

The flexible edges can be assigned this form precisely when every forced
backward edge precedes every forced forward edge, equivalently when no forced
forward edge precedes a forced backward edge.  In a minimal interval violating
this order, the first edge is forward-only, the last is backward-only, and an
intermediate forced edge would give a smaller violating interval.  All
intermediate edges are therefore bitransit.  ∎

### Proposition 114 (minimal port conflict is binary)

For a minimal interval `(113.1)`, choose any vertex between its two forced
edges (their common vertex when they are adjacent) and orient the flexible
edges toward it.  Unit-flow then
combines every internal representative change into one unit `u` at that
vertex.  After grouping the morphisms on its two sides, the complete local
dependence has the form

```text
μ u ν.                                              (114.1)
```

Thus the first unavoidable representative-choice problem is binary.  The
intervening bitransit chain contributes transport, not an additional defect
coordinate.

#### Proof

Orient the bitransit edges on the left of the chosen vertex forward and those
on the right backward.  There is one sink at the chosen vertex and no other
sink in the interval.  Proposition 112 moves all internal units to that sink,
where they multiply to one unit `u`.  Associativity groups the fixed products
on the two sides as `μ` and `ν`, giving `(114.1)`.  ∎

## Relation to the primitive core

Claims 17 and 18 had already shown homologically that outer ancestry and
different binary cuts carry no primitive coordinate.  Proposition 114 gives
the complementary generator-level explanation: a chain of bitransit
morphisms merely transports one endpoint unit to the chosen binary cut.

Consequently the next classifier can begin with

```text
μ u ν
```

at one primitive relation class.  What remains is to determine when the same
coefficient of `u` is forced to reappear at another input port.  An ordinary
untied return is excluded by the finite-type matrix problem; a genuine tied
return must still be identified with the power/bicycle fold.

## Canonical implications

- Admit sink-free control orientation as an exact sufficient criterion for
  representative-independent vanishing and ray; if one product is nonzero,
  the path is stable.
- Contract every minimal port conflict through its bitransit chain to one
  binary middle-unit problem.
- Do not treat an unavoidable sink as sufficient for singularity; the
  remaining relation functional decides whether the binary port actually
  carries a defect.
