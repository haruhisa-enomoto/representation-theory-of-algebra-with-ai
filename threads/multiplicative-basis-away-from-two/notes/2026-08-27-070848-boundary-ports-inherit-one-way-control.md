# Boundary ports inherit one-way contour control

Date: 2026-08-27T07:08:48+09:00
Agent: codex
Status: proved/agent

## Statement

Let

```text
r=pα:t→x                                                   (0.1)
```

be a full ray, where `α:y→x` is the terminal arrow of a simple stable
path and `p:t→y` is its nonempty full prefix.  Suppose `r` is controlled by
its target, its first target descendant survives,

```text
rρ≠0,                                                     (0.2)
```

and `r` is not controlled by its source.  Then `α` is controlled by its
target.

Dually, if a full ray is source-controlled but not target-controlled and
its first source descendant survives, every initial arrow on a simple
segment-full representative is source-controlled.

Consequently, if one quiver arrow is simultaneously a terminal correction
port of a target-only residual contour and an initial correction port of a
source-only residual contour, that arrow is bitransit.

## Proof

Assume that `α` is not target-controlled.  Claim 1 then makes it
source-controlled.  Let `τ` generate the radical of the middle corner at
`y`.  Since `(0.2)` implies `αρ≠0`, endpoint transport has the form

```text
αρ=τᑫα                                                   (1.1)
```

up to same-ray units, for some `q≥1`.  If `q=1`, the image of the target
parameter `ρ` generates the effective endpoint algebra of `α`, so the
target also controls `α`.  This contradicts the assumption.  Hence

```text
q≥2.                                                      (1.2)
```

Suppose first that `p` were source-controlled.  Then every surviving target
action on `p` is represented at the source, so for a positive source-corner
ray `σᵐ` one has

```text
pτᑫ=σᵐp.
```

Using `(1.1)` gives

```text
rρ=pαρ=pτᑫα=σᵐr.                                        (1.3)
```

But `rρ` is the first layer in the effective target-controlled module of
`r`.  Equation `(1.3)` says that the source action hits its radical
generator; hence the source endpoint map is onto and also controls `r`.
This contradicts the hypothesis on `r`.

Therefore `p` is not source-controlled.  Claim 1 makes it target-controlled,
so `p,α` are an inward one-way pair at `y`.  Claim 28 gives

```text
pτ²=0                 or                 τ²α=0.           (1.4)
```

On the other hand,

```text
0≠rρ=pτᑫα
```

and `q≥2` force both factors in `(1.4)` to be nonzero.  This contradiction
proves that `α` is target-controlled.

The source statement is the left--right dual.  For the final assertion,
apply the target statement to the first contour and the source statement to
the second.  The shared arrow is controlled at both endpoints, which is the
definition of bitransit.

## Canonical implications

- Fixed-orientation residual contours have no hidden ramified boundary
  port: their correction arrows inherit the same one-way control.
- A physical arrow joining a target-only row to a source-only row transports
  units isomorphically by Claim 11.
- Any remaining orientation choice comes only from a contour whose common
  full ray is already bitransit; those rows may be oriented at either
  endpoint in the global incidence argument.
