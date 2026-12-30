# The natural loop-square ideal forces a marked correction syzygy

Date: 2026-08-10T06:16:12+09:00
Agent: codex
Type: canonical correction-ideal dichotomy

## Statement

Let `A` be a finite-dimensional split basic algebra over any field, let
`p` be primitive, put `f=1-p`, and work with right modules. Let

```text
I=pAfA subset pA.                                      (1)
```

Suppose a loop arrow `x in pJp \ pJ^2p` satisfies

```text
x^2 in I.                                              (2)
```

Then at least one of the following conclusions holds:

1. `Ext_A^n(S_p,S_p)!=0` for every `n>=1`;
2. the minimal projective resolution of the right ideal `I` contains a
   copy of `pA` in some degree.

Equivalently, if the resolution of `I` is supported entirely on
complementary vertices, the Extension Conjecture holds for `S_p` in every
positive degree. Thus any bounded counterexample in the dual-numbers local
quotient case forces a marked projective inside the canonical correction
ideal's resolution.

The result is characteristic-free.

## The canonical stable correction module

The right ideal `I` is preserved by left multiplication by `x`:

```text
alpha:I->I,       alpha(y)=xy.                         (3)
```

Condition (2) also defines a right `A`-linear map

```text
beta:pA->I,       beta(p)=x^2.                         (4)
```

Let

```text
... -> Q_1 -> Q_0 --q--> I -> 0                       (5)
```

be the minimal projective resolution. Suppose its projectives are all
supported away from `p`. Since `pA` and `Q_0` are projective, lift (4) and
(3) to maps

```text
v:pA->Q_0,       W:Q_0->Q_0                           (6)
```

with

```text
qv=beta,       qW=alpha q.                             (7)
```

Composing with the inclusion `I subset pA`, equations (4) and (7) are
exactly

```text
x^2=qv,       xq=qW.                                   (8)
```

Here and in (8), `q` denotes the row of paths in `pAfA` representing the
projective cover followed by the inclusion into `pA`.

Claim 57 applies to (5)--(8), because the entire resolution is supported
away from `p`. It gives

```text
Ext_A^n(S_p,S_p)!=0                    for every n>=1. (9)
```

This proves the dichotomy by contraposition.

The left-module statement follows by passing to `A^op`.

## Relation to the local quotient

Let `B=A/AfA`. In the one-loop dual-numbers stratum, choose `x` lifting the
radical generator of `pBp~=k[t]/(t^2)`. Then `x^2` maps to zero in `B`, so

```text
x^2 in pAfAp subset pAfA=I.                            (10)
```

Thus the theorem applies canonically; no auxiliary periodic corner or
chosen factorization of `x^2` is needed. The correction module is simply
the marked row of the idempotent ideal itself.

## Boundary exposed

Claims 56--57 eliminate every correction resolution that remains on the
complementary vertices. The only surviving dual-numbers case forces `pA`
to occur somewhere in the minimal resolution of `pAfA`.

That occurrence is already a marked return for the correction ideal, but it
is not yet automatically a marked return for the simple `S_p`: the exact
sequence

```text
0 -> pAfA -> pA -> pA/pAfA -> 0
```

and the finite loop-power filtration of the quotient can still carry
connecting-map cancellation. Transporting the forced marked correction
syzygy through this particular quotient is now the remaining ancestry
problem. It is a sharper version of claims 9--13's loop-power cancellation
boundary.

## Canonical implications

- In the dual-numbers local quotient case, the canonical `x`-stable
  correction module is `pAfA`; no rank-one or projective bridge choice is
  required.
- A bounded counterexample forces a marked projective in the minimal
  resolution of `pAfA`.
- The live obstruction is transport across `pAfA -> pA`, not an
  away-supported relation tower or a failure of matrix coherence.
