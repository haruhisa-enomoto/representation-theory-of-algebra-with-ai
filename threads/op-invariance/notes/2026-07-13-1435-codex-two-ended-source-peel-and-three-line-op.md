Date: 2026-07-13 14:35 JST
Agent: codex
Type: proof

# The two-ended source peel and a new three-line OP class

## 0. Outcome

There is an exact simultaneous marked peel for a hereditary maximal line
which enters two disjoint terminal interfaces.  Literal restriction fibers
are not uniform; the correct state map is the left parabolic projection to
the two terminal Weyl components, followed by forgetting the outgoing-cut
rows at each interface.

Write

```text
P(W)=[|W|+1]!_q
```

for the type-A Poincare polynomial of a hereditary line `W`.  Under the
direct-sum-safe gluing and independent continuation hypotheses of Sections
1 and 3, the marked peel is

```text
R_Q(A;q)=P(U)/(P(H_L)P(H_R)) R_Q(B;q).                    (0.1)
```

This one-sided mechanism gives a concrete new OP class.  Let `A` have
exactly three maximal hereditary strings

```text
V_L, U, V_R,
```

where `U` meets `V_L,V_R` in disjoint nonempty terminal subpaths
`H_L,H_R` at its two ends.  At both junctions the local arrows and relation
point from the `U` core to the leaf exterior:

```text
y_t -> z_t -> w_t,             (y_t -> z_t -> w_t)=0,
t=L,R.                                                       (0.2)
```

Here `y_t` is `U`-exclusive, `w_t` is `V_t`-exclusive, and `z_t` is the
boundary of `H_t`.  All internal orientations are arbitrary and there are
no other relations.  Then, over an algebraically closed field,

> **Two-ended source three-line theorem.**
>
> ```text
> R_Q(A;q)=R_S(A;q)
>  =P(U)P(V_L)P(V_R)/(P(H_L)P(H_R)).                       (0.3)
> ```

The Q proof peels `U` simultaneously at its two ends.  In the opposite
algebra, the two leaf lines enter instead; peeling `V_L^op` and then
`V_R^op` by the ordinary one-ended gate gives the same factors.  Thus the
opposite calculation is independent and does not assume that the class is
self-opposite.

## 1. The two-ended source-core setup

Let `U` be an arbitrarily oriented type-`A_n` line on vertices

```text
1,2,...,n.
```

Fix disjoint nonempty terminal paths

```text
H_L=[1,l],                 H_R=[r,n],
1<=l<r-1<=n-1,                                                (1.1)
```

and require only the two boundary arrows

```text
l+1 -> l,                  r-1 -> r.                         (1.2)
```

The orientation inside the middle path `[l+1,r-1]`, and inside both
overlaps, is arbitrary.  Thus the middle may contain several turns; it need
not be a single source vertex.  Condition `(1.2)` says exactly that the
`U`-exclusive core enters both terminal overlaps.

Put

```text
W=S_(n+1),
J={s_1,...,s_l} union {s_r,...,s_n},
W_J=S_(l+1) times S_(n-r+2).                                (1.3)
```

For `w in W`, use the unique length-additive left parabolic decomposition

```text
w=tilde(u)x,             u=(u_L,u_R) in W_J,
x in ^J W.                                                     (1.4)
```

The component map is completely explicit in one-line notation:

```text
u_L = the subword of w on values {1,...,l+1},
u_R = the subword of w on values {r,...,n+1}, shifted by r-1. (1.5)
```

The intervening value blocks are singletons and contribute no roots.  This
is the correct parabolic map.  It is not the literal restriction of the ORT
category.

At either terminal overlap, number vertices from its boundary outward as

```text
z_1,z_2,...,z_e.
```

Define the outgoing-cut rows

```text
D_t={ [i,j] : i>1 and z_i -> z_(i-1) },
B_t=ind H_t-D_t,                      t=L,R.               (1.6)
```

Thus every boundary prefix `[1,j]` is in `B_t`.  In the global coordinates
of `(1.1)`, these sets are

```text
D_L={ [a,b] subset [1,l] : b<l and b -> b+1 },
D_R={ [a,b] subset [r,n] : a>r and a -> a-1 }.             (1.7)
```

## 2. Multi-component source-deletion lemma

Let `C_w(U)` be the ORT quotient-closed category indexed by `w`, and put

```text
F_t(w)=C_w(U) intersect ind H_t,
E_t(u)=C_(u_t)(H_t).                                        (2.1)
```

