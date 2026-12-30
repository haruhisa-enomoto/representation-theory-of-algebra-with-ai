# Unramified bridges have no interior, and contours have no common cut

Date: 2026-08-26T00:00:42+09:00
Agent: codex

## Result

Let `P=ray(A)` for a basic finite-dimensional representation-finite algebra
over an algebraically closed field.  Suppose a nondeep essential contour has
the unramified bridge form

```text
σg                         and                         gτ,       (135.1)
```

where `g:y→x` is the full generator of `P(y,x)` and is bitransit.  Then every
stable quiver path representing `g` consists of one arrow.  In particular an
unramified bridge generator has no interior object.

As a consequence, a nondeep essential contour in `P` has no common internal
object.  This supplies the common-cut theorem missing from the former folded
completion argument.

No BGRS structure theorem, dumbbell theorem, common-cut theorem,
penny-farthing theorem, or multiplicative-basis theorem is used.  The proof
uses only endpoint-chain distributivity, ray cancellation, the one-port and
bitransit transport theorems already proved in this thread, the elementary
radical-square-zero separated-quiver criterion, and one explicitly checked
affine occurrence diagram.

All products below are written from left to right.

## 1. The two-object shadow

Put

```text
μ=σg=gτ.
```

Nondeepness gives a nonzero radical extension of `μ`.  Since `g` is
bitransit, its two effective endpoint parameter rings are identified.  Thus
the first extension is nonzero on both sides and

```text
s=σμ=μτ=σgτ≠0.                                      (135.2)
```

In particular `σ²` and `τ²` are nonzero.

### Lemma 135.1 — there is no reverse Hom

One has `P(x,y)=0`.  Moreover, in the full two-object corner on `{y,x}`, the
parameters `σ` and `τ` are relative-quiver loops and `g` is the arrow between
them.

#### Proof

The full generator `g` is already a relative arrow.  Suppose `P(x,y)≠0`,
and let `h:x→y` be its full generator.  If both endpoint parameters remain
relative loops, the radical-square-zero quotient of the two-object corner has
separated graph

```text
σ-loop,  g:y→x,  h:x→y,  τ-loop,
```

which is the four-cycle `Ã₃`.  This quotient is representation-infinite,
contrary to representation-finiteness of the corner.

Hence at least one parameter is not a relative loop.  Suppose it is `σ`.
Because `σ` is the first corner-radical ray and the corner has only two
objects, a relative-quiver path for it must leave through `g`; in rays,

```text
σ=ga
```

for some nonzero `a:x→y`.  From `(135.1)` and ray cancellation,

```text
gag=gτ                    implies                    ag=τ.
```

The two sides of `(135.1)` are then properly interlaced through

```text
σg  ~  gag  ~  gτ:
```

the first replacement has the nonidentity right context `g`, and the second
has the nonidentity left context `g`.  This contradicts essentiality.  The
case in which `τ` is not a relative loop is dual.  Therefore the reverse Hom
cannot exist, and both parameters are relative loops.  ∎

This argument replaces the two-simple classification used in the classical
proof by one separated `Ã₃` test and cancellation.

## 2. Cutting a purported interior point

Assume that `g` factors through an interior object `z`.  Let `α:y→z` and
`β:z→x` be the full generators of the two Hom bimodules.  The ray product of
these full generators is `g`:

```text
g=αβ,                    α:y→z,                    β:z→x.       (135.3)
```

Indeed, write one given factorization through `z` using the two full
generators and endpoint factors.  Endpoint-chain comparability says that the
nonzero rays among `α A(z,z) β` form one chain.  By definition, the ray
product `αβ` is its maximal nonzero member.  The given factorization contains
the full ray `g`; hence that maximal member is `g`.  Equivalently, compatible
stable representatives of `α` and `β` may be chosen whose ordinary composite
represents `g`.  This elementary factorization property is why passing to the
full three-object corner loses neither the cut nor fullness of its two arms.

Let `N` be the full corner on `{y,z,x}`.  The endpoint parameters remain
relative loops in `N`.  For example, if `σ` factored through `z`, endpoint
chains and fullness of `α` would give `σ=αh` for some `h:z→y`.  Then

```text
αhαβ=αβτ,
```

so cancellation of the first `α` gives `hαβ=βτ`.  The two proper
replacements

```text
σ αβ  ~  αhαβ  ~  αβτ
```

