# An essential bridge has one ramification exponent

Date: 2026-08-27T05:52:20+09:00
Agent: codex
Status: proved/agent

## Statement

Write products from left to right.  Let `g:x→y` be a full Hom generator in
a representation-finite algebra, let `σ` and `ρ` generate the radicals of
the effective source and target corners, and suppose target transport through
`g` has ramification exponent `q≥1`:

```text
σg=gρᵠ≠0.                                                   (0.1)
```

Suppose an essential contour is, after proper contextual interlacements and
possibly reversing source and target, represented by

```text
σᵇg                  and                  gρᵃ,              (0.2)
```

where `a,b≥1`.  Then

```text
b=1,                  a=q.                              (0.3)
```

Thus an essential two-endpoint bridge has the primitive form

```text
σg ∼ gρᵠ.
```

It is unramified exactly when `q=1`, equivalently when `g` is bitransit.
The source-controlled orientation is the left--right dual.

## Proof

Iterating `(0.1)` gives

```text
σᵇg=gρᵠᵇ.                                                (1.1)
```

The two sides in `(0.2)` have one nonzero ray.  Distinct surviving powers in
the truncated target corner give unique target valuations, so `(1.1)` and
`(0.2)` imply

```text
a=qb.                                                     (1.2)
```

Suppose `b≥2`.  Replace the rightmost occurrence of `σg` successively by
`gρᵠ`:

```text
σᵇg
  ∼ σᵇ⁻¹gρᵠ
  ∼ σᵇ⁻²gρ²ᵠ
  ∼ ⋯
  ∼ gρᵠᵇ=gρᵃ.                                      (1.3)
```

Every replacement in `(1.3)` has a nonidentity outside context: before the
last step there is a positive power of `σ` on the left, and after the first
step there is a positive power of `ρ` on the right.  Hence `(1.3)` is a
chain of proper contextual interlacements.  It interlaces the two contour
sides, contrary to essentiality.  Therefore `b=1`, and `(1.2)` gives `a=q`.

Claim 11 identifies `q=1` with surjective endpoint transport, which is
exactly control of `g` by both endpoints.  This proves the bitransit
assertion.

## Canonical implications

- A future common-cut reduction need retain only one bridge exponent.
- Unramified bridges belong to the ordinary bitransit unit-transport network
  of Claim 41.
- The only remaining bridge question is whether a ramified exponent `q>1`
  can stay genuinely two-object; the affine loop-exit test addresses that
  next.
