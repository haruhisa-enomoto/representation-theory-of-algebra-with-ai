# Ramified bridges collapse to order-two folds

Date: 2026-08-25T20:43:48+09:00
Agent: codex
Status: proved/agent

## Result

Let `P` be the ray category of a basic finite-dimensional
representation-finite algebra over an algebraically closed field. Let
`{v,w}` be a nondeep essential contour in the primitive bridge form of claim
30

```text
v = ρ^q g,                 w = g σ,                  (129.1)
```

up to proper interlacement and reversal. Here `g:x→y` represents the full
Hom generator and `q>1` is the ramification exponent.

Then `(129.1)` is not genuinely a two-object bridge. Necessarily `x=y`, the
path `g` is the identity path, and the contour is a one-object power
contour. Its power is exactly two. Thus, modulo proper interlacement, its
sides have the form

```text
ρ²                 and                 u,             (129.2)
```

where `u` is a second loop path representing the ray of `ρ²`.

Consequently every genuine two-object bridge is unramified: its exponent is
one and its full Hom generator is bitransit. The only escape from
exponent-one transport is already the order-two folded contour core.

This does not yet prove the penny-farthing cross-relations, disjointness, or
the global characteristic-two form theorem.

## The one affine test

We use only the following elementary cleaving test. Take an acyclic
orientation of the affine tree `D̃₅`, with central edge `τ` and two outer
arms at each end. Map `τ` to a radical corner generator `ρ`; map the two
arms at either repeated occurrence of that corner to `ρ` and to a boundary
arrow `β`. Assume the two composites `ρ²` and `ρβ` in the appropriate
orientation are nonzero.

The equivalent source/sink criterion for a cleaving functor has a very
small failure table. At one central occurrence its two displayed arms are
`ρ` and `β`; at the other they are followed by the central `ρ`. Hence a
failure is, up to reversal, one of

```text
β = ρη,       ρ = βη,       ρ² = βη,       ρβ = βη.   (129.3)
```

There are no further terminal paths in the affine source. The first equality
is impossible when `β` is a quiver arrow distinct from `ρ`. Thus either one
of the last three boundary factorizations occurs, or the affine diagram is
cleaving.

For completeness, the representation-infinite source is not a
classification input. Put `k²` at its two central vertices, `k` at its four
leaves, the identity on the central edge, and the four incident lines

```text
(1,0), (0,1), (1,1), (1,t).
```

Every endomorphism is scalar, and an isomorphism between parameters forces
the parameters to agree. A cleaving realization therefore contradicts
representation-finiteness. Other acyclic orientations follow by the
elementary sink/source reflection equivalences.

This affine family and its transfer from a Hom-bifunctor retraction are
independently checked in

```text
formalization/cartan_determinant/CartanDeterminant/RepresentationTheory/
  ScalarPresentation/CriticalFigure16.lean.
```

The passage from the ray-level source/sink test to the familiar module
cleaving extension is the standard elementary cleaving construction. The
proof below supplies the source/sink test explicitly; it does not infer a
coefficient retraction merely from endpoint-chain comparability.

## Proposition 129 (a repeated loop cannot exit)

Suppose one side of a nonzero essential contour has the form `ρ^qg`, where
`q≥2`, `ρ` generates the radical of the corner at the initial object, and
`g` is a positive path. Assume also that the loop-side radical extension
`ρ^{q+1}g` is nonzero. Suppose the other side begins with the same first
arrow as `g`. Then the contour is properly interlaced, a contradiction.

### Proof

Write `g=βg′`, where `β` is its first quiver arrow. If `β=ρ`, the two
contour sides have a common nonidentity first arrow. Ray cancellation makes
their suffixes represent the same nonzero ray, and restoring the common
arrow is a proper contextual replacement. Hence the contour is already
interlaced. We may assume `β≠ρ`.

The nonzero extended path `ρ^{q+1}βg′` shows that every path in the affine
source survives, including `ρ³`, `ρ²β`, and `ρβ`. Use two occurrences of
the pair of arms `ρ,β` and one central occurrence of `ρ` to form the affine
test above (in the opposite orientation if necessary).

If it cleaves, its projective-line family makes `P` representation-infinite.
So one of the last three alternatives in `(129.3)` holds.

- If `ρ=βη` or `ρ²=βη`, replace the initial occurrence of `ρ` or `ρ²` in
  `ρ^qg`. The new representative begins with `β`. Cancelling `β` against
  the other contour side and then restoring it gives a proper
  interlacement.
