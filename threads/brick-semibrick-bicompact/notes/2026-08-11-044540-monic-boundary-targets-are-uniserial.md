# Monic boundary targets are uniserial

Date: 2026-08-11T04:45:40+09:00
Agent: codex

## Setup in the old heart

Work over an algebraically closed field. Let

```text
S=D,                         T=U[1]
```

be the positive and negative simples in a rank-two two-term
simple-minded heart `H`, and suppose

```text
Hom_A(U,S)=k f.
```

Simple-minded mutation gives an ordinary exact sequence

```text
0 -> U --g--> E --q--> Z -> 0,             E in Filt(S),  (1)
```

which rotates to the heart-exact sequence

```text
0 -> E --q--> Z -> T -> 0.                                (2)
```

Here `g` is the minimal left `Filt(S)`-approximation. Claims 39 and 41
give a unique relative top projection `p:E -> S`, a unique relative
socle inclusion `j:S -> E`, and

```text
Hom_H(E,S)=k p,                     pg=f.                  (3)
```

All objects and short exact sequences in `Filt_H(S)` are ordinary modules
and ordinary short exact sequences: this follows inductively because `S` is
concentrated in degree zero and a derived extension of two modules is its
usual module extension.

The connecting map obtained by applying `Hom_H(-,S)` to (2) sends `p`
to the nonzero extension class `f` in

```text
Ext^1_H(T,S)=Hom_A(U,S)=k f.
```

It follows that

```text
Hom_H(Z,S)=0.                                             (4)
```

Since `Hom_H(E,T)=0`, applying `Hom_H(-,T)` instead gives

```text
Hom_H(Z,T)=k.                                             (5)
```

Thus `Z` has simple top `T`. Moreover (4), followed inductively along an
`S`-filtration, gives

```text
Hom_H(Z,X)=0                   for every X in Filt(S).     (6)
```

In particular `Z` is a brick: an endomorphism is determined by its scalar
action on the simple top, and an endomorphism acting trivially there has
image in `E` and is zero by (6).

## A projective line inside every non-uniserial target

Assume that `E` is not uniserial in the one-simple length category
`Filt(S)`. Its subobject lattice then contains incomparable objects `X`
and `Y`. Put `I=X intersect Y`. The two nonzero objects `X/I` and `Y/I`
contain simple subobjects, and these give a semisimple subobject

```text
S direct-sum S  subset (X+Y)/I.
```

Its one-dimensional subobjects are parametrized by `P^1(k)`. Pulling
them back gives pairwise distinct subobjects

```text
I subset K_lambda subset X+Y subset E,    lambda in P^1(k),             (7)
```

all of the same `S`-length. Because `E` has simple top, every proper
subobject of `E` lies in its relative radical. In particular

```text
K_lambda subset rad_(Filt(S))(E)=ker p.                  (8)
```

Regard (7) as subobjects of `Z` through (2), and set

```text
C_lambda=Z/K_lambda.                                     (9)
```

If `m` is the common `S`-length of `E/K_lambda`, then `C_lambda` has
composition vector `m[S]+[T]` and simple top `T`. Give the two simples
the King weight

```text
theta(S)=-1,                        theta(T)=m.             (10)
```

Every proper nonzero subobject of `C_lambda` lies in its radical
`E/K_lambda`, so it is `S`-filtered and has strictly negative weight.
Consequently every `C_lambda` is `theta`-stable. Hence the distinct
isomorphism types among them are Hom-orthogonal bricks.

They are in fact pairwise nonisomorphic. By (6), every map
`Z -> C_mu` acting trivially on the top is zero, while the quotient map is
nonzero. Therefore

```text
Hom_H(Z,C_mu)=k.
```

An isomorphism `C_lambda -> C_mu`, composed with `Z -> C_lambda`, would
then be a scalar multiple of `Z -> C_mu`; its kernel would force
`K_lambda=K_mu`. This contradicts (7) when `lambda!=mu`.

## Returning from the heart to modules

It remains essential to show that this heart semibrick consists of ordinary
modules. Suppose that the boundary map `f:U -> S` is monic. Since
`K_lambda subset ker p`, the induced map

```text
g_lambda:U -> E/K_lambda                                (11)
```

is monic: if `g(u)` belongs to `K_lambda`, then
`f(u)=pg(u)=0`, hence `u=0`. Pushing (2) out along
`E -> E/K_lambda` identifies its middle term with

```text
C_lambda = Cone(g_lambda)=coker_A(g_lambda).              (12)
```

Thus all `C_lambda` are ordinary `A`-modules. Since `P^1(k)` is infinite,
they form an infinite semibrick in `mod A`.

The vector-space dual argument proves the companion statement: if the
right boundary map

```text
h=qj:S -> Z                                               (13)
```

is epic, then a non-uniserial `E` again produces an infinite semibrick,
now by kernels.

## Rank-two consequence

In a counterexample, (11)--(12) force `E` to be uniserial whenever the
left boundary `f` is monic. Dually, it is uniserial whenever the right
boundary `h` is epic. Every nonzero boundary map is monic or epic.
Therefore a non-uniserial mutation target can occur only in the remaining
orientation

```text
U ->> S >--> Z,                                           (14)
```

where the first map is epic and the second is monic. Since the three
bricks are distinct, (14) makes `S` a strict local minimum of their
ordinary dimensions.

Combining this with claim 42 removes the deeper-branching alternative on a
monic edge. A monic target of relative length at least four is uniserial,
but its successive self-extension directions must change so that it has no
global truncated-polynomial radical shift.

## Canonical implications

- A non-uniserial filtered target on a monic boundary produces a
  projective-line semibrick of stable quotient modules.
- Dually, a non-uniserial filtered target whose right boundary is epic
  produces an infinite semibrick of kernels.
- In a rank-two counterexample, non-uniserial mutation targets are confined
  to strict local minima; all monic-edge targets are uniserial.
