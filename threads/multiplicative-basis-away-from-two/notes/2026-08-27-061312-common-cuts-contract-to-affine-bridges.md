# Common cuts contract to one affine bridge obstruction

Date: 2026-08-27T06:13:12+09:00
Agent: codex
Status: proved/agent

## Statement

Work in the zero-detecting minimal-counterexample setting of Claims 34--35.
Products are written from left to right.

1. If an essential unramified bridge has primitive form

   ```text
   σg ∼ gτ,                                               (0.1)
   ```

   with `g:y→x` the full bitransit Hom generator, then no stable path for
   `g` has an internal object.  Equivalently, `g` is an ordinary-quiver
   arrow.
2. The two paths in a nondeep essential contour have no common internal
   object.

The first assertion uses one hereditary `D̃₇` occurrence.  Claim 46 reduces
its protection table to four branch factorizations.  The second assertion is
then a formal endpoint-port contraction followed by Claims 51--52.

## 1. The endpoint shadow of an unramified bridge

Put

```text
μ=σg=gτ.
```

Since the contour is nondeep and `g` is bitransit, its next endpoint layer is
nonzero on both sides:

```text
s=σμ=μτ=σ²g=gτ²≠0.                                    (1.1)
```

We first record two elementary separation facts.

### 1.1 There is no reverse Hom

One has `P(x,y)=0`.  Suppose otherwise and take its full generator
`h:x→y`.  In the full two-object corner on `{y,x}`, the maps `g,h` are
relative arrows because a full off-diagonal generator has no nonidentity
endpoint factor.

If `σ` and `τ` are both relative loops, the radical-square-zero quotient has
the four separated edges supplied by `σ,g,τ,h`; they form a cycle.  Claim 3
then makes this quotient representation-infinite, impossible for an
idempotent corner of `A`.

If, say, `σ` is not a relative loop, its first corner-radical ray must factor
through the other object:

```text
σ=ga
```

for a ray `a:x→y`.  Indeed, a nontrivial factorization through `y` alone
would identify the first radical layer `σ` with a proper power of itself,
which nilpotent iteration excludes; the only remaining intermediate object
is `x`.
Substitution in `(0.1)` and Claim 36 give

```text
gag=gτ       ⇒       ag=τ.
```

The two proper replacements

```text
σg ∼ gag ∼ gτ
```

interlace the bridge, contradicting essentiality.  The case in which `τ`
is not a relative loop is dual.  Thus a reverse Hom is impossible.

### 1.2 An interior cut cannot absorb an endpoint parameter

Assume that a path for `g` has an internal object `z`.  Choose full Hom
generators

```text
α:y→z,                 β:z→x.
```

The given nonzero factorization and radical-insertion cancellation from
Claim 9 show that `αβ` is nonzero.  It is at least the given ray in the
endpoint chain, while `g` is the full ray; hence

```text
g=αβ.                                                    (1.2)
```

Neither endpoint parameter factors through `z`.  For example, if
`σ=αh`, then `(0.1)` gives

```text
αhαβ=αβτ       ⇒       hαβ=βτ
```

by Claim 36.  Replacing `σ` by `αh` inside the left side of the bridge and
then replacing `hαβ` by `βτ` in the common prefix `α` properly interlaces
the two sides.  This is impossible.  The assertion for `τ` is dual.

Together with Section 1.1, this also says that `σ` and `τ` remain relative
loops in the full three-object corner on `{y,z,x}`.

## 2. The eight-occurrence obstruction

Pass to the proper ray quotient

```text
P'=P/⟨s⟩.
```

It has standard representation-finite linearization by Claims 23 and 35.
Consider the acyclic source quiver

```text
x₀ —τ→ x₁ —τ→ x₂ ←g— y₀ —σ→ y₁ —σ→ y₂
          ↑                              ↘
          β                               α
          |                                \
         z_β                              z_α,
```

where the last `α`-arrow leaves `y₁`; the slanted placement is only
mnemonic.  More formally its seven edges are

```text
x₀→x₁→x₂,       z_β→x₁,       y₀→x₂,
y₀→y₁→y₂,       y₁→z_α.                              (2.1)
```

Map the displayed arrows to `τ,τ,β,g,σ,σ,α`, respectively, with
`g=αβ`.  The nontrivial source paths of length two map to

```text
τ²,                 βτ,                 σ²,                 σα. (2.2)
```

