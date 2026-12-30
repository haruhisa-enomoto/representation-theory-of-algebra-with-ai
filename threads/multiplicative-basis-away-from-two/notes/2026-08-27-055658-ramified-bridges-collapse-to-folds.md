# Ramified bridges collapse to order-two folds

Date: 2026-08-27T05:56:58+09:00
Agent: codex
Status: proved/agent

## Setting

Work in the minimal-counterexample setting of Claim 35.  Thus every quotient
by a nonzero proper ray ideal has standard representation-finite
linearization.  Products are written from left to right.

We prove two assertions.

1. Suppose a nondeep essential contour has primitive ramified-bridge form

   ```text
   λᵠg ∼ gτ,                 q≥2,                         (0.1)
   ```

   where `λ` is a source-corner radical parameter and `g` is a positive
   path.  Then this is impossible.
2. If one side of a nondeep essential contour is a pure corner power

   ```text
   λⁿ,                         n≥2,                         (0.2)
   ```

   then `n=2`.

Consequently a ramified bridge cannot remain genuinely two-object.  Any
endpoint collision to which it reduces is an order-two folded contour.

The proof uses one hereditary affine `D̃₅` occurrence in two orientations.
No bridge or folded-contour classification is used.

## 1. The affine `D̃₅` template

The underlying tree has two adjacent trivalent vertices and four leaves.
Give both central vertices dimension `2` and every leaf dimension `1`.
Then

```text
q(d)=2²+2²+4·1²−(2·2+4·2·1)=0.                  (1.1)
```

Claim 12 therefore makes every acyclic orientation representation-infinite.
Claim 46 reduces a ray occurrence of this tree to the maximal paths at its
two trivalent vertices.

## 2. A repeated corner power cannot exit

Assume `(0.1)` and write

```text
g=βg'
```

with first ordinary-quiver arrow `β`.  If `β` represents `λ`, the two
contour sides acquire a common first arrow; Claim 36 cancels it, and restoring
the common nonidentity context interlaces the sides.  Thus `β` and `λ`
are distinct.

Let `μ` be the common ray in `(0.1)`.  Nondeepness gives a nonzero endpoint
radical extension.  If the source extension survives, then directly

```text
ν=λᵠ⁺¹g≠0.                                                (2.1)
```

If instead the target extension survives, then

```text
0≠μτ=gτ²=λ²ᵠg,
```

whose prefix `λᵠ⁺¹g` is nonzero.  Thus `(2.1)` holds in either
case.

Put `P_ν=P/⟨ν⟩`.  Its linearization is standard and
representation-finite.  Use the oriented affine tree

```text
              β
              ↘
       λ       c₀ —λ→ c₁ —λ→ d
       → c₀                 ↘
                                β
```

more unambiguously: the central arrow is `c₀—λ→c₁`; one leaf
`—λ→c₀` enters `c₀`, one `β`-leaf leaves `c₀`, and both a
`λ`-leaf and a `β`-leaf leave `c₁`.  The nontrivial source paths map to

```text
λ², λ³, λβ, λ²β.                                      (2.2)
```

They are nonzero because `(2.1)` is nonzero.  Each is a proper internal
divisor of `ν`; for example

```text
ν=λᵠ⁻¹(λ²β)g'
```

and the other three have analogous nonzero contexts.  Claim 48 makes every
path in `(2.2)` survive in `P_ν`.

The complete Claim 46 failure table is

```text
β=λη,          λ=βη,          λ²=βη,
λβ=βη.                                              (2.3)
```

The first equality contradicts irreducibility of the arrow `β`.  In the
second or third, replace the initial `λ` or `λ²` in `λᵠg`; the new
path begins with `β`.  It has the contour ray of `gτ`, which also begins
with `β`; cancellation and restoration of that common arrow properly
interlaces the contour.

In the last case, successively replace the rightmost subpath `λβ`:

```text
λᵠβg' ∼ λᵠ⁻¹βηg' ∼ ⋯ ∼ βηᵠg'.             (2.4)
```

Again the contour sides acquire a common first arrow and become properly
interlaced.  Essentiality excludes every failure in `(2.3)`, while Claims
46, 38, 12, and 4 exclude a successful affine occurrence.  This
contradiction proves assertion 1.

## 3. A nondeep pure power has exponent two

Assume `(0.2)` with `n≥3`, and let `u` be the other contour side.  The path
`u` has length at least two: an ordinary arrow cannot have the deeper ray of
`λⁿ`.  Write

```text
u=βhδ
```

with first and last arrows `β,δ`.  If either equals the boundary
occurrence of `λ`, common-context cancellation properly interlaces the two
sides.  Hence both are distinct from `λ`.

Since the contour is nondeep at one object,

```text
ν=λⁿ⁺¹=λu=uλ≠0.                                      (3.1)
```

In the standard representation-finite quotient `P/⟨ν⟩`, use

```text
                 β
                 ↘
a —λ→ c₀ —λ→ c₁ —λ→ d
                         ↑
                         δ
                         e.                               (3.2)
```

The source paths map to `λ²,λ³,λβ,δλ`.  Equation `(3.1)`
shows that they are nonzero proper internal divisors of `ν`, so Claim 48
again gives a nonvanishing occurrence.

The two trivalent vertices give exactly

```text
β=λη,          λ²=βη,
δ=ηλ,          λ²=ηδ.                              (3.3)
```

The first and third contradict irreducibility of the boundary arrows.  The
second replaces the initial `λ²` in `λⁿ` by a path beginning in `β`;
the fourth replaces its terminal `λ²` by a path ending in `δ`.
Cancellation against the corresponding boundary of `u`, followed by
restoration, properly interlaces the contour in either case.

Thus every table failure is impossible, while a successful occurrence is
representation-infinite by `(1.1)` and Claims 46, 38, and 4.  This
contradiction rules out `n≥3`.  Since `n≥2`, assertion 2 follows.

## Canonical implications

- Every genuine two-object essential bridge is unramified and hence
  bitransit.
- Every repeated one-object carrier has exponent exactly two before any
  detailed fold-support analysis.
- The remaining folded task is support/seam recognition; the exponent and
  the characteristic-sensitive coefficient are already fixed.
