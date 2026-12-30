Date: 2026-07-13 07:50 JST
Agent: codex
Type: proof

# Reduced two-branch cores and the smallest third motif

## 0. Verdict

The three previously proved regions

```text
HSP wall-supported meshes,
reciprocal branch-as-arm packets,
pure alternating double fans
```

do **not** exhaust finite acyclic exact multiplicity-free marked translation
quivers with exactly two branching meshes, nonempty meshes, full Q/S
coverage, and no transitive triangle.

There is nevertheless a rigorous topological classification after singleton
sigma segments are suppressed.  Two branch packets can interact only by

1. a shared wall arm;
2. one reciprocal overlapping sigma rail; or
3. one or more uniformly ordered serial sigma rails.

These topologies have additional boundary decorations.  HSP, the reciprocal
theorem, and the alternating-fan theorem occupy special decorations, not all
of them.

The smallest missing decoration has seven vertices.  It consists of one
serial through rail and one PI wall stub at each branching fan.  More
generally, arbitrary nonempty PI fans of sizes `c,d` give a proved class with
common deleted-set polynomial

```text
F_(c,d)=r(1+tr)(r^(c+1)-t)(r^(d+1)-t),       r=1+t.        (0.1)
```

For `c=d=1` this is `r(1+tr)^3` and has profile

```text
[1,4,9,13,13,9,4,1].                                    (0.2)
```

The correct transfer state for a general serial core is also explicit.  If
`S` is the set of selected through rails at the second fan, the coefficient
entering the first fan is not a support bit but the positive vector

```text
((|S|-1) 1_T - 1_(pi^(-1)S))_+.                          (0.3)
```

Thus a general contraction must retain the integer flux `|S|-1` and its
incidence subset, or an equivalent bounded-harmonic state.  This makes
precise the missing state anticipated in
`2026-07-13-0736-codex-two-branch-euler-flux-and-moment-closure.md`.

## 1. The reduced rail core

Let the only branching meshes end at `b_1,b_2`, and write

```text
a_j=tau(b_j),                 N_j=pred(b_j).               (1.1)
```

For an arrow `y->x` with nonprojective target, exact incidence defines

```text
sigma(y->x)=tau(x)->y.                                    (1.2)
```

On arrow copies, `sigma` is a partial bijection.  Acyclicity makes every
orbit a finite string.  Each arm `y in N_j` marks one occurrence

```text
a_j -> y -> b_j                                           (1.3)
```

on its sigma string.

The **reduced two-branch core** is incidence data rather than a new marked
TQ: on every sigma string, suppress every maximal interval containing no
marked occurrence `(1.3)`, while retaining

```text
the two fan occurrences,
their order or overlap,
the projective/injective status at the two ends,
and any vertex used by both fans.                          (1.4)
```

This contraction is canonical and does not assert that the shortened graph
itself is an AR quiver.  The factor ladder along a suppressed interval is
transported by the singleton recurrence, so its boundary coefficient must
also be retained; Section 5 identifies it.

Arrows ending at an old projective or starting at an old injective are wall
stubs.  Wall-to-wall arrows which no ladder reads are omitted from the core.

## 2. Classification of packet interactions

> **Reduced-core proposition.**  Under the standing hypotheses, the branch
> packet interaction belongs to exactly one of the following topological
> types.
>
> 1. **Wall sharing:** the packets have no common sigma string, but may have
>    common predecessor vertices.  Every such common arm is PI.
> 2. **Reciprocal overlap:** one sigma string contains overlapping fan
>    occurrences
>    `a_1->a_2->b_1->b_2` (or the reverse).  There is at most one reciprocal
>    overlap, and it coexists with neither a shared arm nor a separated common
>    rail.
> 3. **Serial rails:** one or more sigma strings meet both fans in disjoint
>    occurrences.  All such strings meet the fans in the same order.  No arm
>    is shared by both fans.
> 4. **Separated:** there is no common arm and no sigma string meeting both
>    fans.  Any remaining connection is through inert wall data and gives no
>    branch-to-branch ladder flux.

The proposition classifies topology, not wall decorations.  In particular,
type 3 includes the pure alternating fan, through rails ending early at a
wall, and mixtures of through rails with PI wall stubs.

### 2.1 Common arms

If `y in N_1 cap N_2`, exact incidence gives

```text
a_1->y, a_2->y, y->b_1, y->b_2.                          (2.1)
```

The vertices `a_1,a_2` are distinct because `tau` is injective.  If `y` were
nonprojective, its mesh would have the two predecessors `a_1,a_2`, producing
a third branch.  If `y` were noninjective, the reverse mesh at
`tau^(-1)y` would have the two predecessors `b_1,b_2`, again producing a
third branch.  Therefore

```text
N_1 cap N_2 is contained in P cap I.                       (2.2)
```

This proves the wall-sharing assertion.

### 2.2 Reciprocal overlap

Exact incidence gives the equivalences

```text
b_1 in N_2  iff  a_2 in N_1,
b_2 in N_1  iff  a_1 in N_2.                              (2.3)
```