would interlace `(135.1)`.  This is impossible.  The argument for `τ` is
dual; factorization through the opposite endpoint is already excluded by
Lemma 135.1.

### Lemma 135.2 — the two boundary maps point outwards

The morphism `α` prohibits transit, and `β` prohibits cotransit.

#### Proof

If `α` allowed transit, the nonzero product `σα` could be transported across
it:

```text
σα=αu
```

for a positive corner-radical ray `u∈P(z,z)`.  Multiplying by `β`, using
`(135.1)`, and cancelling `α` gives

```text
uβ=βτ.
```

Replacing `σα` by `αu` in the right context `β`, and then `uβ` by `βτ` in
the left context `α`, properly interlaces the bridge.  Thus `α` prohibits
transit.  The proof for `β` is dual.  ∎

### Lemma 135.3 — middle radical insertions disappear at bridge depth two

Let `I` be the ideal of `N` generated by the ray `s=σ²g=gτ²`, and put
`B=N/I`.  Then

```text
α rad B(z,z) β=0.                                    (135.4)
```

#### Proof

Bitransitivity identifies the two endpoint parameter rings, so the complete
nonzero ray chain in `N(y,x)` is

```text
g, σg, σ²g, … .
```

Let `u∈rad N(z,z)` and suppose `αuβ≠0`.  Since `g=αβ` is the full ray,
`αuβ=σⁿg` for some `n≥1`.  If `n=1`, then

```text
αuβ=σαβ;
```

cancelling the common suffix `β` gives `αu=σα`, contrary to Lemma 135.2.
If `n≥2`, the ray lies in the ideal generated by `σ²g=s`.  This proves
`(135.4)`.  ∎

This is the bridge-specific replacement for the Roiter transit lemma.  Only
the one ray level which could survive the quotient has to be considered, and
ray cancellation eliminates it.

## 3. The affine occurrence obstruction

In `B=N/I`, consider the following eight occurrence objects and arrows:

```text
            x₀ ─τ→ x₁ ─τ→ x₂
                       ↗
              zβ ─β──┘

              y₀ ─g────────→ x₂
              │
              σ
              ↓
              y₁ ─σ→ y₂
              │
              α
              ↓
             zα .
```

Here `zα` and `zβ` are two occurrences of `z`; the diagonal placement in the
display is only mnemonic.  The undirected edges are

```text
x₀—x₁—x₂—y₀—y₁—y₂,
       |       |
      zβ      zα .                                      (135.5)
```

Thus the source is an acyclic orientation of `D̃₇`.  Its null root has weight
two on `x₁,x₂,y₀,y₁` and weight one on the four leaves.

Every directed source path survives.  The four nontrivial paths of length
two map to

```text
τ²,                    βτ,                    σ²,                    σα,
```

and these are nonzero because each is a factor of the nonzero product
`s=σ²αβ=αβτ²` before the quotient.  None lies in `I`: their rays are strictly
above `s`, and the local powers cannot be generated back from `s` because
`P(x,y)=0`.

### Lemma 135.4 — the occurrence functor is cleaving

Map the path category of `(135.5)` to `B` by the displayed labels and map the
horizontal arrow to the actual composite `αβ`.  The resulting functor is
cleaving.

#### Proof

Choose in every Hom space a basis adapted to its chain of ray-generated
subbimodules.  For an occurrence pair joined by a source path, project onto
the coefficient of the image of that path; for a pair not joined by a source
path, start with the zero projection.  Along the two linear loop chains the
naturality equations merely shift one consecutive ray layer to the next.

There are only two trivalent occurrences.  Ray cancellation reduces every
possible failure of left or right naturality to one of the following five
events:

```text
1. a morphism x→y;
2. σα=αu for a middle endomorphism u;
3. uβ=βτ for a middle endomorphism u;
4. αuβ≠0 in B for u∈rad B(z,z);
5. the identity connection zα→zβ reaches the horizontal occurrence.
```

The first four are excluded respectively by Lemmas 135.1, 135.2, and 135.3.
For the fifth, the identity connection maps `α·1_z·β` to `g`, but to reach
the horizontal occurrence it must also cross the preceding `σ` and following
`τ`; its image is `σgτ=s=0` in `B`.  Hence it stays in the zero supplement.

