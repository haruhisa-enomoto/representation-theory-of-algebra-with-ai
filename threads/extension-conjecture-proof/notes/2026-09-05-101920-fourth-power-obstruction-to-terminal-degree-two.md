# Fourth-power nilpotence excludes terminal self-Ext degree two

Date: 2026-09-05T10:19:20+09:00
Agent: codex
Status: proved/agent

## Statement

Work over a field `k` of characteristic zero. Put

```text
D=k<<X,Y>>,       |X|=0,       |Y|=-1,       dY=X^2.
```

There is no morphism of complete augmented dg algebras in the homotopy
category

```text
k[t]/(t^4) -> D
```

which takes `t` to a nonzero multiple of `[X]` in `H^0(D)`.
Consequently, if a complete nonpositive augmented dg algebra `C` is
quasi-isomorphic to `D`, no representative in `C^0` of its nonzero
radical direction can have fourth power zero.

In the finite-dimensional-algebra campaign, this applies to the
single-interval terminal case `M=2` of Claims 78--81. Every representative
of that hypothetical loop direction has nilpotency index at least five.
This strengthens the nilpotency restriction in that particular branch;
the cubic-loop finite-return theorem in Claim 82 remains independently
stronger in its hypotheses on self-Ext.

## The two minimal models and their weights

The Koszul dual of `D` is the formal graded algebra

```text
H=k[u]/(u^3),       |u|=1.
```

Assign auxiliary weights `wt(u)=1`, `wt(X)=1`, and `wt(Y)=2`.
The signed calculation in the
[terminal-parity note](2026-09-05-091800-noncentral-derived-loop-actions-and-terminal-parity.md)
gives

```text
H(D)=k<X,eta>/(X^2, eta X+X eta),
eta=[XY-YX],       |eta|=-1,       wt(eta)=3.
```

In degree `-i`, its two cohomology weights are therefore `3i` and
`3i+1`. The same statement holds after word-length completion, because
the differential preserves weight and each fixed weight complex is finite.

Put `R=k[t]/(t^4)`. Its minimal A-infinity Yoneda algebra is

```text
T=Lambda(a) tensor k[b],       |a|=1,       |b|=2,
wt(a)=1,       wt(b)=4.
```

Besides the ordinary product, its sole higher operation is the fourfold
operation taking four copies of `a` to `b`, extended `k[b]`-multilinearly
and zero if any input has no `a` factor. This is the truncated-polynomial
example in Bernhard Keller, *A-infinity algebras, modules and functor
categories*, arXiv:math/0510508v3, `AinfProcICRA.tex` lines 693--706,
attributed there to Madsen. We use the suspended signs specified below.

The continuous bar dual `P=T^!` is a complete semifree dg resolution of
`R`. This follows from continuous Koszul biduality for the finite local
algebra `R`; the generator description is the dual bar construction.
For the completed construction, see Booth, *The derived deformation
theory of a point*, arXiv:2009.01590v2, `part1.tex` lines 691--739.
There is one generator in each nonpositive degree. Through degree minus
five their degrees and weights are

| Degree | 0 | -1 | -2 | -3 | -4 | -5 |
|---|---|---|---|---|---|---|
| Weight | 1 | 4 | 5 | 8 | 9 | 12 |

Writing the first generators as `z_0,z_1,z_2`, their differentials can be
normalized to

```text
dz_0=0,       dz_1=z_0^4,       dz_2=z_0z_1-z_1z_0.
```

The later differentials are homogeneous in weight and use only
generators of strictly higher degree. No explicit later differential is
needed: its dual is precisely the `b_2,b_4` identity used below.

## Why weight preservation loses no possible morphism

A proposed homotopy morphism `R->D` has a strict representative `P->D`.
After scaling `z_0`, its image has class `[X]`. Change the map by a
semifree homotopy so that `z_0` maps exactly to `X`. The difference
between the old image and `X` is a boundary in `D^0`; extension of this
homotopy over the remaining semifree generators gives the asserted
change. This is ordinary complete semifree lifting in characteristic
zero, as in the explicit generator adjustment in the
[cubic-loop proof](2026-09-05-095910-cubic-loop-forces-third-or-fourth-self-extension.md).

The image of `z_1` has differential `X^4`. Its component below weight
four is a cycle of degree minus one, and thus can only be
`lambda eta` in cohomology. The next differential forces

```text
[X,lambda eta]=2 lambda X eta
```

to be a boundary. Since `X eta!=0`, necessarily `lambda=0`.
Remove any remaining exact lower-weight part by a semifree homotopy.
The image of `z_1` now has weight at least four.

Inductively suppose the higher-degree generators already map to elements
of at least their prescribed weights. Since the differential preserves
weight, the part of the next image below its prescribed weight is a
cycle. For `i=2,3,4,5`, the prescribed weights `5,8,9,12` are strictly
less than `3i`, the smallest cohomology weight in `H^-i(D)`. Every such
lower-weight cycle is therefore exact and can be removed by a semifree
homotopy. Extend the homotopy over later generators; it fixes the
previously treated ones. Only finitely many weights are removed at each
of these five steps, so completion introduces no limiting issue.

Taking the component of exactly the prescribed weight now yields a
weight-preserving dg morphism on the prefix of `P` through degree minus
five. Dualizing, any original morphism would therefore supply a
weight-preserving A-infinity morphism `H->T` satisfying every identity
whose output in `T` has degree at most six. These are exactly the
identities used below. We do not assume that an arbitrary morphism was
weight preserving at the outset.

