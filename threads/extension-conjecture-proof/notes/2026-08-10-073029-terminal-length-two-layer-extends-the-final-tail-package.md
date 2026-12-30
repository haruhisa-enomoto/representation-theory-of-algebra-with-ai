# The terminal length-two layer extends the final-tail package

Date: 2026-08-10T07:30:29+09:00
Agent: codex
Type: one-loop reduction from arbitrary nilpotence index to the exact final-tail package

## Statement

Let `A` be a finite-dimensional split basic algebra, let `p` be primitive,
put `f=1-p` and

```text
I=pAfA.
```

Suppose that a loop lift `x in p rad(A)p` gives

```text
pA/I ~= B=k[t]/(t^d),       x+I |-> t,       d>=2.    (1)
```

Define the terminal length-two correction ideal

```text
K=ker(pA --x^(d-2)--> pA/I)
 ={a in pA : x^(d-2)a in I}.                          (2)
```

Then `K` is a right ideal satisfying

```text
I subset K,       xK subset K,       x^2 in K,        (3)
pA/K ~= t^(d-2)B ~= k[t]/(t^2)                       (4)
```

as right `A`-modules. Under (4) there is the canonical nonsplit sequence

```text
0 -> S_p -> pA/K -> S_p -> 0.                         (5)
```

Consequently every assertion in claims 58--66 that used the special
dual-numbers equality `I=pAfA` remains valid for an arbitrary one-loop
quotient after replacing `I` by `K`. In particular, if total self-Ext is
bounded and

```text
M=max{n:Ext_A^n(S_p,S_p)!=0},                         (6)
```

then:

1. the minimal projective resolution of `K` has a nonempty finite marked
   window;
2. its last `pA` occurs exactly in degree `M-1`;
3. the radical inclusion in (5) gives a full-rank marked comparison whose
   exact final-tail restriction is

   ```text
   Omega_A^(M+1)(S_p) -> Omega_A^M(K);                (7)
   ```

4. the map (7) is nonzero modulo every projective;
5. after restriction to `Gamma=fAf`, its representative survives the
   relative bridge-stable quotient of claim 65 and forces claim 66's exact
   corner dichotomy, with

   ```text
   Y=Omega_A^M(K)f.                                   (8)
   ```

Thus the final-tail obstruction is not confined to the local quotient
`k[t]/(t^2)`. It applies to every one-loop local quotient
`k[t]/(t^d)` by selecting its canonical terminal length-two layer. The
argument is characteristic-free.

## The terminal correction ideal

The map in (2) is the right `A`-module homomorphism

```text
a |-> x^(d-2)a+I.
```

Its image is the submodule `t^(d-2)B` of `B`. This submodule has basis
`t^(d-2),t^(d-1)`, radical `k t^(d-1)`, and radical square zero. Hence it
is the nonsplit length-two self-extension of `S_p`, proving (4)--(5).

The kernel is a right ideal. If `a in K`, then

```text
x^(d-2)(xa)=x(x^(d-2)a) in I,
```

because `xI subset I`; hence `xK subset K`. Finally

```text
x^(d-2)x^2=x^d in I,
```

so `x^2 in K`. For `d=2`, (2) gives `K=I`, recovering the previous
dual-numbers setup exactly.

## The marked correction window

Claims 56--58 only require a right submodule of `pA` which is stable under
left multiplication by `x` and contains `x^2`. If the minimal projective
resolution of `K` were wholly supported away from `p`, lift the maps

```text
pA --x^2--> K,       K --x--> K
```

to its projective cover. Claim 57 then supplies the all-degree marked
strand. Therefore bounded self-Ext forces at least one `pA` in the
resolution of `K`.

On the other hand, dimension shifting through

```text
0 -> K -> pA -> pA/K -> 0                             (9)
```

gives

```text
Ext_A^n(K,S_p)~=Ext_A^(n+1)(pA/K,S_p)       (n>=1).   (10)
```

The middle term in (5) has two `S_p` composition factors, so bounded
self-Ext makes the right side of (10) eventually zero. The marked window is
therefore finite and nonempty.

## The exact last degree and comparison

The loop forces `M>=2` by claim 4. Applying `Hom_A(-,S_p)` to (5), the
vanishing of `Ext_A^(M+1)(S_p,S_p)` gives a surjection

```text
Ext_A^M(pA/K,S_p) ->> Ext_A^M(S_p,S_p),               (11)
```

while the same long exact sequence makes
`Ext_A^n(pA/K,S_p)=0` for `n>M`. Equations (10)--(11) show that the last
marked projective in the resolution of `K` occurs exactly in degree `M-1`.

Lift the radical inclusion in (5) to the minimal resolutions. The resolution
of `pA/K` is `pA` followed by the shifted resolution of `K`, so the
degree-`M` comparison is

```text
P_M^S -> Q_(M-1)^K.                                   (12)
```

Surjectivity in (11) makes the marked top block of (12) full column rank,
exactly as in claim 61. Restriction to kernels is (7), and both subsequent
resolutions are wholly complementary.

Claims 62--63 depend only on this unit block and the two exact syzygy
sequences, so their radical-termination and projective-target conclusions
hold with `K`. Claim 64 applies directly to the self-extension (5), and
shows under bounded self-Ext that (7) cannot factor through a projective.
Claims 65--66 then apply to the induced final tails after replacing their
old correction-tail variable by (8).

## Boundary exposed

The nilpotence index `d` is no longer a separate escape from the final-tail
route. Every one-loop quotient contains a canonical terminal dual-number
layer, and its preimage `K` retains precisely the two ambient properties
needed by the matrix-square theorem: `x`-stability and containment of
`x^2`.

What remains is uniform in `d`: eliminate claim 66's corner `Ext^1` defect
or failure of reverse-pairing surjectivity for the tail of `K`. The higher
layers of `B` may still affect the finite prefix leading to `K`, but they do
not change the exact last-degree alignment or stable survival of the final
comparison.

The left-module version follows by passing to `A^op`.

## Canonical implications

- Claims 58--66 apply to every one-loop quotient `k[t]/(t^d)`, not only
  `d=2`.
- The correct correction ideal is the kernel (2) of the terminal
  length-two layer.
- The last simple and correction tails remain separated by exactly one
  degree and connected by a stably nonzero full-rank comparison.