For example, the first relation forces

```text
a_1 -> a_2 -> b_1 -> b_2.                                (2.4)
```

This is exactly one overlapping sigma rail.  Both orientations in `(2.3)`
would give a directed two-cycle between `b_1,b_2`, so at most one occurs.

If a common arm `y` also existed, `(2.1)` and `(2.4)` would give the
transitive triangle

```text
a_2 -> y -> b_1,             a_2 -> b_1,                 (2.5)
```

contrary to CBHR.  A further separated rail in the same branch order would
give a directed path `b_1 -> ... -> a_2`, which closes with the reciprocal
arrow `a_2->b_1`; the opposite order is excluded similarly.  Hence a
reciprocal overlap is the only common sigma rail.

### 2.3 Serial order

Suppose a sigma string contains disjoint occurrences of both fans.  If the
first occurrence precedes the second in the oriented string, it supplies a
directed path

```text
b_1 -> ... -> a_2.                                       (2.6)
```

If a second common string had the opposite order, it would supply
`b_2->...->a_1`.  Together with the two fan paths
`a_j->...->b_j`, these four paths form a directed cycle.  Thus every common
string has the same order.

A shared arm `y` is also impossible in this case: equations `(2.1)` and
`(2.6)` contain the cycle

```text
y -> b_1 -> ... -> a_2 -> y.                             (2.7)
```

This proves the serial and mutual-exclusion assertions, completing the
reduced-core proposition.

## 3. Why the three earlier families are not exhaustive

The topologies above still carry boundary data.

* HSP covers a wall-sharing or stubbed fan only when every middle summand is
  PI.
* The reciprocal packet theorem controls type 2 with PI arm decorations.
* The alternating double-fan theorem controls the special type-3 core in
  which every arm crosses both fans in parallel, with its specified wall
  endpoints.

Type 3 can instead have a through rail together with wall stubs.  This is not
removed by contracting the singleton part of the rail: the stubs and the
through flux are different boundary states.

For `c,d>=1`, define `Xi_(c,d)` by the chain

```text
a -> u -> m -> v -> z,                                   (3.1)
```

two disjoint PI sets `C,D`, of cardinalities `c,d`, and the fan arrows

```text
a -> C -> m,                  m -> D -> z.                 (3.2)
```

The translation is

```text
tau(m)=a,                  tau(v)=u,                  tau(z)=m. (3.3)
```

Thus the nonempty meshes are

```text
pred(m)={u} union C,        pred(v)={m},
pred(z)={v} union D,                                      (3.4)
```

and the walls are

```text
P={a,u} union C union D,
I={v,z} union C union D.                                  (3.5)
```

Exact incidence is immediate from `(3.1)`--`(3.4)`.  The quiver is acyclic,
multiplicity-free, has exactly two branching meshes, and has no transitive
triangle.  Since `c,d>=1`, the full set is covered on both sides.

It belongs to none of the three earlier regions:

```text
u is a non-PI summand of pred(m),
v is a non-PI summand of pred(z),
m=tau(z), so the branches are serial rather than reciprocal,
and only one rail crosses both fans while C,D terminate at walls.          (3.6)
```

Hence it is neither HSP nor reciprocal nor a pure alternating double fan.

## 4. The one-through serial theorem

> **Theorem ST1.**  Every `Xi_(c,d)`, `c,d>=1`, has equal Q and S
> factor-ladder polynomials.  With `r=1+t` and `H=1+tr`, their common
> deleted-set polynomial is
>
> ```text
> F_(c,d)=rH(r^(c+1)-t)(r^(d+1)-t).                        (4.1)
> ```

### Proof

Write `C` or `D` also for the event that a selected subset of the corresponding
PI fan is nonempty.  The complete Q clauses are

```text
m selected  =>  u or C,
v selected  =>  m and C,
z selected  =>  D.                                       (4.2)
```

For the second clause, the first layer at `v` is `m`; the next layer is

```text
pred_D(m)-tau(v)=selected C,                              (4.3)
```

because the selected `u` term cancels.  For `z`, if no member of `D` is
selected, its only possible first-layer term is `v`, and
`pred_D(v)-tau(z)=m-m=0`.  This proves `(4.2)`.

The vertex `a` contributes a free factor `r`.  Put

```text
A=r^c,                         B=r^d.                      (4.4)
```

Summing `u,C,m,v` under the first two clauses gives

```text
1+tr+(A-1)r(1+tr)
 =(rA-t)H.                                                (4.5)
```

Summing `D,z` under the last clause gives

```text
B+t(B-1)=rB-t.                                           (4.6)
```

Multiplication of `(4.5)` and `(4.6)`, with the free factor `r`, proves
`(4.1)` on Q.

On reversal the family `Xi_(c,d)` becomes `Xi_(d,c)`: reverse the five-vertex
rail and interchange the two PI fans.  Formula `(4.1)` is symmetric in
`c,d`, so it also proves the S polynomial and Theorem ST1.

