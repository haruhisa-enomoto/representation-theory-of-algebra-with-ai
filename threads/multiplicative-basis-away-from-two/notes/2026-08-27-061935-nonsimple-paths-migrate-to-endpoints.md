# Nonsimple nondeep paths migrate to an endpoint

Date: 2026-08-27T06:19:35+09:00
Agent: codex
Status: proved/agent

## Statement

Work with stable paths in the zero-detecting presentation of Claim 34, and
write products from left to right.

1. If a stable path `v:a→b` is nondeep and not simple, then it is
   interlaced with a path whose ray has one of the forms

   ```text
   λᵐG                    or                    Gρⁿ,       (0.1)
   ```

   where `G` is the full generator of `P(a,b)`, `λ,ρ` are endpoint
   corner parameters, and the displayed exponent is positive.
2. In an essential order-two fold

   ```text
   ρ² ∼ u,
   ```

   the competing closed path `u` is simple.  Every nonempty proper directed
   segment of `u` is the full generator of its endpoint Hom-space.  The full
   quiver on the vertices of `u` has no chord and no loop away from the base.
   At the base there is at most one quiver loop, and if it exists its ray is
   `ρ`.

Part 1 is the endpoint-migration lemma at exactly the strength needed here.
Its only finite-type input is the classification-free inward-port transit
lemma, Claim 28.

## 1. Moving an internal cycle

Let `v` be stable, nondeep, and nonsimple.  Choose two occurrences of one
vertex `z` and write

```text
v=u s w,                                                  (1.1)
```

where `s:z→z` is a nonidentity closed subpath.  Its ray is a positive power
`θᶜ` of the corner parameter at `z`.

### 1.1 The repeated vertex is an endpoint

Suppose first, up to duality, that `w` is the identity.  Let `H:a→z` be
the full Hom generator.  If the target controls this Hom-space, then

```text
ray(u)=Hθᵈ
```

for some `d≥0`, and replacing the prefix and then the closed subpath in
their nonidentity contexts interlaces `v` with

```text
Hθᵈ⁺ᶜ.
```

If only the source controls the Hom-space, write `ray(u)=λᵈH`.  The
nonzero product `Hθᶜ` belongs to the source-controlled endpoint chain, so

```text
Hθᶜ=λᵉH
```

for some `e≥1`.  The same two proper replacements interlace `v` with
`λᵈ⁺ᵉH`.  This proves `(0.1)` when the repeated vertex is an endpoint.

### 1.2 The repeated vertex is internal

Now suppose that both `u` and `w` are nonidentity.  If `u` had only its
target port and `w` only its source port, they would be an inward pair at
`z`.  Claim 28 says that

```text
u End_A(z) w
```

has dimension at most one and lies in the endpoint socle of
`A(a,b)`.  Since `usw` is a nonzero member of this sandwich, it would be
deep, contrary to the hypothesis.  Hence either `u` also has its source port
or `w` also has its target port.

Assume the second alternative; the first is dual.  Target control transports
the positive source-corner action through `w`, so for some endpoint parameter
`τ` at `b` and some `e≥1`,

```text
θᶜw=wτᵉ≠0.                                             (1.2)
```

Equation `(1.2)` interlaces `(1.1)`, in the nonidentity prefix `u`, with

```text
(uw)τᵉ.                                                  (1.3)
```

Radical-insertion cancellation from Claim 9 shows that `uw` is nonzero,
because `(1.3)` is nonzero.  The path in `(1.3)` now has its repeated cycle
at the endpoint `b`, so Section 1.1 applies.  This proves part 1.

## 2. The folded cycle is simple and its segments are full

Consider the essential fold of Claims 52--53.  Its common ray `ρ²` is
nondeep because `ρ³≠0`.  If `u` were nonsimple, part 1 would interlace it
with an endpoint power.  Since both endpoints are the fold base `x`, the
full generator is the identity; uniqueness of valuation in
`P(x,x)` forces that power to be exactly `ρ²`.  Choosing any stable path
`R` for `ρ`, we obtain

```text
u ∼ R²,
```

contrary to essentiality.  Thus `u` is a simple closed path.

Let `c:y→z` be a nonempty proper directed segment of `u`.  If its ray is
not the full generator `G` of `P(y,z)`, endpoint control writes it as

```text
λᵃG                    or                    Gτᵇ          (2.1)
```

with a positive exponent.  Replace `c` by a stable path for `(2.1)` inside
the nonidentity complementary segment of the closed path `u`.  The resulting
path `u'` is interlaced with `u`, still has ray `ρ²`, and is nonsimple: the
inserted positive corner path repeats one endpoint of `c`.  Part 1 makes
`u'` interlaced with `R²`.  Hence `u∼R²`, again impossible.  Every proper
segment of `u` is therefore full.

## 3. Chords and nonbase loops

Let `ε:y→z` be an ordinary-quiver arrow between distinct vertices of `u`,
and let `c` be the directed cycle segment from `y` to `z`.  Section 2 says
that `c` has the full Hom ray.  If `ε` had a lower ray, endpoint control
would factor the irreducible arrow through a positive endpoint radical.  If
it has the same ray and `c` has length at least two, the arrow again factors
through a nontrivial path.  Thus `c` has length one and `ε` is the displayed
cycle arrow.  There is no chord.

Now let `y≠x` be a cycle vertex and cut

```text
u=ab,                  a:x→y,                  b:y→x.     (3.1)
```

Both `a` and `b` are full generators.  Suppose that `y` carries a quiver
loop `ε`.  The four rays

```text
ρ,                 a,                 ε,                 b
```

form a bipartite four-cycle occurrence, with sources `x,y` and sinks `y,x`.
We check directly that it is protected in the zero-detecting algebra; no
general algebra-level crown theorem is used.

- At source `x`, neither `a` nor `ρ` factors through the other.  A positive
  source factor of `a` contradicts fullness.  If `ρ` factors through `a`,
  an equipollent path for the `ρ²` side of the fold passes through `y`; it
  and `u` then have the common internal object `y`, contrary to Claim 54.
- At target `y`, a factorization of `a` through `ε` contradicts fullness,
  while a factorization of the irreducible loop `ε` through `a` is
  impossible.
- The pair `ε,b` at source `y` is excluded in the same two ways.
- The pair `b,ρ` at target `x` is dual to the first pair.

These ray nonfactorizations give the full protection table here.  The two
loops `ρ,ε` are ordinary-quiver arrows, so a forbidden radical composite
cannot endpoint-generate either first radical layer.  The segments `a,b`
are full Hom generators, so every nonidentity endpoint insertion lies
strictly below them.  Claim 37 therefore gives a natural Hom retraction onto
the radical-square-zero four-cycle.  Its monodromy family from Claim 3 and
the transfer theorem contradict finite type.  Therefore no nonbase cycle
vertex has a quiver loop.

Finally, any quiver loop at `x` has a corner-power ray `ρᵐ`.  If `m≥2`,
it lies in the square of the categorical radical and cannot be an arrow.
Thus `m=1`.  The quotient of the corner radical by the categorical radical
square has dimension at most one, so there is at most one such loop.

## Canonical implications

- Endpoint migration is now available without the classical path preorder.
- The competing cycle side of every order-two fold is a simple oriented cycle whose
  proper segments are full; it has no chord or nonbase loop.
- The only unresolved local fold-support question is whether the corner
  parameter `ρ` must be the base quiver loop.