> **Two-ended source-deletion lemma.**  For every `w in S_(n+1)`,
>
> ```text
> F_L(w) triangle E_L(u) subset D_L,
> F_R(w) triangle E_R(u) subset D_R.                       (2.2)
> ```

In particular, the pair of visible traces

```text
(F_L(w) intersect B_L, F_R(w) intersect B_R)               (2.3)
```

depends only on the left parabolic component `(u_L,u_R)`.

### Proof

Fix first `H_L`.  Change every orientation strictly outside `H_L` so that
the whole exterior arm points toward `H_L`, while keeping the orientation
of `H_L` and its boundary arrow fixed.  The terminal full-fiber wash is
pointwise in the ORT label:

```text
C_w(U) intersect ind H_L
```

is unchanged.  For completeness, its proof uses the orientation-independent
Dynkin preprojective algebra.  The idempotent-preserving orientation change
fixes every ideal `I_w` and is the identity on `H_L` and its incident edge.
A split inclusion/projection for a summand supported on `H_L` uses morphism
equations only on those fixed arrows.  Hence the same `H_L` summands occur
in the restrictions of `I_w` before and after the change.

In the equioriented reference, delete the exterior source strands one at a
time.  For an erased wire and a surviving overlap root `M=[i,j]`, the other
two roots in the type-A rank-two subsystem are `A` and `A+M`.  The hereditary
AR heap orders them

```text
A, A+M, M
```

exactly when the left cut of `M` points toward the boundary, namely when
`M in D_L`; otherwise the order is

```text
M, A+M, A.
```

Pulling the erased pseudoline out uses a braid containing `M` only in the
first case.  The same-input six-row conditional-comparator table then says
that only the status of an `M in D_L` can change.  Boundary prefixes have
the second order because the fixed boundary arrow enters `H_L`.  Repeated
deletion therefore changes no root outside `D_L`, and the remaining input
is precisely the standardized value-block subword `u_L` in `(1.5)`.  This
proves the first inclusion in `(2.2)`.

Apply the identical argument to `H_R`, reversing the path coordinates.  It
gives the second inclusion and the value-block pattern `u_R`.  The two
orientation washes need not be the same reference orientation: each proves
one visible equality for the same original category `C_w(U)`.  Hence the
two conclusions hold simultaneously on the original line.  This completes
the proof.  QED.

This argument also gives a multi-component version with any number of
pairwise disjoint terminal components: apply the pointwise terminal lemma
to each component and take the union of their outgoing-cut rows.  Only the
two-component case is used below.

### Why literal state uniformity is false

Take `A_4` with orientation

```text
1 <- 2 -> 3 <- 4,             H_L={1}, H_R={3,4}.          (2.4)
```

For

```text
w=(1,2,5,3,4),
```

the actual and projected left states are both `{S_1}`, but on the right

```text
F_R(w)={S_3,S_4},              E_R(u)={S_3}.               (2.5)
```

The discrepancy is exactly

```text
D_R={S_4}.                                                   (2.6)
```

Thus a proof by uniform full-boundary fibers is impossible even in `A_4`.
The visible quotient `(2.3)` is load-bearing, not cosmetic.

## 3. Independent continuation gates and direct sums

The marked peel needs two module-theoretic hypotheses in addition to
`(2.2)`.  They hold in the three-line class of Section 5 and are useful in
this abstract form.

Let the residual algebra split as

```text
B=B_L times B_R,
```

where `H_t` is a full factor-/extension-closed line inside `B_t`.  For
`E in L_Q(H_t)`, retain the literal continuation supports

```text
Sigma_t(E)={T subset ind B_t-ind H_t : E union T in L_Q(B_t)}. (3.1)
```

Assume, for each `t=L,R`, that every exterior indecomposable `X` satisfies

```text
Hom(D_t,X)=0,                                                (3.2)
```

and that there is a quotient

```text
X ->> Q_X,             Q_X in add(B_t),                      (3.3)
```

whose indecomposable summands lie in `B_t` and through which every map
`X->H_t` factors.

Then states `E,E'` agreeing on `B_t` have

```text
Sigma_t(E)=Sigma_t(E').                                     (3.4)
```

Here is the direct-sum proof.  If `E union T` is quotient closed, every
summand of `Q_X`, for `X in T`, is forced into the visible part of `E`, so
the same necessary condition holds for `E'`.  Once these quotients are
present, all components from `add T` to overlap targets factor through
objects already selected on both sides.  For an exterior target, `(3.2)`
says that the `D_t` summands contribute zero trace, while the traces from
the common visible state and `T` are identical.  Thus every indecomposable
target is generated on one side exactly when it is generated on the other.
The argument uses components and full traces, so epimorphisms from arbitrary
finite direct sums are included.