- If `ρβ=βη`, transport this equality successively through the final loop
  occurrences. It changes `ρ^qβg′` through proper contextual replacements
  into a path beginning with `β`. Cancellation and restoration of that
  common first arrow again interlace the two contour sides.

Every possible failure of the affine test therefore contradicts
essentiality, while a successful test contradicts representation-finiteness.
The configuration cannot occur. ∎

The argument takes place in the idempotent corner on the loop object and the
target of `β`. Thus `ρ` need not itself be a quiver loop: a long quiver path
representing the corner generator is one morphism in this corner. If it
factors through the exit object, that is exactly one of `(129.3)`, not an
uncontrolled extra case.

## Proposition 130 (a nondeep pure power has order two)

Let a nondeep essential contour have one side `ρ^n`, with `n≥2`. Then
`n=2`.

### Proof

Assume `n≥3` and write the other side as `βuδ`, where `β` and `δ` are its
first and last quiver arrows; essentiality gives it length at least two, and
`u` may be an identity. If `β` or `δ` represents `ρ`, common-arrow
cancellation already interlaces the two sides. Hence both are genuine
boundary arms.

Nondeepness says that the common ray `ρ^n` has a nonzero radical extension.
The corner is a truncated-polynomial chain, so this implies
`ρ^{n+1}≠0`. Both `ρ(βuδ)` and `(βuδ)ρ` therefore represent that same
nonzero power. Consequently `ρ³`, `ρβ`, and `δρ` all survive.

Now put three successive `ρ` occurrences on the spine of an affine `D̃₅`
tree, attach the outgoing arm `β` at the first central occurrence, and
attach the incoming arm `δ` at the second. The source/sink check has exactly
four entries:

```text
β factors on the left through ρ,       ρ² factors on the left through β,
δ factors on the right through ρ,      ρ² factors on the right through δ.
                                                            (130.1)
```

The first and third entries are impossible because `β` and `δ` are quiver
arrows distinct from `ρ`. In the second case write `ρ²=βη` and replace the
initial `ρ²` in `ρ^n`; the resulting path begins with `β`. In the fourth
case write `ρ²=ηδ` and replace the final `ρ²`; the resulting path ends with
`δ`. Cancelling the common boundary arrow against `βuδ`, and then restoring
it, properly interlaces the contour sides.

Essentiality excludes every failure, so the affine tree cleaves. This
contradicts representation-finiteness. Therefore `n<3`, and `n=2`. ∎

## Application to the primitive bridge

Return to `(129.1)`. Put `μ=ρ^qg=gσ`. Nondeepness supplies a nonzero radical
extension of `μ`. If it is on the `ρ` side, then `ρμ≠0`. If it is on the
other side, then

```text
μσ = gσ² = ρ^{2q}g ≠ 0,
```

and hence its factor `ρ^{q+1}g=ρμ` is nonzero as well.

If `g` is positive, its first arrow is also the first arrow of the other
side `gσ`, so Proposition 129 is a contradiction. Thus `g` has length zero.
Its endpoints agree, it is the identity path, and the bridge is already a
one-object power contour. Proposition 130 forces its power to be two.

No dumb-bell, diamond, penny-farthing, disjointness, multiplicative-basis, or
standardness theorem is used.

## Fresh machine audit

The scratch wrapper

```text
.research-scratch/normalization-form-theory/ramified-bridge/
  Figure16Audit.lean
```

was compiled with Lean 4.32.0. It checked the affine-family
indecomposability, parameter separation, and transfer theorem. Each terminal
theorem reports exactly

```text
[propext, Classical.choice, Quot.sound].
```

The remaining source/sink factorization table is the human argument above;
no BGRS or Bongartz contour classification is imported.

The deterministic checker

```text
uv run python \
  experiments/normalization-form-theory/affine_fork_cleaving_table.py
```

was run under Python 3.12.11. It enumerates all maximal directed paths from
each branching source and, dually, into each branching sink. Its asserted
output is exactly the four loop-exit entries `(129.3)` and the four
pure-power entries `(130.1)`. Thus the finite exhaustion is reproducible and
contains no omitted hand-selected case.

## Canonical implications

- Remove primitive ramified two-object bridges from the open classifier.
- Replace the folded bridge alternative by a one-object order-two contour
  core.
- Keep the full penny-farthing cross-relations and disjointness open.
