Date: 2026-07-14T10:46:41+09:00
Agent: codex
Type: proof
Campaign: universal corank five
Strand: occurrence-current conservation
Related strands: factor-tau ladder death geometry

# Five-set hook overlap and the exact second-current gate

## 1. Setup

Work in the multiplicity-free AR quiver of a basic representation-finite
algebra over an algebraically closed field.  Let `D` be a rooted five-set.
A marked hook is an ordered triple

```text
h=(x,u,w),
x->u->w,  tau w=x,
N_D^-(u)={x},  N_D^-(w)={u},  u notin P.                (1.1)
```

Write `H(D)` for the set of marked hooks and `m(D)=|H(D)|`.  Mesh incidence
adds one useful condition which is implicit in (1.1):

```text
N_D^+(x)=N_D^-(w)={u}.                                  (1.2)
```

Thus the source of a hook has exactly one successor in `D`, while its middle
and endpoint each have exactly one predecessor.  This short observation is
what rules out apparent one-vertex overlaps such as
`(x,u,w),(u,v,z)`: the second hook gives `N_D^+(u)={v}`, while the first
contains `u->w`, so necessarily `v=w`.

## 2. Exact pair classification

**Five-set hook-pair theorem.**  Every unordered pair of distinct hooks in a
rooted five-set has exactly one of the following forms, up to exchanging the
two hooks.

```text
(C) consecutive:
    (v0,v1,v2), (v1,v2,v3),
    with v0,v1,v2,v3 distinct;

(R) spaced return:
    (v0,v1,v2), (v2,v3,v4),
    with v0,v1,v2,v3,v4 distinct.                       (2.1)
```

In `(C)` the hooks share exactly two role-vertices.  In `(R)` they share
exactly one vertex, the endpoint of the first and source of the second.

Proof.  First note that two distinct hooks cannot share vertices in the same
role.  Equal sources give equal endpoints by injectivity of `tau`, then equal
middles by the singleton predecessor set at the endpoint.  Equal middles give
equal sources by the singleton predecessor set at the middle, and equal
endpoints give equal sources and middles in the same way.

Two three-subsets of a five-set meet.  It remains to inspect cross-role
meetings.  Write the hooks as `(a,b,c)` and `(x,y,z)`.

```text
b=x  => N_D^+(b)={y}, but b->c, so y=c;
c=y  => N_D^-(c)={x}, but N_D^-(c)={b}, so x=b;
a=y  => N_D^+(a)={b}, but a->z, so z=b;
b=z  => N_D^-(b)={a}={y}.                               (2.2)
```

Each line is precisely a consecutive overlap, possibly after exchanging the
hooks.  The only cross-role meeting not covered by (2.2) is `c=x` (or its
reverse `a=z`), namely endpoint equals source.  If it is the only meeting,
this is `(R)`.  If it is accompanied by another identification, the same
four singleton conditions close either a directed three-cycle or a directed
four-cycle.  Every vertex of that cycle is a hook middle or endpoint, hence
nonprojective, and its unique predecessor in `D` is the preceding cycle
vertex.  No projective of `D` can reach the cycle, contradicting rootedness.
This also shows that the displays in (2.1) have exactly the asserted
intersections.  This proves the theorem.  Notice that no synthetic
translation-quiver realizability inference is used: (2.2) is the actual mesh
incidence identity.

## 3. Triple overlaps and the sharp bound

**Triple-strip theorem.**  One has `m(D)<=3`.  Equality holds exactly for the
five-vertex consecutive strip

```text
v0->v1->v2->v3->v4,
tau v2=v0,  tau v3=v1,  tau v4=v2,
N_D^-(vi)={v_(i-1)}  (1<=i<=4),
v0 in P,                                                     (3.1)
```

whose three hooks are the consecutive windows

```text
(v0,v1,v2), (v1,v2,v3), (v2,v3,v4).                    (3.2)
```

Proof.  Glue hooks using the pair theorem.  An `(R)` pair already uses all
five vertices.  A third hook must meet both; the four possible endpoint/source
and consecutive role placements in (2.1), together with (2.2), leave only
the middle window, giving (3.2).

For a `(C)` pair, label it

```text
(v0,v1,v2), (v1,v2,v3)
```

and call the fifth vertex `v4`.  A third hook which pairs legally with both
must extend the displayed strip on one side: it is either
`(v4,v0,v1)` or `(v2,v3,v4)`.  These are the same three-window strip after
reindexing.  If both extensions occurred, the five singleton predecessor
conditions would close a directed five-cycle all of whose vertices are
nonprojective, again contradicting rootedness.  The same role check leaves no
fourth hook.

In a three-window strip, `v1,...,v4` are hook middles or endpoints and are
therefore nonprojective.  Their singleton predecessor sets show that a
projective can reach the strip only at `v0`; rootedness consequently forces
`v0 in P`.  This proves (3.1) and the sharp bound.

## 4. Exact inclusion-exclusion for killed five-sets

For rooted five-sets put

