# A critical seam has no first-layer reverse

Date: 2026-08-27T03:57:59+09:00
Agent: codex

Correction: the passage from one first-layer coefficient to both compatible
endpoint representatives and stable source paths must be read through
[`2026-09-01-101647-reverse-seam-ray-level-correction.md`](2026-09-01-101647-reverse-seam-ray-level-correction.md).
That note replaces the cancellation below by effective endpoint transport
and short middle-radical estimates, without changing the statement or the
source configuration.

## Statement

Use the four-object critical seam supplied by Claim 30:

```text
b --α→ c --δ→ d --β→ a,                         (0.1)
```

where `α` is target-only, `β` is source-only, `δ` is a full bitransit
arrow, and `αδ`, `δβ` are full generators.  Let `σ,ρ` generate the
radicals of `End(c),End(d)`, chosen compatibly so that

```text
σδ=δρ.                                                     (0.2)
```

Then no return morphism across `δ` has a first-layer corner coefficient:

```text
[σ](δ M(d,c))=0,
[ρ](M(d,c)δ)=0.                                      (0.3)
```

Equivalently, `σ∉δ M(d,c)` and `ρ∉M(d,c)δ`, even after multiplying
the proposed factorization by corner units.

The proof is an explicit six-object Hom-retraction obstruction.  It replaces
the first diagram in the classical critical-length argument.

## 1. A first-layer return produces a reverse arrow

Suppose, toward a contradiction, that `δh` has a nonzero `σ` coefficient
for some `h:d→c`.  Since `End(c)` is a truncated polynomial ring, a same-ray
unit adjustment of `h` gives

```text
δh=σ.                                                     (1.1)
```

Bitransit transport across `δ` sends the first radical layer at `c` to the
first radical layer at `d`.  Equation `(1.1)` and associativity show that
`hδ` has a nonzero first-layer coefficient.  Rechoose the radical parameter
at `d` so that

```text
hδ=ρ,                 σδ=δρ.                       (1.2)
```

The morphism `h` generates `M(d,c)`.  Indeed, let `η` be a full generator
and suppose `h` were a proper lower layer.  At a controlling endpoint of
`η`, write `h=rη` or `h=ηs` with a radical factor.  Bitransit transport
through `δ` moves a factor at `d` to one at `c`.  Since the product `δη`
of two cross-object radical morphisms already lies in `rad End(c)`, the extra
factor would put `δh` in `( σ² )`, contrary to `(1.1)`.

Equations `(1.1)`--`(1.2)` give

```text
ρh=hσ,
```

so both corners control the full Hom generator `h`; it is bitransit.

The morphism `h` cannot factor through `b`.  Such a factorization would put
`δh=σ` in `M(c,b)α`, but the return estimate in the proof of Claim 28
puts this space in `(σ²)` because `α` is target-only.  Dually, a
factorization through `a` would put `hδ=ρ` in `βM(a,d)⊆(ρ²)`.
Endpoint factorizations put a full generator in its proper radical layer.
Therefore `h` is a relative arrow in the full subcategory on these four
objects.  This does not assert that `h` is an ordinary-quiver arrow of the
ambient algebra.

## 2. The six-object source is representation-infinite

Let `K` be the path category of the quiver

```text
                 c₁ --δ→ d₀ --β→ a
                              |
                              h
                              v
                 b  --α→ c₀ --δ→ d₁.             (2.1)
```

Thus `d₀→c₀` is the central arrow `h`; the two central vertices have
degree three and the four other vertices are leaves.  Put dimension `2` at
`d₀,c₀` and dimension `1` at the leaves.  The representation space and
the base-change group both have dimension

```text
4·2 + 2·2 =12.                                           (2.2)
```

The common scalar subgroup fixes every representation, so every orbit has
dimension at most `11`.  Hence `K` is representation-infinite by the same
orbit-dimension argument as Claim 27.

Map the five source arrows to `δ,β,h,α,δ`, respectively.  Its nonzero
path images, with the two arrow occurrences of `δ` kept distinct, are

```text
α, αδ, δ, h, hδ=ρ, δh=σ, δhδ=σδ, δβ, β,        (2.3)
```

all nonzero.  Thus this is a functor `F:K→M` injective on every nonzero
source Hom-space.

## 3. Explicit Hom retraction

On the ten nonidentity source Hom-spaces use coefficient projection onto
the corresponding element of `(2.3)`; the two source Hom-spaces mapped to
`δ` use separate copies of the same ambient coefficient functional.  On
diagonals use residues and on all
source-zero Hom-spaces use zero.  The chain coordinates are compatible
because

```text
δh=σ,       hδ=ρ,       σδ=δρ,                    (3.1)
```

and because `αδ`, `δβ` are full generators.

Checking naturality on the five source arrows gives the following complete
audit.  Expected products are precisely the path extensions listed in
`(2.3)`.  All endpoint and power-shift equations follow from `(3.1)`.  The
only exceptional zero projections are

```text
[σ](qα),          q∈M(c,b),
[h](qα),          q∈M(d,b),
[h](βq),          q∈M(a,c),
[ρ](βq),          q∈M(a,d).                         (3.2)
```

The first and last vanish by the one-way return estimates for `α,β`.
For either middle term, a nonzero coefficient at the full generator `h`
would put the displayed product in its ray.  Endpoint units would then turn
the displayed factorization through `b` or `a` into a factorization of `h`
through that object, contrary to relativity.  Hence coefficient projection
is a natural two-variable Hom retraction.

Claims 4 and the orbit count `(2.2)` make `M`, and therefore `A`,
representation-infinite.  This contradiction proves the first assertion in
`(0.3)`.  The second follows by the dual argument.

## Canonical implications

- A long critical seam has no reverse morphism reaching the first radical
  layer at either interior endpoint.
- The proof uses one hereditary six-object source with an elementary null
  vector, not a two-object or affine classification.
- Together with Claim 30, this supplies all separation data needed for the
  final eight-object critical-length obstruction.
