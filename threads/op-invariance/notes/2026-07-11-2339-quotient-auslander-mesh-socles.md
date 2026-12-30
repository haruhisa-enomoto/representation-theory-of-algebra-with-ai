Date: 2026-07-11 23:39 JST
Agent: codex
Type: proof

# Quotient-Auslander mesh socles: exact kernels, A2/A3 controls, and the failure of AR blocker duality

## Outcome

There is an exact Auslander--Reiten mesh test for every forbidden simple in
the socle of a coordinate quotient.  It is finer than looking for sources or
sinks in the surviving Auslander--Reiten quiver.

Let `R` be representation-finite, let `M` be its basic additive generator,
and use

```text
Lambda = End_R(M).
```

For a coordinate set `C`, let `[C](U,V)` be the maps `U -> V` which factor
through `add C`.  If

```text
0 -> tau X -> E_X -p_X-> X -> 0
```

is the almost split sequence ending at a nonprojective indecomposable `X`,
then the forbidden right simple at `X` occurs in
`soc(Lambda/Lambda e_C Lambda)` exactly when there are surviving
indecomposables `X,Y` and a map `f:X->Y` such that

```text
f notin [C](X,Y),             f p_X in [C](E_X,Y).       (0.1)
```

Dually, if

```text
0 -> X -i_X-> E^X -> tau^(-1) X -> 0
```

starts at a noninjective `X`, then the forbidden left simple at `X` occurs
exactly when there are surviving `X,Y` and `g:Y->X` such that

```text
g notin [C](Y,X),             i_X g in [C](Y,E^X).       (0.2)
```

Thus the socle test is a saturation test for the factorization ideal `[C]`
along almost split epimorphisms and monomorphisms.  Conditions (0.1)--(0.2)
include nonidentity radical classes.  On the hereditary `A3` fork, killing
one arm makes a nonidentity quotient map `f->a` into a right-socle element,
even though the object `f` is not a sink of the quotient quiver.

Iyama's `Ext^2` duality pairs the *labels* `X` and `tau X`, but it does not
pair (0.1) and (0.2), because it does not preserve the coordinate
factorization ideal `[C]`.  The failure is already visible by hand on the
`A3` fork.  The resulting two all-subset predicates are neither Alexander
duals nor coordinate-permutation/complement duals, and ordinary clutter
blockers forget exactly the headed and morphism-class data which matter.
They are equinumerous on `A2` and the `A3` fork, but the mesh-label duality
does not prove that equality.

Finally, this criterion is an exact reformulation of native quotient and
submodule closure, not a reduction of OP/WOP to an independently weaker
statement.  A general equinumeration of the two kernel-vanishing predicates
is WOP itself.

## 1. Coordinate quotients are quotient Auslander categories

Let the primitive idempotent `e_X` correspond to the indecomposable summand
`X` of `M`.  Matrix multiplication gives

```text
e_Y Lambda e_X = Hom_R(X,Y).                              (1.1)
```

Put

```text
J_C = Lambda e_C Lambda,        B_C = Lambda/J_C.
```

The `(Y,X)` matrix block of `J_C` consists precisely of maps which factor
through `add C`; hence

```text
e_Y B_C e_X = Hom_R(X,Y)/[C](X,Y).                        (1.2)
```

Objects in `C` become zero.  If `X notin C`, then `[C](X,X)` is contained in
the radical of the local ring `End_R(X)`: otherwise `1_X` would factor
through `add C`, making `X` a summand of an object of `add C`.  Consequently
the surviving objects remain pairwise nonisomorphic indecomposables, and
the radical of `B_C` is the image of the radical morphisms in `add M`.

This last point is also immediate algebraically.  The image of
`rad Lambda` in `B_C` is nilpotent, while the quotient by that image is the
product of the division endomorphism rings of the surviving objects.

## 2. The exact mesh-kernel theorem

For a nonprojective indecomposable `X notin C`, and an indecomposable
`Y notin C`, define

```text
K_C^r(X,Y)
 = ker( Hom_R(X,Y)/[C](X,Y)
          -(- o p_X)-> Hom_R(E_X,Y)/[C](E_X,Y) ).          (2.1)
```

For a noninjective `X notin C`, define dually

```text
K_C^l(Y,X)
 = ker( Hom_R(Y,X)/[C](Y,X)
          -(i_X o -)-> Hom_R(Y,E^X)/[C](Y,E^X) ).          (2.2)
```

These definitions make sense over an arbitrary field; division
endomorphism rings replace scalar copies of `k` when the algebra is not
split.