Finally assume the line/residual cover is uncrossed:

```text
ind A=ind U union ind B,
ind U intersect ind B=ind H_L disjoint-union ind H_R,       (3.5)
```

and the image of every cross map between a `U` object and a `B` object is
in `add(H_L disjoint-union H_R)`.  Then restriction and union give the exact
fiber product

```text
L_Q(A)=L_Q(U) times_(L_Q(H_L) times L_Q(H_R)) L_Q(B).       (3.6)
```

Indeed, in a joint epimorphism to a line target, replace each residual
component by its overlap image.  That image is a quotient of the residual
source, so all its indecomposable summands lie in the common overlap state.
The target is therefore generated inside its own closed line system.  The
same argument for a residual target proves the converse direction.  This
again treats arbitrary direct sums, not only single indecomposable sources.

## 4. The exact graded simultaneous peel

For `F=(F_L,F_R)`, put

```text
Sigma_B(F)=Sigma_L(F_L) times Sigma_R(F_R).                (4.1)
```

Equations `(2.2)` and `(3.4)` give literal equality

```text
Sigma_B(F_L(w),F_R(w))=Sigma_B(E_L(u),E_R(u)).             (4.2)
```

Write

```text
N_U=binom(n+1,2),
N_H=binom(l+1,2)+binom(n-r+2,2),
Delta=N_U-N_H=max{ell(x):x in ^J W}.                       (4.3)
```

The ORT complement grading and `(1.4)` split exactly:

```text
|C_w(U)|=N_U-ell(u)-ell(x)
        =(N_H-ell(u))+(Delta-ell(x))
        =|E_L(u)|+|E_R(u)|+Delta-ell(x).                  (4.4)
```

Using `(3.6)` and `(4.2)`, therefore,

```text
R_Q(A;q)
 =sum_(u in W_J) sum_(x in ^J W)
   q^(N_U-ell(u)-ell(x))
   sum_(T in Sigma_B(E_L(u),E_R(u))) q^|T|

 =left(sum_(x in ^J W)q^(Delta-ell(x))right) R_Q(B;q).    (4.5)
```

The finite parabolic quotient is palindromic, so

```text
sum_(x in ^J W)q^(Delta-ell(x))
 =P_W(q)/P_(W_J)(q)
 =[n+1]!_q/([l+1]!_q[n-r+2]!_q)
 =P(U)/(P(H_L)P(H_R)).                                    (4.6)
```

Equations `(4.5)--(4.6)` prove the marked peel `(0.1)`.  Every overlap
module is counted once in `(4.4)`, while `T` contains only residual exterior
objects; hence there is no hidden grading shift or inclusion-exclusion
factor.

## 5. The concrete three-line OP theorem

Construct `A` from three hereditary paths `U,V_L,V_R` as in `(0.2)`.  The
underlying graph is a tree.  At either junction the allowed turns are

```text
U-core -- H_t,             H_t -- V_t-exterior,
```

and the one forbidden turn is

```text
U-core -- V_t-exterior.                                  (5.1)
```

Thus the maximal strings are exactly `U,V_L,V_R`; there is no recombined
fourth string.  A reduced walk on a tree gives no band, so the algebra is
representation-finite and

```text
ind A=ind U union ind V_L union ind V_R,
ind U intersect ind V_t=ind H_t,
ind V_L intersect ind V_R=empty.                          (5.2)
```

After removing the `U`-exclusive objects, the residual closure system is
the product of the two disjoint hereditary lines `V_L,V_R`.  At either
interface, an exterior interval in `V_t` which meets `H_t` has the canonical
quotient boundary prefix `[1,j]`, through which every map to `H_t` factors.
Every prefix is visible.  If `M in D_t`, the morphism equation at its
outgoing left cut kills every map `M->X`.  Hence `(3.2)--(3.3)` hold on both
sides, and `(0.1)` gives

```text
R_Q(A;q)=P(U)P(V_L)P(V_R)/(P(H_L)P(H_R)).                 (5.3)
```

Now pass to the literal opposite.  The local dead turn becomes

```text
w_t -> z_t -> y_t.                                        (5.4)
```

First peel the entering leaf `V_L^op` over `H_L^op`.  Its continuation is
the residual two-line system `U^op union V_R^op`; objects on `V_R^op` are
disjoint from `H_L`, and objects on `U^op` leave `H_L` through its one
boundary.  The ordinary continuation gate therefore gives the one-ended
factor

