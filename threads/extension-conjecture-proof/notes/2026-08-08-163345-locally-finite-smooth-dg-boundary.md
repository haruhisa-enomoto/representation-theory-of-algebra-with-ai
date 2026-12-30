# The smooth local dg boundary is already cohomologically locally finite

Date: 2026-08-08T16:33:45+09:00
Agent: codex
Type: proof and obstruction refinement

## Statement

Over any field `k`, consider the augmented connective dg algebra

```text
R=k<x,y>,             |x|=0,       |y|=-1,
d(x)=0,               d(y)=x^2.
```

Then all of the following hold:

```text
H^0(R)=k[x]/(x^2),
dim_k H^(-n)(R)=2                         for every n>=1,
k is perfect as an R-module.
```

In particular `R` has finite dg global dimension, finite-dimensional local
nonsemisimple `H^0`, and finite-dimensional cohomology in every degree. Thus
cohomological local finiteness does not repair the abstract dg no-loop
statement. What `R` does not satisfy is claim 27's strict Artinian condition:

```text
x^r is a nonzero element of R^0 for every r>=1.
```

The augmentation ideal is therefore not nilpotent in chain degree zero. This
sharpens the boundary around claim 27: strict chain-level degreewise
nilpotence, not local finiteness of cohomology, is the first property in the
current reduction that excludes the standard smooth countermodel.

## Finite residue resolution

Let `I=ker(R->k)`. Every nonempty word in `x,y` begins uniquely in `x` or
`y`, so, as a graded right module,

```text
I=(k u + k v) tensor_k R,       |u|=0,       |v|=-1,
u |-> x,                         v |-> y.
```

The differential is

```text
d(u)=0,                 d(v)=u x.
```

Hence `I` is a two-cell semifree right `R`-module. The exact augmentation
sequence

```text
0 -> I -> R -> k -> 0
```

therefore gives a three-cell semifree model of `k`; in particular `k` is
perfect. Since `H^0(R)` is local, Kostas's simple-residue formula then gives
finite dg global dimension. The latter implication is also the purpose for
which this example is cited at arXiv:2604.13698v1, `main__1_.tex` lines
743--748.

## Exact cohomology dimensions

Let

```text
E=k[a]/(a^3),             |a|=1,       d(a)=0.
```

The reduced graded dual coalgebra has basis dual to `a,a^2`, and its only
nonzero reduced coproduct sends the dual of `a^2` to the tensor square of the
dual of `a`. Its cobar algebra is exactly `R`: the two desuspended dual
generators are `x,y`, and the cobar differential is `d(y)=x^2`. Therefore

```text
H^*(R)=Ext_E^*(k,k)
```

with the cohomological degree obtained from the internal grading of the
minimal semifree resolution below.

A minimal semifree right `E`-resolution of `k` has basis `e_i` for `i>=0`,

```text
|e_(2m)|=|e_(2m+1)|=m,
d(e_(2m+1))=e_(2m) a,
d(e_(2m+2))=e_(2m+1) a^2.
```

Exactness is the alternating kernel identity

```text
ker(-a)=im(-a^2),          ker(-a^2)=im(-a)
```

in `k[a]/(a^3)`. Applying `Hom_E(-,k)` kills every differential. The duals
of `e_0,e_1` give two classes in degree zero, while the duals of
`e_(2n),e_(2n+1)` give two classes in degree `-n` for each `n>=1`. The
degree-zero multiplication identifies the first two classes with
`k[x]/(x^2)`, proving the displayed cohomology calculation.

## Consequence for the active route

The following successively stronger hypotheses are now separated:

```text
finite dg global dimension + local nonsemisimple H^0             false
+ cohomological local finiteness                                 still false
+ a strict model with degreewise-nilpotent augmentation ideal    open
+ the Morita-context word model coming from finite A             EC target
```

The first two lines are refuted by `R`; claim 27 supplies the third and fourth
lines for an ordinary finite-dimensional idempotent realization. Any use of
local-DG Auslander--Buchsbaum--Serre theory that assumes bounded total
cohomology still misses exactly the unbounded, locally finite tail exhibited
here.

## Canonical implications

- A finite dg global dimension theorem cannot be strengthened to the needed
  no-loop conclusion merely by assuming every cohomology group is finite.
- The strict chain-degree nilpotence in claim 27 is genuinely stronger than
  all cohomological finiteness presently available for the derived quotient.
