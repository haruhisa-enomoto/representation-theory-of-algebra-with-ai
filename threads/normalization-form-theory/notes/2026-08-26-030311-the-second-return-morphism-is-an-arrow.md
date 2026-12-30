# The second return morphism is an arrow

Date: 2026-08-26T03:03:11+09:00
Agent: codex
Status: proved/agent

## Result

In the no-target-loop simple diamond of claims 50--52, the morphism
`kappa:y->t` satisfying

```text
q=kappa a=b lambda                                      (153.1)
```

is a relative quiver arrow.  Thus the clean diamond has both reverse arrows

```text
x --lambda--> y --kappa--> t.
```

The proof is only endpoint valuation and cancellation.  It does not use the
classical two-point list or a new affine occurrence.  Products are written
left-to-right.

## 1. The return morphism is full

Put

```text
s=a kappa in M(t,t).
```

Then

```text
s mu=a kappa a b=a q b=mu p !=0.                       (153.2)
```

As in claims 50 and 52, `(153.2)` makes `mu` bitransit and makes `s` the
first radical parameter at `t`.  Moreover associativity gives

```text
s a=a q,                                                (153.3)
```

so `a` is bitransit.

Now let `u` be the full generator of `M(y,t)`.  If `kappa` were a proper
endpoint descendant of `u`, endpoint-chain control would give, up to units,

```text
kappa=q^i u                 or                 kappa=u s^i
```

for some `i>=1`.  Multiplying by `a` and using `(153.3)` in the second case
would express the first parameter `q=kappa a` as `q^i(ua)` or `(ua)q^i`.
The nonzero endomorphism `ua` is radical, so either expression has corner
valuation at least two.  This is impossible.  Hence `kappa` is full.

## 2. Its stable path has length one

Choose a stable quiver path for `kappa` and write its last arrow as

```text
kappa=eta phi,              phi:v->t.                  (153.4)
```

There are four possible objects `v`.

### 2.1. The easy endpoints

If `v=t`, `(153.4)` makes `kappa` a proper target-radical descendant,
contrary to fullness.  If `v=y`, fullness makes the prefix `eta` a unit, so
`kappa=phi` is an arrow.

### 2.2. The path cannot arrive from `x`

Suppose `v=x`.  Since `b` is the full bitransit generator of `M(y,x)`, write

```text
eta=b p^i,              i>=0.
```

Cancel `b` from `(153.1)` and `(153.4)` to obtain

```text
lambda=p^i phi a.
```

After multiplication by `b`, this becomes

```text
p=p^i phi mu.                                           (153.5)
```

The nonzero corner endomorphism `phi mu` is radical.  If the valuation on the
right of `(153.5)` exceeds one, `(153.5)` is impossible.  The only remaining
valuation is `i=0` and `phi mu=p`, but then the first target parameter `p`
factors through `t`, contrary to claim 50.

### 2.3. The path cannot arrive from `z`

Suppose `v=z` and put `w=phi a`.  This ray is nonzero because
`q=eta w`.  Claim 51 says that `d lambda` is the full generator of `M(z,y)`.
Endpoint-chain control therefore writes a ray below it in one of the forms

```text
w=theta d lambda             or             w=d lambda q^j,
```

where `theta` is an endomorphism of `z` and `j>=0` (unit cases included).
In the first form, cancellation of `lambda` from

```text
b lambda=q=eta theta d lambda
```

factors the arrow `b` through `z`.  The case `j=0` in the second form does
the same.  If `j>=1`, then

```text
q=(eta d lambda)q^j.
```

The parenthesized nonzero endomorphism of `y` is radical, so the right side
has `q`-valuation at least two.  This is again impossible.

Thus only `v=y` survives in `(153.4)`, and `kappa` is an arrow.

## Canonical implications

- The forced clean-diamond subquiver now contains all six arrows
  `a,b,g,d,lambda,kappa`.
- The first corner parameters are `p=lambda b`, `q=b lambda=kappa a`, and
  `s=a kappa`; both `a` and `b` are bitransit.
- It remains to prove `lambda kappa=0`, exclude supplementary arrows, and
  identify the complete four-object relations.
