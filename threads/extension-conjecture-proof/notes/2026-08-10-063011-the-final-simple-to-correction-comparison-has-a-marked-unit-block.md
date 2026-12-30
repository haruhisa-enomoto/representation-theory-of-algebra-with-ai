# The final simple-to-correction comparison has a marked unit block

Date: 2026-08-10T06:30:11+09:00
Agent: codex
Type: chain-level final-tail comparison

## Statement

Retain claim 60's bounded right-module dual-numbers setup. Put

```text
I=pA(1-p)A,       R=pA/I,
M=max{n:Ext_A^n(S_p,S_p)!=0}.                          (1)
```

Let `P_bullet^S`, `P_bullet^R`, and `Q_bullet^I` be the minimal projective
resolutions of `S_p`, `R`, and `I`. The radical inclusion

```text
i:S_p -> R                                              (2)
```

lifts to a chain map

```text
F_bullet:P_bullet^S -> P_bullet^R.                     (3)
```

The resolution of `R` begins with `pA->R` and has kernel `I`, so it can be
chosen with

```text
P_n^R=Q_(n-1)^I                         for n>=1.      (4)
```

At degree `M`, the marked block of

```text
F_M:P_M^S -> P_M^R=Q_(M-1)^I                           (5)
```

has full column rank equal to the multiplicity of `pA` in `P_M^S`. After
changing marked projective bases, that block contains an identity matrix.

Moreover, `F_M` restricts to the canonical tail map

```text
bar(F):X_S -> X_I,
X_S=Omega_A^(M+1)(S_p),       X_I=Omega_A^M(I),        (6)
```

and both source and target have wholly complementary minimal projective
resolutions. Thus the remaining cancellation happens only when the marked
unit comparison (5) is restricted to the next syzygies.

## Surjectivity on the final Ext group

The dual-numbers sequence is

```text
0 -> S_p --i--> R -> S_p -> 0.                         (7)
```

Applying `Hom_A(-,S_p)` and using
`Ext_A^(M+1)(S_p,S_p)=0` gives the surjection

```text
i^*:Ext_A^M(R,S_p) ->> Ext_A^M(S_p,S_p).              (8)
```

Because the resolutions are minimal and `A` is split basic,

```text
Ext_A^M(R,S_p)=Hom_A(P_M^R,S_p),
Ext_A^M(S_p,S_p)=Hom_A(P_M^S,S_p).                    (9)
```

The map (8) is precomposition with `F_M`. On the marked projective tops it
is therefore the linear dual of the marked block of (5). Surjectivity of
(8) says exactly that this block has full column rank. Elementary changes
of bases among the marked summands put it in the form

```text
[ I ]
[ 0 ],                                                  (10)
```

modulo the radical. Lifting those base changes to projective automorphisms
gives the asserted marked unit block over `pAp`.

In particular, claim 60's inequality between the final multiplicities is
refined to

```text
mult_(pA)(Q_(M-1)^I)>=mult_(pA)(P_M^S),                (11)
```

with a canonical full-rank comparison rather than merely a dimension
count.

## Restriction to the exact final tails

The chain identity at degree `M` is

```text
d_M^R F_M=F_(M-1)d_M^S.                               (12)
```

Hence `F_M` carries `ker(d_M^S)` into `ker(d_M^R)`. By (4),

```text
ker(d_M^S)=Omega_A^(M+1)(S_p)=X_S,
ker(d_M^R)=Omega_A^(M+1)(R)=Omega_A^M(I)=X_I.          (13)
```

This proves (6). Claim 60 says that `P_M^S` and `Q_(M-1)^I` are the last
marked terms of their respective resolutions, so every projective after
(13) is supported away from `p`.

The left-module statement follows by passing to `A^op`.

## Boundary exposed

The last correction return is not merely aligned in degree with the last
simple return. The canonical comparison between them is a marked unit of
full rank. Any bounded counterexample must make this unit block disappear
completely upon intersection with the next syzygy `X_S`.

This is possible for arbitrary submodules of a projective: a unit ambient
map need not be injective or nonzero on a chosen radical submodule. The
remaining theorem must use that `X_S` and `X_I` are the actual final tails
of the two linked sequences (6)--(7), together with the `x`-stable matrix
structure of `I`. A support or rank argument alone is now exhausted.

## Canonical implications

- The final simple-to-correction comparison has a full-rank marked unit
  block.
- The exact tail map is `Omega^(M+1)(S_p)->Omega^M(I)` and both tails are
  permanently complementary.
- Closing the dual-numbers case is equivalent to proving that this specific
  unit comparison cannot vanish completely on the final simple syzygy while
  respecting the stabilized loop-square structure.