> **Theorem (quotient-mesh socle occurrence).**
>
> 1. The simple right `Lambda`-module attached to a nonprojective `X`
>    occurs in `soc((B_C)_Lambda)` if and only if
>    `K_C^r(X,Y) != 0` for some surviving indecomposable `Y`.
> 2. The simple left `Lambda`-module attached to a noninjective `X`
>    occurs in `soc(_Lambda B_C)` if and only if
>    `K_C^l(Y,X) != 0` for some surviving indecomposable `Y`.

### Proof

A right-socle element of simple type `X` may be taken in `B_C e_X`.  Applying
the mutually orthogonal left idempotents, one of its nonzero components lies
in

```text
e_Y B_C e_X = Hom_R(X,Y)/[C](X,Y).                        (2.3)
```

Write this component as `bar f`.  It belongs to the right socle exactly when

```text
bar f bar r = 0
```

for every radical morphism `r:Z->X`; multiplication here is composition
`f r`.  Every radical map into a nonprojective indecomposable `X` factors
through the minimal right almost split map `p_X`.  Conversely, every
indecomposable component of `p_X` is radical.  Therefore the displayed
annihilation condition is equivalent to

```text
f p_X in [C](E_X,Y),
```

while nonvanishing of (2.3) is `f notin [C](X,Y)`.  This is exactly
`K_C^r(X,Y) != 0`.

The left regular module has its type-`X` elements in

```text
e_X B_C e_Y = Hom_R(Y,X)/[C](Y,X).
```

Left multiplication composes with radical maps out of `X`.  Such maps
factor through the minimal left almost split map `i_X`, and the identical
argument gives (2.2).  QED.

Combining this theorem with the coordinate-socle criterion proved in
`2026-07-11-2328-auslander-socle-criterion-literature-audit.md` gives, over
the algebraically closed field scope checked there,

```text
(J_C)_Lambda projective
 <=> K_C^r(X,Y)=0 for every nonprojective X and every Y,    (2.4)

_Lambda J_C projective
 <=> K_C^l(Y,X)=0 for every noninjective X and every Y.     (2.5)
```

In the `Lambda=End_R(M)` convention, (2.4) is the quotient-closed side and
(2.5) is the submodule-closed side.  Equivalently,

```text
add C is quotient-closed
 <=> all right mesh kernels vanish,

add C is submodule-closed
 <=> all left mesh kernels vanish.                          (2.6)
```

The repository convention `Gamma=Lambda^op` reverses the words left and
right, but not the two closure families or any equality between them.

Formula (2.6) sharply locates the logical status: it is a new intrinsic
description of the obstruction inside the quotient Auslander category, but
counting the two vanishing loci is exactly OP/WOP again.

## 3. Mandatory hand control: hereditary A2

Let `R=k(1->2)` and write

```text
a=S1,       b=S2,       x=(k -1-> k).
```

Then `x` has quotient `a`, submodule `b`, and the unique almost split
sequence is

```text
0 -> b -i-> x -p-> a -> 0.                                (3.1)
```

Here `a` is the only nonprojective and `b` the only noninjective
indecomposable.  The right kernel contains `bar 1_a` exactly when `x in C`
and `a notin C`; the left kernel contains `bar 1_b` exactly when `x in C`
and `b notin C`.  Thus

```text
Q-side:  x in C => a in C,
S-side:  x in C => b in C.                                (3.2)
```

Both profiles are

```text
1 + 2q + 2q^2 + q^3.                                     (3.3)
```

The AR bijection `tau(a)=b` exchanges the unique forbidden labels and makes
this example look pointwise dual.  It is accidental.  Even here the ordinary
Alexander dual of the six-state Q-family, interpreted as

```text
Q^*={D: ({a,b,x} minus D) notin Q},
```

has only `8-6=2` states, not the six S-states.  Strictly speaking the
classical Alexander construction does not apply in the first place, since
the closure family is not a simplicial complex: `{a,x}` is Q-closed while
its subset `{x}` is not.

## 4. Mandatory hand control: the hereditary A3 fork

Take the orientation

```text
1 -> 2 <- 3
```

and the six indecomposables

```text
a=S1,  b=S2,  c=S3,
d=(k -> k <- 0),
e=(0 -> k <- k),
f=(k -> k <- k).
```

The projectives are `d,b,e`, and the injectives are `a,f,c`.  Denote the
obvious maps by

```text
v_d:b->d,       v_e:b->e,
u_d:d->f,       u_e:e->f,
q_a:f->a,       q_c:f->c.
```

The three almost split sequences are

```text
0 -> e -> f -q_a-> a -> 0,
0 -> d -> f -q_c-> c -> 0,
0 -> b -(v_d,-v_e)-> d+e -(u_d,u_e)-> f -> 0.             (4.1)
```

