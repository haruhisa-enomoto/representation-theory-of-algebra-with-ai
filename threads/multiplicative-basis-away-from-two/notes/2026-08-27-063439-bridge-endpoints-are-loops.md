# Unramified bridge endpoints are quiver loops

Date: 2026-08-27T06:34:39+09:00
Agent: codex
Status: proved/agent

## Statement

Every genuine essential unramified bridge has literal quiver support

```text
σ ↻ y ─g→ x ↺ τ,                 σg=gτ,                  (0.1)
```

where `g` is one ordinary-quiver arrow and `σ,τ` are ordinary-quiver
loops.  Moreover `P(x,y)=0`.

Claim 54 already proves the assertion about `g` and the reverse Hom.  An
endpoint parameter which is not a loop gives one hereditary `Ẽ₆`
occurrence.  Claim 46 reduces its complete typed table to four elementary
factorizations.

## 1. Unfold one endpoint parameter

Assume that `σ` is not a quiver loop.  Choose an internal object `z` on a
stable path for `σ`, and let

```text
λ:y→z,                 α:z→y
```

be the full Hom generators at that cut.  Full replacement preserves the
nonzero product, and the only radical corner ray at or above the first
parameter ray is `σ` itself.  Hence

```text
σ=λα.                                                    (1.1)
```

The opposite parameter `τ` remains a relative loop in the full
three-object corner on `{y,z,x}`.  It cannot factor through `y` because
`P(x,y)=0`; if it factored through `z`, the two bridge paths `σg` and
`gτ` would have a common internal object, contrary to Claim 54.

Put

```text
μ=σg=gτ.
```

Unramified nondeepness gives the nonzero next layer

```text
c=σμ=μτ=σ²g=gτ²≠0.                                    (1.2)
```

## 2. The `Ẽ₆` occurrence

Pass to the standard representation-finite quotient

```text
P'=P/⟨c⟩.
```

Use the seven-object acyclic source

```text
y₀ —λ→ z₀ —α→ y₁ —λ→ z₁ —α→ y₂,
                         |
                         g
                         ↓
                         x₁
                         ↑
                        τ²
                         |
                         x₀.                            (2.1)
```

Its underlying tree has three arms of length two at `y₁`.  Give the
central vertex dimension `3`, the three adjacent vertices dimension `2`,
and the three leaves dimension `1`.  Then

```text
q(d)=3²+3·2²+3·1²−3(3·2+2·1)=24−24=0.                 (2.2)
```

Every source path in `(2.1)` survives in `P'`.  The longest horizontal
path maps to `σ²`, the path from `y₀` to `x₁` maps to `μ`, and the two
diagonal paths through `z₀` map to `αg` and its left extension.  They are
proper divisors of `c`; explicitly,

```text
c=σ²g=(λαλα)g,
c=(λαg)τ,
c=λ(αg)τ,
c=gτ².                                                   (2.3)
```

All shorter paths are proper divisors as well, so Claim 48 applies.

There are only two same-direction branch checks.

1. At the central branching source, the maximal outgoing arms map to
   `λα=σ` and `g`.  The full generator `g` cannot factor through the
   positive source radical `σ`, while a factorization of `σ` through `g`
   requires the zero reverse Hom `P(x,y)`.
2. At the terminal branching sink `x₁`, the maximal incoming arms map to
   `μ=gτ` and `τ²`.  Every ray `η:y→x` has the form `gτʲ`; hence
   `ητ²=gτʲ⁺²` cannot equal `gτ`.  The reverse factorization of `τ²`
   through `μ` again requires a ray `x→y`.

These four exclusions are the complete maximal-branch table of Claim 46.
Thus Claim 38 supplies a Hom retraction for `(2.1)`.  Claims 12 and 4,
using `(2.2)`, contradict finite type of `kP'`.

The assumption that `σ` leaves its base is impossible; it is a quiver loop.
Applying the left--right dual argument makes `τ` a quiver loop as well.
Together with Claim 54 this proves `(0.1)`.

## Canonical implications

- Every genuine bridge correction is supported on two literal loop arrows
  and one literal bitransit arrow.
- No hidden internal endpoint path remains in a bridge correction network.
- The remaining bridge problem is incidence and simultaneous propagation,
  not local support recognition.