```text
P(V_L)/P(H_L).                                            (5.5)
```

Next peel `V_R^op` over `H_R^op`, leaving the hereditary line `U^op`; this
gives `P(V_R)/P(H_R)`.  The remaining profile is `P(U)`.  Consequently

```text
R_Q(A^op;q)=P(U)P(V_L)P(V_R)/(P(H_L)P(H_R)).              (5.6)
```

Module duality says `R_S(A)=R_Q(A^op)`, and `(5.3)--(5.6)` prove `(0.3)`.
Internal arm orientations are harmless at each peel by the pointwise
terminal full-fiber wash; overlap and boundary arrows are held fixed.

## 6. Exact hostile control and scope

Take nine vertices and arrows

```text
l2 -> l1 <- c -> r1 -> r2,
          l1 -> x1 <- x2,
          r1 -> y1 <- y2,                                  (6.1)
```

with relations

```text
(c -> l1 -> x1)=0,              (c -> r1 -> y1)=0.          (6.2)
```

Its three maximal lines, written in their chosen vertex orders, have

```text
U   =(l2,l1,c,r1,r2),       orientation RLRR, size 5,
V_L =(l2,l1,x1,x2),         orientation RRL,  size 4,
V_R =(y2,y1,r1,r2),         orientation RLR,  size 4,        (6.3)
```

and both overlaps have size `2`.  There are

```text
15+10+10-3-3=29
```

indecomposables.  The exact ORT fiber contraction in the paired certificate
computes both the displayed algebra and its literal opposite and gives

```text
R_Q(A;q)=R_Q(A^op;q)
 =[1,9,44,155,438,1048,2192,4092,6916,10691,
   15228,20095,24664,28233,30194,30194,28233,24664,
   20095,15228,10691,6916,4092,2192,1048,438,155,44,9,1],  (6.4)
```

with `288000` closed sets, exactly

```text
[6]!_q[5]!_q^2/[3]!_q^2.                                  (6.5)
```

This control has two trivalent vertices, so its Gabriel graph is not a
type-A path.  The original has indegree two at `l1`, while the opposite has
indegree two at `c`; hence neither orientation lies in the indegree-at-most-
one theorem.  Branch separation fails visibly: the paths

```text
l2 -> l1 -> x1,                 c -> r1 -> r2
```

survive through the two branch vertices.  Finally, the two dead turns both
flow outward from the middle line `U`.  No ordering of the three-line nerve
turns this into the directed through-flow required by the terminal
walk-chain theorem; its opposite has both turns flowing inward.  These are
safe class separations.  No broader claim about all uncrossed three-line
algebras is made.

The exact certificate is

```text
experiments/op-invariance/two_ended_source_peel_certificate.py
data/op-invariance/two_ended_source_peel_certificate.json
results/op-invariance/two_ended_source_peel_certificate.md.
```

Exact command:

```text
bash tools/uv-run python experiments/op-invariance/two_ended_source_peel_certificate.py
```

Besides the hostile contraction, it checks all `111` source-core
configurations on `A_n`, `3<=n<=6`, every internal orientation and every
ORT label: `421224` labels in total.  There are `71880` failures of literal
full-state equality, but zero failures of the visible-state lemma, length
additivity, or the exact parabolic fiber polynomial.  This is a bounded
control; Sections 2--5 are the unbounded proof.

## Adversarial checklist

- **Direct sums:** the gate uses full traces and the gluing proof replaces
  every component of a joint epimorphism by its overlap image.
- **Grading:** `(4.4)` uses the ORT complement convention and accounts for
  each overlap object exactly once.
- **Opposite:** `A^op` is computed by two one-ended leaf peels, not by an
  assumed self-opposite symmetry.
- **False full fibers:** the `A_4` witness `(2.4)--(2.6)` is retained; only
  the visible quotient is used.
- **Maximal strings:** the two dead turns exclude both possible leaf/core
  recombinations, so `(5.2)` is an actual indecomposable cover.
- **Field scope:** algebraically closed, matching the type-A ORT theorem.

## Proposed ledger changes

None without owner instruction.  If later recorded, add the two-ended
source three-line formula `(0.3)` as `proved/agent`, with the simultaneous
source-deletion lemma `(2.2)` as the load-bearing new mechanism.  Keep the
arbitrary uncrossed nerve and crossed/recombined interfaces open.
