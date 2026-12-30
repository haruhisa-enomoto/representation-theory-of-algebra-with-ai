# The zero-Euler Koszul model still misses strict Artinianity

Date: 2026-08-08T17:32:22+09:00
Agent: codex
Type: proof and literature-boundary audit

## Statement

Over any field, consider the augmented connective dg algebra

```text
R_4=k<x,y,z>,       |x|=0, |y|=-1, |z|=-2,
d(x)=0,             d(y)=x^2,       d(z)=xy-yx.
```

Then

```text
H^0(R_4)=k[x]/(x^2),
k is perfect over R_4,
dim_k Ext^i_(R_4)(k,k)=1             for 0<=i<=3,
Ext^i_(R_4)(k,k)=0                   for i>3.
```

In particular the residue has Euler characteristic

```text
1-1+1-1=0.
```

The cohomology of `R_4` is locally finite but unbounded: with the usual
cobar sign convention, `R_4` is the cobar algebra of the graded dual of

```text
E=k[a]/(a^4),       |a|=1.
```

The minimal right `E`-resolution of `k` alternates multiplication by `a`
and `a^3`. Its two generators in each pair have internal degrees `2m`.
Consequently

```text
dim_k H^0(R_4)=2,
dim_k H^(-2m)(R_4)=2                for m>=1,
H^(-2m-1)(R_4)=0.
```

Thus finite dg global dimension, local nonsemisimple `H^0`, cohomological
local finiteness, and even the exact zero-Euler pattern forced by claim 2
still do not imply a dg no-loop theorem. The model escapes claim 27 because
`x^r` is nonzero in chain degree zero for every `r`.

## Four-cell residue resolution

Let `I=ker(R_4->k)`. Every nonempty word begins uniquely in `x`, `y`, or
`z`, so `I` is free as a graded right module on generators `u,v,w` mapping
to `x,y,z`. Give this free module the differential

```text
d(u)=0,       d(v)=u x,       d(w)=u y-v x.
```

The resulting map to `I` is an isomorphism of dg modules. The augmentation
triangle therefore gives a four-cell semifree resolution of `k`. All three
displayed differential coefficients belong to the augmentation ideal, so
applying `Hom_(R_4)(-,k)` gives zero differential and one class in each of
degrees `0,1,2,3`. This proves the self-Ext and Euler assertions directly.

The cobar description proves cohomological local finiteness and the more
precise cohomology calculation. For the alternating resolution, if
`e_0,e_1,...` is its semibasis, then

```text
|e_(2m)|=|e_(2m+1)|=2m.
```

Applying `Hom_E(-,k)` yields the displayed two classes in every even
nonpositive degree of the cobar cohomology.

## What Koszul and Postnikov theory does not supply

Booth proves that every cohomologically locally finite nonpositive dg
algebra with local `H^0` is quasi-isomorphic to its double Koszul dual. His
actual strictification is pro-Artinian: the algebra is quasi-isomorphic to
an inverse limit of a pro-system, and he explicitly warns that the next
Postnikov truncation and the pro-Artinian homotopy pullback used to model it
need not be Artinian local dg algebras.
See arXiv:1810.10060v3, `dqdefm.tex` lines 343--368, 468--483.

Likewise, the locally finite Koszul correspondence identifies

```text
fd(Q) ~= perf(Q^!),       perf(Q) ~= fd(Q^!),
```

only up to quasi-equivalence. Its finite-dimensional/smooth strengthening
starts with a *proper* connective algebra. See arXiv:2603.03122v2,
`main.tex` lines 1160--1197 and 1220--1253.

For a hypothetical bounded Extension pattern, claim 23 says that the
idempotent derived quotient `Q` is necessarily nonproper: its negative
cohomology is nonzero in infinitely many degrees. Hence the proper
smooth/local realization theorem cannot be applied to `Q`. Nor does the
pro-Artinian double-dual theorem replace claim 27's chosen corner model by a
single strict model whose augmentation powers vanish in each chain degree;
that chain-level property is not invariant under quasi-isomorphism.

The tempting finite-state model obtained from translation-invariant maps on
the alternating `a,a^3` resolution illustrates the same boundary: it sees
the periodic completion and therefore Tate classes. Restoring the ordinary
resolution requires the bottom boundary, which is precisely the part lost
by translation invariance. This observation is diagnostic only; the proved
countermodel above and the cited theorem scopes are the load-bearing facts.

## Exact surviving target

The generic local-DG statement is now exhausted even after adding the
characteristic-zero Euler condition. A closing theorem must use the strict
ordinary-algebra realization from claim 27, or the still stronger two-sided
Morita-context packet from claim 26:

```text
finite dg global dimension
+ zero residue Euler characteristic
+ local nonsemisimple H^0
+ cohomological local finiteness                 insufficient;

+ a chosen degreewise-nilpotent Artinian corner model     still open.
```

The proper/smooth one-simple theorem is not a shortcut: deriving properness
of the quotient would already be the decisive missing step.

## Canonical implications

- The zero-Euler Pagoda boundary occurs already among elementary locally
  finite dg models; Euler zero does not strengthen claim 28 into a
  no-loop theorem.
- Double Koszul duality and Postnikov pro-Artinian strictification do not
  preserve or manufacture claim 27's strict degreewise-nilpotence property.
- Any continuation of the abstract dg route must use the chosen Artinian
  corner model itself, not merely its quasi-isomorphism class.
