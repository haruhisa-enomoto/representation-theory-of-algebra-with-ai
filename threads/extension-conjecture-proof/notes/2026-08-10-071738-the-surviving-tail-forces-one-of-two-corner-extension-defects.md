# The surviving tail forces one of two corner extension defects

Date: 2026-08-10T07:17:38+09:00
Agent: codex
Type: exact corner dichotomy after stable tail survival

## Statement

Retain the bounded right-module dual-numbers setup of claims 61 and 65. Put

```text
Gamma=fAf,       U=pAf,       V=fAp,
X=Omega_A^(M+1)(S_p)f,
Z=Omega_A^M(S_p)f,
Y=Omega_A^M(pAfA)f.                                   (1)
```

If `b` is the multiplicity of `pA` in `P_M^S`, restriction of the final
syzygy sequence gives

```text
0 -> X --a--> U^b direct-sum P -> Z -> 0,             (2)
```

where `P` is projective over `Gamma`. Let

```text
theta_Y:Y tensor_Gamma V -> Hom_Gamma(U,Y)            (3)
```

be the reverse-bridge contraction map

```text
theta_Y(sum_j y_j tensor v_j)(u)=sum_j y_j(v_j u).    (4)
```

Let `gamma:X->Y` represent claim 61's final tail map at the corner. Then at
least one of the following holds:

1. the extension obstruction is nonzero,

   ```text
   delta(gamma)!=0 in Ext_Gamma^1(Z,Y);                (5)
   ```

2. `gamma` extends across (2), but for every extension

   ```text
   h:U^b direct-sum P -> Y,
   ```

   at least one component of `h|U^b` lies outside `im(theta_Y)`.

Consequently a bounded counterexample necessarily satisfies

```text
Ext_Gamma^1(Z,Y)!=0
    or
theta_Y is not surjective.                             (6)
```

Equivalently, either the final comparison has a genuine corner extension
obstruction, or the reverse Morita pairing fails to supply all maps from the
outgoing bridge `pAf` to the correction tail. In particular, simultaneous
vanishing of `Ext_Gamma^1(Z,Y)` and surjectivity of `theta_Y` rules out a
bounded pattern. This is characteristic-free.

## The restricted final syzygy sequence

Write

```text
P_M^S=(pA)^b direct-sum C,       C in add(fA).         (7)
```

The defining exact sequence is

```text
0 -> Omega_A^(M+1)(S_p) -> P_M^S
  -> Omega_A^M(S_p) -> 0.                              (8)
```

Multiplication by `f` is exact. Since

```text
(pA)f=U,       Cf in proj-Gamma,
```

restriction of (8) is exactly (2).

Apply `Hom_Gamma(-,Y)` to (2). The connecting map sends `gamma` to

```text
delta(gamma) in Ext_Gamma^1(Z,Y),                     (9)
```

and exactness says that (9) vanishes precisely when `gamma` extends to a
map `h` on the middle term of (2).

## An extendable bridge-valued map would be ambient-projective

Assume `delta(gamma)=0` and choose an extension

```text
h=(h_U,h_P):U^b direct-sum P -> Y.                    (10)
```

If every component of `h_U` belongs to `im(theta_Y)`, then the composite

```text
X --a--> U^b direct-sum P --h--> Y                    (11)
```

is a sum of two kinds of maps:

- the `P`-part factors through a projective `Gamma`-module;
- every `U`-part is a contraction through `U=pAf` and `V=fAp` of the form
  recorded in claim 65.

Thus (11) belongs to

```text
P_Gamma(X,Y)+C_p(X,Y).                                (12)
```

But (11) is `gamma`, while claim 65 proves that the canonical `gamma` does
not belong to (12). Therefore every extension (10) has a component outside
`im(theta_Y)`. This proves the dichotomy and (6).

## Boundary exposed

The earlier ambient projective-target defects have now been replaced by two
intrinsic finite-corner defects with exact modules and degrees:

```text
Ext_Gamma^1(Omega_A^M(S_p)f,Omega_A^M(pAfA)f),
coker(Y tensor_Gamma fAp -> Hom_Gamma(pAf,Y)).         (13)
```

The second is not ordinary nonprojectivity of `pAf`. It measures failure of
a `Gamma`-map `pAf->Y` to extend, through the Morita context, to an ambient
map `pA->Y tensor_Gamma fA`. The first measures failure to extend the final
tail comparison across the actual last restricted projective.

Neither group vanishes for formal reasons over an arbitrary Artin corner.
The next viable theorem must use the fact that `Y` is the last tail of the
`x`-stable ideal `pAfA` to kill one defect and then use the opposite-tail or
Tor-orthogonality package to kill the other. A generic stable-category or
projective-target pairing has no further leverage.

The left-module version follows by passing to `A^op`.

## Canonical implications

- A bounded dual-numbers pattern forces the exact corner dichotomy (5)--(6).
- Vanishing of the corner `Ext^1` and surjectivity of the reverse-pairing map
  together imply Extension at the marked simple.
- The remaining stable comparison obstruction is intrinsic to `fAf` and
  the two finite bridge modules.