These are exhaustive because deleting the two trivalent vertices leaves
four directed linear arms; on a linear arm cancellation uniquely determines
every possible predecessor and successor of a selected ray.  The resulting
coefficient projections commute with pre- and postcomposition by every
source arrow and retract all source path images.  This is exactly a
Hom-bifunctor retraction, so the functor is cleaving.  ∎

The finite part of this verification is independently asserted by

```text
uv run python \
  experiments/normalization-form-theory/unramified_bridge_affine_d7.py
```

The checker verifies the affine Cartan matrix and all left/right naturality
equations.  It tests the stable equation pattern for all `125` triples of
endpoint cutoffs `3,…,7`, middle cutoffs `1,…,5`, and endpoint cutoffs
`3,…,7`; every solution selects exactly the `19` source Hom paths.  The
finite test is not used to infer arbitrary nilpotence: the preceding linear
arm argument proves that higher layers add only zero coefficients.

Finally, the affine source is representation-infinite without any
classification input.  At the null-root dimension vector, its representation
space has dimension

```text
Σ_{arrows i→j} d_i d_j = Σ_i d_i² = 20,
```

whereas every base-change orbit has dimension at most `19`, since common
scalar multiplication fixes every representation.  Hence there are
infinitely many isomorphism classes at that vector.  If there were only
finitely many indecomposables, there would also be only finitely many direct
sum decompositions at a fixed vector, a contradiction.

A cleaving functor transfers these infinitely many indecomposables to
indecomposable summands of restrictions, by the standard split-unit
argument already proved in Proposition 104 of this thread.  Therefore `B`,
and hence `A`, would be representation-infinite.  The assumed interior `z`
cannot exist.  This proves the unramified-bridge theorem.

## 4. The common-cut theorem

### Proposition 136

No nondeep essential contour has a common internal object.

#### Proof

Suppose two contour sides have nontrivial cuts at the same object `z`:

```text
v=pq,                    w=rs,
```

with `p,r:a→z` and `q,s:z→b` nonidentity paths.  Let `g:a→z` and `h:z→b`
be the full generators of the two Hom bimodules.

First, `g` prohibits transit.  If it allowed transit, endpoint-chain control
would write the two prefix rays as

```text
p=gθ^i,                    r=gθ^j
```

for one target parameter `θ`.  After exchanging the paths suppose `i≤j`.
Then `r=pθ^{j-i}`.  Cancelling the common nonidentity prefix `p` from
`pq=rs` gives a proper replacement between `q` and `θ^{j-i}s`; restoring
`p` interlaces the original sides.  This is impossible.  Dually, `h`
prohibits cotransit.

The one-port theorem now forces the opposite controls.  After replacements
inside the prefix and suffix path fibres,

```text
p=ρ^i g,       r=ρ^j g,       q=hτ^m,       s=hτ^n.   (136.1)
```

Essentiality gives `min(i,j)=0` and `min(m,n)=0`: otherwise a common positive
endpoint power cancels and yields a proper interlacement.  A nonzero ray
cannot equal a proper radical multiple of itself, so, after exchanging the
two sides, the only remaining orientation is

```text
v=ρ^i(gh),                    w=(gh)τ^n,       i,n>0. (136.2)
```

The central composite `gh` is the full generator of `P(a,b)`.  Indeed, by
the one-port theorem it is a positive endpoint-power multiple of the full
generator if it is not itself full.  Substituting that expression in both
sides of `(136.2)` creates a common positive prefix or suffix, and the same
cancellation argument interlaces the contour.

Thus `(136.2)` is an essential two-port bridge whose full generator `gh`
has the interior object `z`.  Claim 30 reduces its endpoint powers to the
primitive ramification form.  Claim 31 says that a genuine two-object bridge
is unramified, so the central generator is bitransit and both surviving
powers are one.  (If `a=b`, the full generator is the identity, whereas the
positive composite `gh` is radical; hence the bridge is genuinely
two-object.)

The unramified-bridge theorem just proved says that a stable path for this
central generator has one arrow.  But `gh` has the nontrivial factorization
through `z`.  This contradiction proves the proposition.  ∎

## Canonical implications

- Admit that an unramified bridge generator has no interior object.
- Admit the common-cut theorem for nondeep essential contours.
- The formerly conditional three-point folded reduction may now be audited
  again: its four relative arrows are exhaustive once the common-cut theorem
  is available.