```text
W_j=sum_D binom(m(D),j)       (j=1,2,3),
H_0=#{D rooted and killed : m(D)=0}.                     (4.1)
```

Every set with a marked hook is killed, because the endpoint ladder is
`w,u,0`.  Conversely a killed set is either hookless or has at least one
hook.  Since `m(D)<=3`,

```text
[m(D)>0]=m(D)-binom(m(D),2)+binom(m(D),3).
```

Therefore the killed-five-set count satisfies the rigorous identity

```text
K_5=W_1-W_2+W_3+H_0.                                    (4.2)
```

If `C_5` and `R_5` count the unordered pairs of types `(C)` and `(R)`, the
pair theorem also gives

```text
W_2=C_5+R_5.                                             (4.3)
```

There is no hidden overlap coefficient in (4.2): a three-hook strip
contributes `3-3+1=1`.

## 5. An exact extension formula for the consecutive-pair current

A bare consecutive core is an ordered four-tuple

```text
c=(a0,a1,a2,a3)
```

carrying the two hooks `(a0,a1,a2),(a1,a2,a3)` on those four vertices.  Put

```text
F_c=N^-(a1) union N^-(a2) union N^-(a3).                 (5.1)
```

For a fifth vertex `s`, the two hooks survive exactly when
`s notin F_c`.  Rootedness then gives the literal extension count

```text
e_Q(c)=
  |(P-c)-F_c|
  +|N^+(c)-(P union c union F_c)|,       if a0 in P;

e_Q(c)=
  |(P cap N^-(a0))-(c union F_c)|,       if a0 notin P.  (5.2)
```

Indeed, when `a0` is projective the core is already rooted, and a
nonprojective fifth vertex must receive an arrow from the core.  When `a0`
is not projective, none of the four core vertices is projective, so the fifth
vertex must be a projective feeding `a0`.  Consequently

```text
C_5(Q)=sum_(bare consecutive cores c) e_Q(c),            (5.3)
```

with the exact dual formula for `C_5(S)`.  Formula (5.2) is the degree-two
analogue of the corank-four one-hook extension formula: the carrier is now a
three-arrow occurrence window and the fifth vertex is its satellite.

## 6. Sigma-orbit attack and the new obstruction

For an arrow occurrence put `sigma(c->d)=(tau d->c)`, and write a maximal
chain orbit as in the corank-four proof:

```text
O=(y_0,...,y_L),
beta_e=(y_(e+1)->y_e),  tau y_e=y_(e+2).                 (6.1)
```

A Q triple-hook strip, if it occurs on `O`, is the terminal window

```text
{y_(L-5),...,y_(L-1)},                                  (6.2)
```

and the dual S candidate is the initial window `{y_1,...,y_5}`.  Thus `W_3`
is a clean-boundary-window count on the same occurrence chains.  The proved
corank-four double-hook theorem is the analogous length-four statement.  It
balances the two same-parity ascent blockers

```text
delta_Q=[y_(L-4)->y_(L-2)],
delta_S=[y_2->y_4]                                      (6.3)
```

by rail propagation and the tube lemma.

At length five, (6.3) is not the whole cleanliness condition.  The terminal
window can also be spoiled by a return such as

```text
rho_Q: y_(L-5)->y_(L-2),                                (6.4)
```

and dually at the initial wall.  This is a cross-parity, cross-rail contact,
not the same-parity ascent controlled by the proof of the corank-four raw
double-hook balance.  Under `sigma` it carries a second arrow-occurrence
orbit.  Formula (5.2) exhibits the same issue for `C_5`: a satellite can be a
root feeder, a blocker of any of three singleton predecessor conditions, or
an exit, and those contacts must be transported together.  A scalar strip
indicator loses exactly this provenance.

Therefore the overlap classification by itself does **not** prove
`C_5(Q)=C_5(S)` or `W_3(Q)=W_3(S)`.  What is now reduced precisely is a
degree-two decorated Stokes statement on

```text
(three-arrow hook orbit O, satellite orbit C,
 feeder/blocker/exit contact positions).                 (6.5)
```

The old same-parity ascent argument proves the diagonal part (6.3), but no
prior corank-four lemma pairs the cross-rail return (6.4) with all contacts in
(5.2).  This is the current exact obstruction, rather than an unclassified
hook overlap.  In particular, neither equality is promoted here.

## Proposed ledger changes

- Add the five-set hook-pair and triple-strip theorems as `proved/agent`:
  every pair is consecutive `(C)` or spaced return `(R)`, `m(D)<=3`, and
  equality is the unique rooted five-vertex consecutive strip.
- Record the exact killed-set inclusion-exclusion
  `K_5=W_1-W_2+W_3+H_0`, with `W_2=C_5+R_5`.
- Refine route T2 by the exact consecutive-core extension formula (5.2) and
  the degree-two occurrence state (6.5).  Keep reversal invariance of `C_5`
  and `W_3` open; the first uncovered term is the cross-rail return (6.4).
