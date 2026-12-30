# A no-loop endpoint forces a bitransit contour port

Date: 2026-08-27T07:22:30+09:00
Agent: codex
Status: proved/agent

## Statement

In the four-object relative corner of Claim 65, write

```text
G=ab=cd:t→x,                                             (0.1)
```

where the full common ray `G` is bitransit and `Gρ≠0`.  If the first
target parameter `ρ:x→x` is not a relative-quiver loop, then at least one
of the terminal arrows `b,d` is bitransit.

Together with Claims 64--65 and duality, every residual contour has a
bitransit boundary correction arrow.  Such an arrow belongs to no singular
zero pair.

## 1. Both terminal arrows are target-controlled

Suppose that `b` is not target-controlled.  Claim 1 makes it
source-controlled.  Let `τ` be the first parameter at the middle object of
`b`.  Since

```text
0≠Gρ=abρ,
```

endpoint transport has, after absorbing units, the form

```text
bρ=τᑫb,                   q≥1.                          (1.1)
```

The case `q=1` would make the target action onto and hence make `b`
target-controlled.  Therefore `q≥2`.

If `a` is source-controlled, its transport sends `τ` to a positive power
`σᵖ` of the first source parameter.  Thus

```text
Gρ=aτᑫb=σᵖᑫG.                                           (1.2)
```

But `G` is bitransit, so its source and target first parameters transport
with exponent one.  The target valuation of the right side of `(1.2)` is
`pq≥2`, whereas the left side has valuation one, a contradiction.

If `a` is not source-controlled, it is target-controlled.  Then `a,b` are
an inward one-way pair at their middle object.  Claim 28 gives

```text
aτ²=0                  or                  τ²b=0,
```

again contradicting `0≠aτᑫb` and `q≥2`.  Hence `b` is
target-controlled.  The same proof applies to `d`.

## 2. The parameter cannot return through the source

Suppose `ρ` factors through `t`.  Since `P(t,x)` is target-controlled by
`G`, valuation in the target chain reduces the factorization to

```text
ρ=hG,                     h:x→t.                         (2.1)
```

Indeed, a factor `Gρˢ` with `s>0` would express the first corner ray as a
higher power.  Bitransitivity gives, after the compatible choice of source
parameter `σ`,

```text
Gh=σ,                    σG=Gρ.                          (2.2)
```

Put `ν=Gρ=GhG` and pass to `Q=P/⟨ν⟩`.  Use the six-object tree

```text
 yᵇ --b→ x⁰ --h→ t⁰ --a→ yᵃ
             ↑          ↘c
             d            zᶜ
             |
            zᵈ.                                             (2.3)
```

Its arrows and all of its paths survive in `Q`.  The four adjacent
two-step paths and the four paths across both centers are proper divisors of
the four expansions

```text
ν=a(bh)G=c(dh)G=G(ha)b=G(hc)d,

ν=a(bha)b=a(bhc)d=c(dha)b=c(dhc)d.                       (2.4)
```

Claim 48 therefore supplies the quotient guard.  Claim 46 reduces the typed
table to mutual factorization of `a,c` at the branching source and of
`b,d` at the branching sink.  These four factorizations contradict relative
irreducibility, which follows from simplicity and the common-cut theorem as
in Claim 65.  Hence the occurrence has a Hom-bifunctor retraction.

The two centers have weight `2` and the four leaves weight `1`, giving Tits
value zero.  Claims 12, 23, and 38 contradict the representation-finiteness
of `kQ`.  Thus `ρ` does not factor through `t`.

## 3. The first return exits through one arm

The corner ray `ρ` is not a relative loop and does not factor through `t`.
Factor a stable relative-quiver path for `ρ` at its first exit from `x`.
The four-object corner leaves only `y` and `z`; after interchanging the arms,
write

```text
ρ=λu,                    λ:x→y,  u:y→x.                  (3.1)
```

Section 1 says that `b` is target-controlled, so `u=bρʳ` for some
`r≥0`.  Since `λb` is a nonzero radical corner ray, write
`λb=ρᵈ` with `d≥1`.  Equation `(3.1)` becomes

```text
ρ=ρᵈ⁺ʳ.
```

Corner valuation gives `d+r=1`, hence

```text
ρ=λb.                                                     (3.2)
```

Moreover `q=bλ` is nonzero because

```text
0≠Gρ=abλb.
```

Equation `(3.2)` gives

```text
qb=bρ.                                                    (3.3)
```

The target already controls `b`, and `(3.3)` shows that the source action
hits the first effective target layer.  Thus the source controls `b` as
well: `b` is bitransit.

## 4. Universal selector consequence

If a residual common ray is one-way, Claim 64 gives a bitransit boundary
port.  If it is bitransit, Claim 65 chooses an endpoint with no loop and the
present result, or its dual, gives the same conclusion.  Claim 24 excludes
bitransit arrows from singular pairs.  Hence every residual contour has a
single-occurrence, zero-safe, bitransit boundary correction arrow.

## Canonical implications

- The normalization selector needs no clean-diamond completion: one
  bitransit boundary arrow per ordinary residual contour is enough.
- All selected ordinary corrections avoid singular-zero compensation.
- The remaining issue is only whether these selected bitransit ports can be
  chosen globally without a closed incidence component.