For `c=d=1`, the seven vertices can be labelled

```text
a=0, u=1, m=2, v=3, z=4, C={5}, D={6},
tau(2)=0, tau(3)=1, tau(4)=2.                             (4.7)
```

Formula `(4.1)` becomes

```text
F=rH^3
 =1+4t+9t^2+13t^3+13t^4+9t^5+4t^6+t^7,                 (4.8)
```

which is `(0.2)`.

### 4.1 Vertex minimality

This is the smallest core outside the three earlier regions.

In a serial core, three distinct central vertices are needed for the first
source/endpoint, the shared serial vertex, and the second endpoint.  One
through rail uses two distinct arm vertices.  Since each branch has at least
two arms, a one-through core needs one additional arm at each fan.  Those
two stubs cannot be the same vertex by the cycle `(2.7)`.  Hence at least

```text
3+2+1+1=7                                                (4.9)
```

vertices are required.  With two through rails and no stubs there are also
seven reduced vertices, but full coverage fails: at the second endpoint the
two selected rails give coefficient

```text
(2-1)(2-1)-2=-1,                                         (4.10)
```

equivalently the positive ladder cancels before reaching a wall.  Three
through rails are the already proved alternating-fan control.

For a nonserial core on at most six vertices, a shared arm is PI by `(2.2)`.
Making either branch non-HSP then requires an exclusive non-PI arm and a
second distinct arm at the other branch; exactness also requires the missing
translation neighbor of that non-PI arm unless one of the serial or reciprocal
identifications already occurs.  This exceeds six vertices.  The only
remaining overlap is reciprocal by `(2.3)`.  Thus no smaller third motif is
possible.

## 5. The necessary serial flux state

The topological classification does not by itself compose the ladders.  Let
the serial order be branch 1 followed by branch 2, and first contract the
singleton interval between them.  In the adjacent representative put

```text
b_1=a_2=m.                                                (5.1)
```

Let

```text
U=N_1-I,                   V=N_2-P.                       (5.2)
```

There is a canonical bijection

```text
pi:U -> V,                  pi(u)=tau^(-1)u.              (5.3)
```

Indeed, for `u in U`, the vertex `pi(u)` exists and its mesh contains `m`
because `u->m`.  It cannot be a third branching endpoint, so its mesh is the
singleton `{m}`; hence `pi(u) in V`.  Conversely, exact incidence sends every
`v in V` to `tau(v) in U`.  Thus `(5.3)` is bijective.  Longer singleton
intervals give the same bijection after transport along sigma.

Fix a deleted first-fan arm set `T subset N_1` and a selected set
`S subset V` of through arms at the second fan.  Assume no selected old
projective arm of `N_2` has already hit the Q wall.  Starting the factor
ladder at `b_2`, the first three central layers are

```text
sum_(v in S) v,
(|S|-1)m,
((|S|-1)1_T - 1_(pi^(-1)S))_+.                           (5.4)
```

The final expression is a coefficient vector on the first fan arms.  The
subtraction term records exactly which through rail translated back.  It is
formula `(0.3)`.

Therefore a sufficient unsummed connector state is

```text
(lambda,J)=(|S|-1, pi^(-1)S),                             (5.5)
```

together with the first-fan selection `T` and the endpoint wall flags.  A
support bit for `m` does not determine `(5.4)`.  In a symmetric `h`-rail fan,
aggregation compresses `(5.5)` to

```text
(k,ell,q)=(|T|,|S|,|T cap pi^(-1)S|),                     (5.6)
```

and the wall coefficient becomes

```text
(k-1)(ell-1)-q,                                           (5.7)
```

which is exactly the mixed moment in the alternating-fan theorem.

For `Xi_(c,d)` there is only one through rail.  Hence a selected through arm
has `lambda=0`, its contribution cancels, and the PI wall stub `D` is the only
way the second endpoint is covered.  This is why `(4.1)` factors.  With two
or more through rails, `(5.4)` is genuinely integer-valued and creates the
signed flux and third moment found in the prior two-fan calculation.

After a longer singleton segment, `(lambda,J)` is transported by the same
positive recurrence rather than discarded.  A general two-branch transfer
must therefore be a finite operator on the flux states `(5.5)`, with reversal
transposing the operator up to the zero-total coboundary already exhibited in
the reciprocal packet.  Proving that its total contraction always cancels is
the remaining two-branch theorem; it is not proved here.

## 6. Scope

The reduced-core proposition is an exhaustion of interaction topology, not
an OP theorem for every boundary decoration.  Theorem ST1 proves the smallest
missing serial decoration and an infinite family containing it.  The general
serial flux operator `(5.4)` is exact, but its reversal-invariant contraction
remains open.

No OP counterexample is produced.  The seven-vertex object is a counterexample
only to the proposed exhaustion by HSP, reciprocal, and pure alternating-fan
families.

## Proposed ledger changes

None without owner instruction.  If later recorded, the reduced-core
proposition and Theorem ST1 are `proved/agent`; general two-branch OP and
general OP remain open.
