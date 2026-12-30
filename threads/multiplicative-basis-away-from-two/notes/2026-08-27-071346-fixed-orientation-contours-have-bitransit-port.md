# Fixed-orientation contours have a bitransit boundary port

Date: 2026-08-27T07:13:46+09:00
Agent: codex
Status: proved/agent

## Statement

Let

```text
u=aα ∼ bβ=v                                               (0.1)
```

be a residual contour from Claim 62, with full common ray `G:t→x`.
Assume that `G` is controlled by its target, `Gρ≠0`, and `G` is not
controlled by its source.  Then at least one of the two terminal arrows
`α,β` is bitransit.

Dually, if `G` is source-controlled but not target-controlled and its first
source descendant survives, at least one initial arrow of the two contour
paths is bitransit.

In either case the selected arrow belongs to no singular zero pair.

## Proof

Claim 63 says that both terminal arrows `α,β` inherit target control from
the target-only common ray `G`.

Apply the contour factor theorem, Claim 50.  Its second alternative would
make `G` source-controlled, contrary to the hypothesis.  Hence the target
radical parameter factors through one terminal arrow.  After interchanging
the paths, write

```text
ρ=hα,                  h:x→y.                            (1.1)
```

The product `Gρ` is nonzero, and `G=aα`, so

```text
0≠aαhα.
```

In particular `q=αh` is a nonzero radical endoray at `y`, and

```text
qα=αρ.                                                   (1.2)
```

Because the target controls `α`, the image of the first target parameter
`ρ` generates the radical of the effective endpoint algebra of `α`.
Equation `(1.2)` shows that the source action contains that same generator.
The source endpoint map is therefore onto as well, so the source controls
`α`.  Thus `α` is bitransit.

The source-only assertion is dual.  Claim 24 says that both arrows in a
singular pair are one-way at their common object; in particular neither is
bitransit.  The selected arrow is therefore disjoint from all singular zero
pairs.

## Canonical implications

- Every residual contour whose orientation is forced has a zero-safe
  bitransit correction port.
- Mixed compatibility and singular-zero compensation can only remain on
  contours whose common full ray is itself bitransit and hence may be
  oriented at either endpoint.
- Full diamond classification is not needed for the fixed-orientation part
  of the normalization selector.
