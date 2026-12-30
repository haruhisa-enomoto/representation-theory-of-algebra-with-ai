# The second return is a relative arrow

Date: 2026-08-27T07:45:36+09:00
Agent: codex
Status: proved/agent

## Statement

Continue with the no-loop orientation after Claim 68:

```text
G=ab=cd,          ρ=λb,          q=bλ=κa,               (0.1)
```

where `ρ,q` are first corner parameters, `a,b` are bitransit, and
`a,b,c,d,λ` are arrows of the four-object relative quiver.  Then the
second return morphism

```text
κ:y→t
```

is also a relative-quiver arrow.

## 1. Two fullness observations

Put `σ=aκ`.  Then

```text
σG=aκab=a q b=Gρ≠0.                                     (1.1)
```

Bitransit valuation makes `σ` the first source parameter and gives

```text
σa=aq.                                                    (1.2)
```

The morphism `κ` is the full ray of `P(y,t)`.  If `u` were a larger full
ray and `κ` a positive source or target endpoint layer of `u`, multiplying
by `a` and using `(1.2)` would express the first parameter
`q=κa` as a product containing at least two radical corner factors.  This
contradicts its valuation one.

We also record that `dλ` is the full ray of `P(z,y)`.  It is nonzero because

```text
c(dλ)b=Gρ.
```

If it were a positive source layer `τⁱe` of a full ray `e`, then `eb`
would be a proper layer `dρʲ`, `j≥1`, and the additional source radical
would put `(dλ)b` strictly below `dρ`; but `(dλ)b=dρ`.  If it were a
positive target layer `e qⁱ`, bitransit transport `qⁱb=bρⁱ` gives the
same contradiction.  Thus `dλ` is full.

## 2. The last selected object in a factorization of `κ`

Assume `κ` is not a relative arrow and choose a stable relative path for it.
Let `v` be the last selected object before the final arrival at `t`.  There
are four possibilities.

- If `v=t`, fullness is contradicted by a positive target endoray.
- If `v=y`, fullness makes the preceding endomorphism a unit, so the final
  factor itself is `κ`; this is the desired relative arrow.
- Suppose `v=x`.  Write the preceding ray as `bρⁱ`, using bitransitivity
  of `b`, and write the final factor as `φ:x→t`.  From
  `κa=bλ` and cancellation of `b` one gets

  ```text
  ρⁱφa=λ.
  ```

  Multiplying by `b` gives

  ```text
  ρ=ρⁱφG.                                                (2.1)
  ```

  The corner endoray `φG` is radical.  Valuation in `(2.1)` forces
  `i=0` and `φG=ρ`, making the target parameter factor through the source
  `t`.  This is excluded by Claim 66.
- Suppose `v=z`.  Write `κ=ηφ` with `φ:z→t` and put
  `w=φa:z→y`; it is nonzero because `q=κa`.  Since `dλ` is full,
  endpoint control writes `w` either as a source layer `θdλ` or as a
  target layer `dλqʲ`, with unit cases allowed.  In the first case,

  ```text
  bλ=q=ηθdλ
  ```

  and cancellation of `λ` factors the relative arrow `b` through `d`.
  The case `j=0` in the second form does the same.  If `j≥1`, then

  ```text
  q=(ηdλ)qʲ
  ```

  has corner valuation at least two, impossible.

Only `v=y` survives, so `κ` is a relative arrow.

## Canonical implications

- The four-object relative quiver now contains the six arrows
  `a,b,c,d,λ,κ` and the relations `ab=cd`, `λb=ρ`,
  `bλ=κa=q`, `aκ=σ`.
- Both arrows `a,b` on one contour arm are bitransit.
- The next local question is whether the two reverse arrows compose to zero;
  after that, supplementary arrows and long arms can be treated separately.