## Suspended conventions and the scalar identities

Write `sV=V[1]`, so `su` has degree zero and `s(u^2)` has degree one.
Denote them by the letters `0` and `1`. For a word `w`, write `|w|`
for its length and `r(w)` for the number of letters `1`.

The reduced suspended space of `T` has one basis element in every
degree `j>=0`: it is `s(a b^(j/2))` for even `j`, and
`s(b^((j+1)/2))` for odd `j`. In this basis,

```text
b_2(j,l)=0                         if j and l are both even,
b_2(j,l)=(-1)^(j+1)               otherwise,
b_4(j_1,j_2,j_3,j_4)=1            if all four j_i are even,
b_4(j_1,j_2,j_3,j_4)=0            otherwise.
```

The output suspended degree is the sum of input suspended degrees plus
one. A coderivation applied after a prefix carries the sign
`(-1)^(sum of suspended degrees in that prefix)`. For `H`, the only
nonzero reduced operation is `b_2(0,0)=-1`, with output the letter `1`.
These choices give square-zero bar coderivations; the verifier also
checks the target signs on all input parities in the only relevant
composition arities, three, five, and seven.

Let `f_w` be the coefficient of the morphism component on the word `w`.
Its output in `T` has degree `r(w)+1`. Matching the auxiliary weights
shows that a component of length `2q+1` can only be nonzero when
`r(w)=2q-1` or `2q`; all even-length components vanish. The linear
component is `f_0=1`, `f_1=0`.

For clarity define `E_w` to be the left side minus the right side of
`b_T F=F b_H`, projected to the suspended target generator, on input
word `w`. It is obtained as follows:

- Sum over two consecutive nonempty blocks, with the `b_2` coefficient
  above multiplying their two `f` coefficients.
- Sum over four consecutive nonempty blocks having even `r` in every
  block, multiplying their four `f` coefficients.
- For each adjacent `00`, subtract
  `(-1)^(r(prefix)+1) f_(word with that 00 replaced by 1)`.

Every `E_w` must be zero. This specifies each equation without relying
on a matrix elimination convention or a software output.

The length-four equations give all six possibly nonzero length-three
components in terms of two scalars `r,t`:

| Word | Component |
|---|---|
| 001 | `-(r+1)/2-t` |
| 010 | `-(r+1)/2` |
| 011 | `-(3r+1)/2-t` |
| 100 | `r+t` |
| 101 | `r` |
| 110 | `t` |

For example, the five nonzero equations on words of length four are

```text
f_001+f_010+f_100+1=0,
-f_001+f_011+f_101=0,
f_001-f_010+f_110=0,
f_010-f_011-f_100=0,
f_100-f_101-f_110=0.
```

They have rank four, so the table includes every solution.
Write `g_w` for a length-five component. Substitution of this table into
four length-six equations gives the exact identity

```text
E_000101+E_010001+E_010100+E_010101
    =-(3r^2-6r-1)/4.
```

All length-five components and the parameter `t` cancel. Hence

```text
p(r)=3r^2-6r-1=0.                                      (1)
```

The alternating word of length six also gives

```text
E_010101=-g_10101-r(r+1)/2=0.
```

On the alternating word of length eight, weight preservation eliminates
every length-seven component, and the equation becomes

```text
E_01010101=-(r+1)g_10101/2+r^2=0.
```

Using the previous equation gives

```text
r(r^2+6r+1)/4=0.
```

Its remainder modulo (1) is `(13r+2)/3`, so `13r+2=0`. Finally

```text
-169(3r^2-6r-1)+(39r-84)(13r+2)=1
```

contradicts the two required equations. This proves the nonexistence
statement over every characteristic-zero field, including algebraically
closed fields. Solving (1) alone would not have sufficed.

## Application to a finite-dimensional algebra

In Claim 78's terminal case `M=2`, Claim 81 and its proof identify the
complete derived quotient with `D`. Claim 27 supplies its strict model
`C` with `C^0=pAp` and degreewise-nilpotent augmentation ideal.
If a loop representative `x` in that corner satisfied `x^4=0`, it would
define a strict augmented morphism `k[t]/(t^4)->C`, `t|->x`.
Composing in the homotopy category with `C~=D` would give the forbidden
morphism. Thus every nonzero loop representative has `x^4!=0`.

This uses neither equality of the two derived loop actions nor a
zero-Euler assertion. The sign `eta X=-X eta` is essential in the
weight-normalization argument.

## Verification and the next obstruction

The [symbolic verification manifest](../../../results/extension-conjecture-proof/fourth-power-ainfinity-obstruction.md)
records the exact command, coefficient ring, SymPy version, and JSON
certificate. The program checks the suspended signs, the complete
length-three solution, the four-equation cancellation, and the final
polynomial identity. The argument above proves the general statement;
there is no numerical parameter search or finite-field extrapolation.

The same normalization cannot yet be asserted for `k[t]/(t^5)`.
Its relation generator has weight five, so its image may contain the
lower-weight cohomology class `X eta` of weight four. Unlike `eta`,
this class has zero commutator with `X` in cohomology. The next overlap
therefore does not eliminate its coefficient. This is a specific new
parameter to retain in a fifth-power attack, not evidence that such a
realization exists.

## Canonical implications

- Add the fourth-power homotopy-morphism obstruction as Claim 83.
- Raise the necessary nilpotency index in the `M=2` branch to five.
- Keep Claim 82's broader finite-return theorem and the full Extension
  target unchanged. The full conjecture and the `M=2` branch remain open.
