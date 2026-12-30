# Every loop class has the final-tail correction package

Date: 2026-08-10T07:42:27+09:00
Agent: codex
Type: universal reduction of a nonzero self-extension class to the exact final-tail package

## Statement

Let `A` be a finite-dimensional split basic algebra over any field, let
`J=rad(A)`, let `p` be primitive, and put `S=S_p`. Every nonzero class

```text
alpha in Ext_A^1(S,S)                                      (1)
```

determines an epimorphism

```text
lambda:pJ -> S,       K_alpha=ker(lambda).                 (2)
```

Choose `x in pJp` with `lambda(x)=1 in S`. Then

```text
pJ^2 subset K_alpha,       xK_alpha subset K_alpha,
x^2 in K_alpha,                                             (3)
```

and the pushout representing `alpha` is the literal quotient sequence

```text
0 -> S=pJ/K_alpha -> R_alpha=pA/K_alpha -> S -> 0.          (4)
```

Consequently claims 58--66 apply to every chosen nonzero loop class, with
no one-loop-local-quotient hypothesis. If total self-Ext is bounded and

```text
M=max{n:Ext_A^n(S,S)!=0},                                  (5)
```

then the resolution of `K_alpha` has a finite nonempty marked window whose
last `pA` occurs in degree `M-1`; the inclusion in (4) induces a full-rank
marked comparison with stably nonzero final-tail restriction

```text
Omega_A^(M+1)(S) -> Omega_A^M(K_alpha).                     (6)
```

After restriction to `Gamma=(1-p)A(1-p)`, (6) survives the relative
bridge-stable quotient and forces claim 66's corner dichotomy. The entire
reduction is characteristic-free.

## Classifying the self-extension

The beginning of the minimal projective resolution of the right simple is

```text
0 -> pJ -> pA -> S -> 0.                                   (7)
```

Applying `Hom_A(-,S)`, every map `pA->S` kills `pJ`, and projectivity of
`pA` therefore gives the standard identification

```text
Ext_A^1(S,S) ~= Hom_A(pJ,S).                               (8)
```

Let `lambda` represent the nonzero class (1). It is surjective because its
target is simple. Since `SJ=0`, it kills `pJ^2`. Also `S(1-p)=0`, so a
preimage of `1 in S` may be replaced by its right `p`-component. Thus one
can choose

```text
x in pJp,       lambda(x)=1.
```

In particular `x` is nonzero modulo `pJ^2p`, so it is a loop direction at
`p`.

The kernel `K_alpha` is a right submodule of `pJ` and contains `pJ^2`.
Because `x in pJp` and `K_alpha subset pJ`, multiplication gives

```text
xK_alpha subset pJ^2 subset K_alpha,
x^2 in pJ^2 subset K_alpha,
```

which proves (3). These are exactly the two ambient properties required by
claim 58.

To identify the middle term, push out (7) along `lambda`. The induced map
`pJ/K_alpha -> S` is an isomorphism, and the pushout identifies with
`pA/K_alpha`; explicitly its radical submodule is

```text
pJ/K_alpha ~= S
```

and its top is `pA/pJ~=S`. Under this identification the pushout sequence is
(4). It is nonsplit because its class is the chosen nonzero `alpha`.

## The finite marked window

If the minimal resolution of `K_alpha` were supported wholly away from
`p`, the maps furnished by (3),

```text
pA --x^2--> K_alpha,       K_alpha --x--> K_alpha,
```

would satisfy claim 58's hypotheses. Claim 57 would then force
`Ext_A^n(S,S)!=0` for every `n>=1`. Bounded self-Ext therefore forces at
least one marked projective in the resolution of `K_alpha`.

On the other hand, (4) and bounded self-Ext make
`Ext_A^n(R_alpha,S)` eventually zero. Dimension shifting through

```text
0 -> K_alpha -> pA -> R_alpha -> 0
```

gives

```text
Ext_A^n(K_alpha,S) ~= Ext_A^(n+1)(R_alpha,S)       (n>=1), (9)
```

so the marked support is finite. This proves the universal version of
claim 59.

## The exact last degree and stable comparison

Claim 4 gives `M>=2`. In the long exact sequence of (4), maximality of `M`
makes

```text
Ext_A^M(R_alpha,S) ->> Ext_A^M(S,S),                       (10)
```

while `Ext_A^n(R_alpha,S)=0` for `n>M`. Equation (9) therefore puts the
last marked projective of the resolution of `K_alpha` exactly in degree
`M-1`.

Lift the inclusion `S->R_alpha` in (4) to minimal resolutions. Since the
resolution of `R_alpha` starts with `pA` and then the shifted resolution of
`K_alpha`, its degree-`M` map has the form

```text
P_M^S -> Q_(M-1)^(K_alpha).
```

The marked top block is dual to (10), hence has full column rank and can be
put into identity-block form. Restricting to kernels gives (6), between two
tails whose later projectives are supported wholly away from `p`.

Claims 62--63 use only this unit block and the exact syzygy sequences.
Claim 64 applies directly to (4): if (6) factored through a projective,
`alpha` would become a split epimorphism in the singularity category and
all powers `alpha^n` would be nonzero, contrary to bounded self-Ext. Thus
(6) is genuinely nonzero in the stable category. Claims 65--66 then apply
unchanged with

```text
f=1-p,       Y=Omega_A^M(K_alpha)f.
```

## Relation with the one-loop terminal layer

If the local quotient is `pA/pAfA~=k[t]/(t^d)` and `alpha` is the unique
loop class, take `lambda` to extract the coefficient of `t`. Its kernel is

```text
K_alpha={a in pA:x^(d-2)a in pAfA},
```

the terminal correction ideal constructed previously. Thus the
one-loop-terminal-layer theorem is the explicit unique-loop instance of
the present construction, rather than an additional hypothesis.

When `dim Ext_A^1(S,S)>1`, the construction supplies a correction ideal and
a stably surviving final-tail comparison for every nonzero projective loop
direction `[alpha]`. Any bounded counterexample must therefore realize
claim 66's corner defect simultaneously for this entire family.

The left-module version follows by passing to `A^op`.

## Canonical implications

- Claims 58--66 apply to every nonzero self-extension class of a simple,
  without a one-loop quotient assumption.
- Every chosen loop direction has its own correction ideal
  `K_alpha=ker(p rad(A)->S_p)` and exact final-tail comparison.
- A bounded counterexample must support the resulting corner obstruction
  for every point of the projective self-extension space.
