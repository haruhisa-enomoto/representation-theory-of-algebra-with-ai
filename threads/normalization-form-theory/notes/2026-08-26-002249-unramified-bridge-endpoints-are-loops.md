# The endpoint parameters of an unramified bridge are quiver loops

Date: 2026-08-26T00:22:49+09:00
Agent: codex

## Result

Let a nondeep essential contour in the ray category of a basic
representation-finite algebra have unramified bridge form

```text
σβ                         and                         βτ,       (140.1)
```

where `β:y→x` is the full bridge generator.  Claim 40 already proves that
`β` is one quiver arrow and that `P(x,y)=0`.  Then the endpoint parameters
`σ` and `τ` are represented by quiver loops at `y` and `x`, respectively.

Thus the quiver support of every unramified bridge is exactly

```text
             σ ↻ y ─β→ x ↺ τ.                       (140.2)
```

The statement is a support theorem.  It does not yet impose the classical
upper bounds on the two loop nilpotence lengths or prove disjointness of two
different bridge supports.

No BGRS dumbbell structure theorem is used.  The proof uses the common-cut
theorem, port exponents, cancellation, and one exact affine-`Ẽ₆`
Hom-retraction calculation.

All products are written from left to right.

## 1. If one endpoint parameter leaves its base

Suppose that `σ` is not a quiver loop.  Choose an internal object `z` in a
path representing it, and let

```text
λ:y→z,                    α:z→y
```

be the full Hom generators.  Endpoint-chain comparability and the definition
of ray composition give

```text
λα=σ.                                                     (140.3)
```

The two morphisms are relative arrows in the full corner `N` on `{y,z,x}`.
They cannot factor through `x`, since that would give a nonzero return
`x→y`, contrary to claim 40; endpoint-radical factorizations would put a full
generator below itself.

The parameter `τ` remains a relative loop in `N`.  If it factored through
`z`, the path `σβ` in `(140.1)` would pass through `z` via `(140.3)`, and the
path `βτ` would pass through the same internal object.  Claim 41 forbids such
a common cut.

Put

```text
δ=αλ ∈P(z,z).
```

It is the primitive corner-radical parameter at `z`.  To see this without a
closed-path classification, write `δ=θ^q` for the primitive parameter `θ`.
Associativity gives

```text
σλ=λδ,                    δα=ασ.                       (140.4)
```

The two one-sided transport exponents around the nonzero closed transport
`λ,α` therefore have positive product one.  More explicitly, the first
equality transports the primitive `σ` through `λ` to `θ^q`.  The morphism
`δα=ασ` in the second equality is not in the two-sided socle, because
precomposition by `λ` gives `σ²≠0`; hence it has the ordinary transit
behaviour of `α`.  If the leading transport through `α` sends `θ` to
`σ^r` times a unit, the second equality and ray cancellation give
`σ^{qr}=σ`, so `qr=1`.  Claim 24 forces `q=r=1`.  In particular `δ=θ` and
`λ,α` are bitransit on their effective corner quotients.

## 2. The diagonal composite is full

The composite `αβ:z→x` is nonzero because

```text
λ(αβ)=σβ=βτ≠0.                                      (140.5)
```

Moreover

```text
δ(αβ)=α(σβ)=(αβ)τ,
```

and this common morphism is nonzero: precomposition by `λ` gives the nonzero
bridge extension `σβτ`.  Thus `αβ` has ramification exponent one and is
bitransit.

Let `ω:z→x` be the full Hom generator.  If `αβ` were below it, bitransitivity
and the endpoint chains would give

```text
αβ=ωτ^n,                    n≥1.                       (140.6)
```

Multiplying by `λ` and using `(140.5)` yields

```text
λωτ^n=βτ.
```

Cancel the common nonzero suffix `τ`:

```text
λωτ^{n-1}=β.                                           (140.7)
```

For `n=1`, `(140.7)` factors the quiver arrow `β` through the distinct
object `z`.  For `n>1`, it expresses the full generator `β` as a positive
endpoint-radical multiple.  Both are impossible.  Therefore

```text
αβ generates P(z,x).                                  (140.8)
```

This cancellation is the only load-bearing corner calculation in the
affine occurrence proof below.

## 3. The affine `Ẽ₆` occurrence diagram

Nondeepness and bitransitivity give

```text
c=σβτ=βτ²≠0.
```

Pass to the quotient `B=N/(c)`.  Consider seven occurrence objects with
arrows

```text
y₀ ─λ→ z₀ ─α→ y₁ ─λ→ z₁ ─α→ y₂,
                         │
                         β
                         ↓
                        x₁
                         ↑
                        τ²
                         │
                        x₀ .                            (140.9)
```

The undirected source is the affine tree `Ẽ₆`: the central object `y₁` has
three arms of length two.  Its null root has weight three at `y₁`, weight two
at `z₀,z₁,x₁`, and weight one at the three leaves.

Every source path survives.  Along the long horizontal arm the images are
the alternating full-generator products from `(140.3)`; the branch through
`β` survives by `(140.8)`; and `τ²` survives because it is a factor of `c`.
The quotient kills only the first path which would join the central branch
to the `τ²` occurrence, namely `βτ²`.

### Lemma 140.1 — the occurrence functor is cleaving

Map the path category of `(140.9)` to `B` by the displayed labels.  This
functor is cleaving.

#### Proof

Choose ray-chain-adapted bases in the Hom spaces and project onto the
coefficients of the unique occurrence paths.  Naturality is automatic along
each linear arm.  At the only branching occurrence, cancellation leaves the
following possible failures:

```text
1. one of λ or α factors through the third object x;
2. the β branch factors through the λ arm;
3. the diagonal path αβ lies below the full ray of P(z,x);
4. the β branch reaches the τ² occurrence.
```

The first is excluded by `P(x,y)=0` and relative irreducibility.  The second
would factor the quiver arrow `β` through `z`.  The third is excluded by
`(140.8)`.  The last composite is `βτ²=0` in `B`.  Hence every unselected
ray-chain supplement is stable under pre- and postcomposition by source
arrows, and the coefficient projections form a Hom-bifunctor retraction. ∎

The complete finite equation check is asserted by

```text
uv run python \
  experiments/normalization-form-theory/
    unramified_bridge_endpoint_loop_affine_e6.py
```

The program verifies the exact affine Cartan null root

```text
(1,2,3,2,1,1,2)
```

in its source order and solves every left/right naturality equation for all
`36` pairs of cycle and endpoint nilpotence cutoffs `3,…,8`.  Every solution
selects exactly the `21` source Hom paths.  The finite range is a stabilization
audit; the linear-arm proof above shows that arbitrary higher unused layers
receive coefficient zero.

At the null-root vector the affine source representation space and the sum
of the vertex matrix-algebra dimensions both have dimension `24`.  Common
scalars fix every representation, so each orbit has dimension at most `23`.
There are infinitely many isomorphism classes, and the cleaving split-unit
argument transfers them to `B`.  This contradicts representation-finiteness.

The assumption that `σ` leaves `y` is false.  Hence `σ` is a quiver loop.
Applying the opposite-algebra argument proves the same for `τ`, completing
the support theorem.

## Canonical implications

- Admit the full loop-arrow-loop support of every unramified bridge.
- Treat endpoint-loop support, central-arrow support, and common-cut as
  closed structural gates.
- Next analyze disjointness and the simultaneous additive normalization of
  unramified bridges; no endpoint path can now hide outside its support.