The complete quotient- and submodule-closure rules, including arbitrary
finite direct sums, are

```text
Q: d=>a,  e=>c,  f=>a,c,  {d,e}=>f,

S: d=>b,  e=>b,  f=>d,e.                                 (4.2)
```

For example, the last Q-rule comes from the epimorphism
`d+e -> f` in (4.1).  There is no dual rule `{d,e}=>f` on the S-side:
the tempting diagonal map `f->d+e` is not a module map, since its vertex-2
component cannot simultaneously equal the images of both arms.  Conversely,
`d,e` are genuine submodules of `f`.

Direct linear algebra shows that (4.2) is complete.  A collective epimorphism
onto `f` from proper indecomposables needs both arm maps `d->f` and `e->f`;
all other indecomposable quotient targets are forced by the displayed unary
rules.  Dually, maps from `f` to `d` and `e` are zero, so no direct sum of
proper targets embeds `f`; the displayed submodules give all S-rules.

Both systems have the hand-counted profile

```text
1 + 3q + 5q^2 + 6q^3 + 5q^4 + 3q^5 + q^6
 = [2]_q [3]_q [4]_q,                                    (4.3)
```

and hence 24 states.  On the S-side, `a,c` are free and the remaining
allowed sets in `{b,d,e,f}` are

```text
empty, {b}, {b,d}, {b,e}, {b,d,e}, {b,d,e,f};
```

multiplication by `(1+q)^2` gives (4.3).  The Q-rules give the same short
enumeration.  With `b` free, first set `f` absent.  The two arm polynomials
are `(1+q+q^2)^2`, and the sole forbidden joint choice `a,c,d,e` subtracts
`q^4`.  With `f` present, `a,c` are forced and `d,e` are free, contributing
`q^3(1+q)^2`.  Hence the Q-profile is

```text
(1+q) ((1+q+q^2)^2 - q^4 + q^3(1+q)^2),
```

which expands to (4.3).

### 4.1 The nonidentity mesh witnesses

The individual mesh kernels recover every rule in (4.2).  The important
rows are

| side | killed test set `C` | forbidden label `X` | surviving class | product which factors through `C` |
|---|---|---|---|---|
| Q/right | `{d}` | `f` | `q_a:f->a` | `q_a (u_d,u_e)=(q_a u_d,0)` factors through `d` |
| Q/right | `{e}` | `f` | `q_c:f->c` | `q_c (u_d,u_e)=(0,q_c u_e)` factors through `e` |
| Q/right | `{f}` | `a` | `1_a` | `p_a=q_a` factors through `f` |
| Q/right | `{f}` | `c` | `1_c` | `p_c=q_c` factors through `f` |
| Q/right | `{d,e}` | `f` | `1_f` | `p_f=(u_d,u_e)` factors through `d+e` |
| S/left | `{d}` | `e` | `v_e:b->e` | `u_e v_e=u_d v_d` factors through `d` |
| S/left | `{e}` | `d` | `v_d:b->d` | `u_d v_d=u_e v_e` factors through `e` |
| S/left | `{f}` | `d` | `1_d` | `i_d=u_d` factors through `f` |
| S/left | `{f}` | `e` | `1_e` | `i_e=u_e` factors through `f` |
| S/left | `{d,e}` | `b` | `1_b` | `i_b=(v_d,-v_e)` factors through `d+e` |

Signs in the mesh relation are immaterial, including in characteristic two.

The first row is the promised failure of a quotient-quiver sink test.  In the
quotient by `[d]`, the object `f` still has the incoming radical map
`u_e:e->f`, so it is not an isolated source/sink candidate.  Nevertheless
the nonzero radical class `bar q_a:f->a` satisfies

```text
bar q_a bar u_e = 0,
```

while its product with the killed component `u_d` factors through `d`.
Thus `bar q_a` generates a right simple of type `f` in the regular socle.
Only the full radical class and the mesh composition detect it.

### 4.2 Why Ext^2/AR translation does not dualize the predicates

Iyama's simple-label duality is

```text
tau(a)=e,        tau(c)=d,        tau(f)=b.                (4.4)
```

At `C={f}`, it happens to carry the two right forbidden labels `a,c` to the
two left forbidden labels `e,d`.  But at `C={d}`, the right obstruction in
the first row has label `f`, whose AR partner is `b`, whereas the actual left
obstruction has label `e`.  The left simple at `b` is not in the socle there:
the surviving `e`-component prevents `i_b` from factoring through `[d]`.