Every source path survives in `P'`.  Indeed, the arrows and the four paths
in `(2.2)` are proper internal divisors of

```text
s=gτ²=σ²g=σ²αβ;
```

for `βτ` and `σα` one may use

```text
s=α(βτ)τ=σ(σα)β.
```

Claim 48 applies.

The source tree has only two branching vertices.  At the left branching
sink the maximal arms are `τ` and `β`; at the right branching source they
are `σ` and `α`.  The complete Claim 46 table is therefore

```text
τ factors through β,        β factors through τ,
σ factors through α,        α factors through σ.          (2.3)
```

The first and third entries say that an endpoint parameter factors through
`z`, excluded in Section 1.2.  The second and fourth would make the full Hom
generators `β` and `α` proper endpoint-radical multiples.  Thus no entry of
`(2.3)` occurs.  Claim 46 gives the exact typed Hom retraction of Claim 38.

Give the four internal occurrence vertices `x₁,x₂,y₀,y₁` dimension `2`
and the four leaves dimension `1`.  The Tits value is

```text
4·2²+4·1²−(2+4+2+4+4+2+2)=20−20=0.                    (2.4)
```

Claims 12 and 4 make the source representation-infinite and transfer that
infinite type to `kP'`, a contradiction.  Hence the bridge generator `g`
has no internal object.  Since it is a positive full Hom generator between
distinct objects, it is an ordinary-quiver arrow.  This proves assertion 1.

## 3. A common cut is exactly such a bridge

Let a nondeep essential contour have a common proper cut at `z`:

```text
v=pq,                   w=rs,
p,r:a→z,                q,s:z→b,                         (3.1)
```

where all four pieces are nonidentity.  Let

```text
g:a→z,                  h:z→b
```

be the full generators of the two Hom-spaces.

The target cannot control `g`.  If it did, for a target corner parameter
`θ` one would have

```text
p=gθⁱ,                  r=gθʲ.
```

After swapping the two sides take `i≤j`.  If `i<j`, cancellation in
`pq=rs≠0` gives `q=θʲ⁻ⁱs`, producing a proper replacement inside the
common prefix `p`.  If `i=j`, first cancel the equal prefix ray and replace
the two equipollent prefix paths in their nonidentity suffix contexts.  Both
cases interlace the contour.  Thus `g` has only its source port.  Dually,
`h` has only its target port.

Claim 1 therefore gives corner parameters `ρ` at `a` and `τ` at `b` and
exponents

```text
p=ρⁱg,       r=ρʲg,       q=hτᵐ,       s=hτⁿ.           (3.2)
```

Essentiality gives

```text
min(i,j)=0,                 min(m,n)=0.                   (3.3)
```

Indeed, a common positive endpoint power cancels and gives an elementary
interlacement.  The zero exponents cannot occur on the same contour side:
otherwise the ray of `gh` would equal a nonzero proper endpoint-radical
multiple of itself, contrary to the strict endpoint chain.  After exchanging
the sides, `(3.1)` becomes

```text
ρⁱ(gh) ∼ (gh)τⁿ,               i,n>0.                    (3.4)
```

The middle ray `G=gh` is the full generator of `P(a,b)`.  Otherwise endpoint
control writes, say, `G=ρᶜG₀` with `c>0` and `G₀` full (the target form is
dual).  Replace `G` by this equipollent expression in both sides of `(3.4)`.
The resulting two paths have the common nonidentity prefix `ρᶜ`; Claim 36
cancels it, so restoring the prefix properly interlaces the original
contour.  This contradiction proves fullness.

If `a=b`, the full ray `G` is the identity, while the positive composite
`gh` is radical.  Hence `a≠b`.  Equation `(3.4)` is therefore a genuine
two-object essential bridge with positive connecting path `G=gh`.  Claim 51
reduces it to the primitive ramification exponent.  Claim 52 excludes every
ramified exponent because `G` is positive.  Thus the bridge is unramified,
`G` is bitransit, and assertion 1 says that a stable path for `G` has no
internal object.  But `G=gh` has the proper internal object `z`, a
contradiction.

This proves that a nondeep essential contour has no common internal object.

## Canonical implications

- A common cut no longer creates a local census: it contracts to one
  unramified bridge and one `D̃₇` obstruction.
- Every genuine unramified bridge is literally loop--arrow--loop at the
  level of its connecting Hom generator.
- Fold support may now be cut at arbitrary nonbase cycle vertices without
  introducing hidden common-cut factorizations.