So `Ext^2` pairs the possible forbidden labels but not their occurrence in a
fixed coordinate quotient.  The missing datum is precisely preservation of
the factorization ideal `[C]`, and AR/stable duality has no such property.

There is not even an arbitrary coordinate permutation carrying the Q-closure
system in (4.2) to the S-closure system.  The multisets of singleton-closure
sizes are

```text
Q: {1,1,1,2,2,3},          S: {1,1,1,2,2,4}.              (4.5)
```

Hence no extension of (4.4) can work.  Nor can a permutation followed by
complementation: Q is not union-closed, since `{a,d}` and `{c,e}` are closed
but their union omits the forced `f`; the complement of Q is therefore not
intersection-closed, whereas S is a closure system.

The generalized Alexander dual has `64-24=40` states, not 24.  Ordinary
clutter blocker duality is also too coarse.  If one forgets the heads and
keeps only inclusion-minimal premises, both sides reduce to the singleton
clutter `{{d},{e},{f}}`; its blocker has forgotten the distinction between
`d=>a` and `d=>b`, and it has completely lost the nonidentity witnesses
`q_a` and `v_e`.  If heads and morphism classes are retained, the first and
sixth rows above show directly that AR translation does not map the signed
blockers.

Thus (4.3) is genuine aggregate compensation.  It is not the shadow of a
pointwise Alexander, blocker, complement, or coordinate-label duality.

## 5. The non-Auslander radical-square-zero fork defect

The four-vertex algebra

```text
Delta = k(0->1->2, 1->3)/(all length-two paths)
```

has global dimension two but dominant dimension zero.  The path-basis proof
in `2026-07-11-2324-fixed-base-auslander-completion-compensation.md` gives

```text
Delta e_C Delta right-projective  <=>  1 in C => 0 in C,

Delta e_C Delta left-projective   <=>  1 in C => {2,3} subset C.       (5.1)
```

Consequently

```text
R_right(q)=1+3q+4q^2+3q^3+q^4,
R_left(q) =1+3q+3q^2+2q^3+q^4.                           (5.2)
```

This is the naked radical-square-zero fork defect: the central coordinate
has one predecessor on the right and two successors on the left, and every
length-two composition which might transport or compensate an obstruction
has been killed.

It does not contradict OP.  `Delta` is not the Auslander algebra of a full
representation-finite module category.  In particular, the Li--Zhang socle
criterion used in (2.4)--(2.5) is an Auslander-algebra statement, and the
`Ext^2` simple duality needs the dominant-dimension/Gorenstein structure which
`Delta` lacks.  Completing the fixed Morita--Tachikawa base to its genuine
Auslander algebra adds the missing indecomposable-module coordinates and
restores equality, as proved in the cited note.

The comparison isolates a load-bearing warning.  Global dimension two,
ordinary-quiver source/sink balance, or a radical-square-zero local rule
cannot prove WOP.  Any successful Auslander-algebra argument must use the
full mesh/factorization structure supplied by dominant dimension at least
two.  The `A3` calculation shows both sides of that statement: nonidentity
mesh classes are indispensable, yet their AR labels alone still do not give
the desired all-subset matching.

## 6. Route verdict

The quotient-mesh theorem is substantive: it identifies the exact local
kernel in the quotient Auslander category which creates each forbidden
simple, including radical endomorphisms and nonidentity morphism classes.
It also closes three tempting routes:

1. quotient-quiver sources/sinks do not determine the socle;
2. Iyama `Ext^2` duality does not preserve coordinate occurrences;
3. Alexander or ordinary blocker duality does not encode the closure
   predicates.

But the theorem is not progress from WOP to a strictly weaker remaining
lemma.  By (2.6), an all-algebra equinumeration of right and left safe
factorization ideals is exactly WOP.  A future use needs an independent
global mechanism--for example, a non-pointwise conservation law among mesh
kernels--rather than renaming their vanishing conditions.

## Proposed ledger changes

- Add a `proved/agent` partial lemma: forbidden right/left simples in a
  coordinate quotient are exactly the nonzero almost-split factorization
  kernels (2.1)--(2.2).
- Add under dead ends/obstructions: `Ext^2`/AR pairs forbidden labels but not
  their coordinate-quotient occurrence; hereditary `A3` fork is the exact
  hand certificate, and no coordinate permutation or complement duality
  relates the two closure systems.
- Record explicitly that the kernel-vanishing formulation is target-equivalent
  to native Q/S closure, so it is an interface rather than a reduction.
- Retain the non-Auslander `rad^2` fork as the certificate that global
  dimension two and quiver-level source/sink data are insufficient without
  dominant dimension.
