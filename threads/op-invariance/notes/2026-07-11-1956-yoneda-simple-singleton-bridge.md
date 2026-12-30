Date: 2026-07-11
Agent: codex
Type: proof

# A provable Yoneda-simple boundary bridge, and the multiactive obstruction

## 0. Result

Let `A` be split basic and representation-finite, let

```text
I=k omega=e_i I e_j,        I^2=0,
B=A/I,
E_1={X in ind A : XI !=0}.
```

For an active indecomposable put

```text
L(X)=X/XI,                  R(X)=ann_X(I).
```

The strongest genuinely local ``Yoneda-simple'' case that I can presently
prove is the following.

> **Singleton self-dual bridge theorem.**  Suppose `E_1={X}`.  If `mod B`
> has an exact contravariant duality `delta` such that
>
> ```text
> delta(L(X)) ~= R(X),                                      (0.1)
> ```
>
> then the quotient-closed and submodule-closed `I`-boundary rank
> polynomials of `A` are equal.  In fact `delta` gives an explicit
> rank-preserving bijection between the two boundary families.

A self-duality of the marked four-term Yoneda presentation

```text
0 -> XI -> R(X) -> L(X) -> X/R(X) -> 0                    (0.2)
```

implies (0.1), so this is a theorem under the natural singleton
Yoneda-simple hypothesis.  The proof actually shows that the Yoneda class
itself is unnecessary in the singleton case: the embedded shadow pair
`(R(X) subset X, X -> L(X))`, reduced to the marked `B`-modules `R(X),L(X)`,
is the exact amount of boundary data that remains.

This explains the crossing and bowtie minimal-path controls.  Their known
anti-involutions fix the ideal, each ideal has one active indecomposable,
and twisted vector-space duality satisfies (0.1).

It does **not** extend objectwise to the multiactive cases.  The smallest
obstruction is already outward `A3`: its two four-term classes are both
zero, but the two exact active-presentation fibers have defects
`-q^3(1+q)^2` and `+q^3(1+q)^2`.  Thus no rank-preserving bridge can fix the
two embedded presentations separately.  Identifying Schanuel-equivalent
presentations does not solve the problem: the lollipop has two presentations
of the same nonzero class and its successful four-cycle changes the selected
active presentation and even the number of selected active objects.  The
outward `D4` zero-class family has the same, more strongly overlapping,
phenomenon.

The honest next datum after the marked individual presentations is therefore
the **cross-active trace/reject incidence**.  This is exactly the part of the
rank-one boundary normal form not contained in the individual Yoneda classes.

## 1. Exact singleton normal form

Write `Q(B)` for the quotient-closed additive subcategories of `mod B` and
`S(B)` for the submodule-closed ones.  For a `B`-module `M`, write
`Fac_B(M)` and `Sub_B(M)` for the sets of isomorphism classes of
indecomposable factors and submodules of finite sums of `M`.

Let

```text
F_Q(B;L;q)
 = sum_{D in Q(B), Fac_B(L) subset D} q^|D|,

F_S(B;R;q)
 = sum_{D in S(B), Sub_B(R) subset D} q^|D|.             (1.1)
```

### Proposition 1.1 (singleton marked-shadow formula)

If `E_1={X}`, then

```text
H_Q^I(A;q)=q F_Q(B;L(X);q),
H_S^I(A;q)=q F_S(B;R(X);q).                              (1.2)
```

#### Proof

Every `I`-boundary closed set contains an active indecomposable.  Since `X`
is the only one, it is uniquely of the form

```text
C=D union {X},             D subset ind B.              (1.3)
```

Apply the rank-one bridge boundary normal form from
`2026-07-11-1835-rank-one-socle-bridge-boundary.md`.  There is no omitted
active target, so conditions (Q-new) and (S-new) are empty.  Condition
(Q-old) becomes

```text
D=ind Fac_B(add(D union {L(X)})).                         (1.4)
```

This says exactly that `D` is quotient-closed and contains every
indecomposable in `Fac_B(L(X))`.  Similarly, (S-old) says exactly that `D`
is submodule-closed and contains `Sub_B(R(X))`.  Finally
`|D union {X}|=|D|+1`, giving the factor `q` in (1.2).  QED.

The formula is worth separating from the duality argument.  Ordinary OP for
`B` does not by itself compare these two *marked principal filters*; the
marks `L(X)` and `R(X)` matter.

## 2. Proof of the singleton self-dual bridge theorem

An exact contravariant duality `delta:mod B -> mod B` permutes
indecomposables, preserves their number, and exchanges factors with
submodules.  Consequently

```text
D in Q(B)              <=> delta(D) in S(B),
Fac_B(L(X)) subset D   <=> Sub_B(delta L(X)) subset delta(D).   (2.1)
```

Under (0.1), the last condition is

```text
Sub_B(R(X)) subset delta(D).                             (2.2)
```

Hence

```text
D union {X}  |->  delta(D) union {X}                     (2.3)
```

is a rank-preserving bijection from the quotient boundary to the submodule
boundary.  Proposition 1.1 also gives coefficientwise equality directly.
QED.

### Corollary 2.1 (self-dual marked Yoneda presentation)

Assume `E_1={X}` and let `delta` be an involutive duality of `mod B`.  If
applying `delta` to (0.2) gives an isomorphic reversed marked two-extension,
then (0.1) holds and the boundary identity follows.

Indeed, the reversed middle terms are `delta(L(X))` and `delta(R(X))`, so an
isomorphism of marked two-extensions identifies them with `R(X)` and `L(X)`.

This is deliberately a sufficient local theorem, not an equivalent
reformulation of the desired boundary identity.  Its hypothesis is checked
on one marked bridge presentation and a duality of the proper quotient
`B`.

## 3. Crossing and bowtie audit

The exact probe

```text
experiments/op-invariance/bridge_boundary_fiber_probe.py
data/op-invariance/bridge_boundary_fiber_probe.json
results/op-invariance/bridge_boundary_fiber_probe.md
```

finds one active indecomposable for each displayed maximal-path ideal in the
crossing and bowtie algebras.  The boundary profiles agree, with respectively
`120` and `30` boundary classes.  The theorem supplies the structural reason.

### 3.1 Crossing

For the presentation

```text
1 -a-> 0 -c-> 3,
2 -b-> 0 -d-> 4,             ad=bc=0,
```

the anti-automorphism

```text
1 <-> 3,       2 <-> 4,       0 fixed,
a <-> c,       b <-> d                                  (3.1)
```

interchanges the two relations and fixes each path ideal `k(ac)` and
`k(bd)`.  Twisted vector-space duality therefore preserves the corresponding
active locus.  Since that locus has one isomorphism class, its member `X` is
self-dual.  Restricting the duality to `B=A/I` gives

```text
delta(X/XI) ~= ann_X(I),                                (3.2)
```

which is (0.1).  Thus the two boundary families are paired by (2.3).  This
recovers the earlier observation that crossing is symmetry-sealed; it is not
evidence for a local mutation between several active presentations.

### 3.2 Bowtie

For the cycle bowtie, fix the vertices and set

```text
a1 <-> a3,       a2 <-> a4.                             (3.3)
```

as an anti-automorphism.  Reversal sends the four zero relations as follows:

```text
a1 a4 <-> a2 a3,       a3 a1 fixed,       a4 a2 fixed. (3.4)
```

It also fixes the path ideals `k(a1 a3)` and `k(a2 a4)`.  Again each ideal
has one active indecomposable, so twisted duality fixes it and gives (0.1).
The theorem therefore explains the `30/30` boundary match.

The same argument applies to the `A2` arrow control after swapping its two
vertices.  Thus all singleton rows of the fixed battery fall under one
precise criterion.

## 4. Why the individual Yoneda class stops being sufficient

For several active indecomposables, write a boundary state as `D union S`
with `D subset ind B` and `S subset E_1`.  The old-target conditions use the
marked shadows `L(U)` or `R(U)`, but an omitted active target `Y` also imposes

```text
Tr_S^A(Y)+Tr_D^B(R(Y)) != Y,                            (4.1)

Rej_S^A(Y) intersect
  p_Y^(-1)(Rej_D^B(L(Y))) != 0.                         (4.2)
```

The individual two-extension

```text
eta_Y=[0 -> YI -> R(Y) -> L(Y) -> Y/R(Y) -> 0]          (4.3)
```

retains the old residuals in (4.1)--(4.2), but does not by itself prescribe
the cross terms `Tr_S^A(Y)` and `Rej_S^A(Y)`.  Those depend on morphisms
between *different* active presentations and on which of them the state has
selected.  If by ``functorial Yoneda data'' one retains all those morphisms
as well, then one has retained the full active trace/reject interface of the
boundary normal form; equality still needs a nontrivial transpose or
mutation on that interface.

The fixed battery locates the obstruction sharply.

### 4.1 Outward A3: rigid embedded presentations already fail

For an arm ideal there are two active indecomposables, and both classes
`eta_Y` vanish because the relevant `Ext_B^2` group vanishes.  Nevertheless
the exact selected-active-set fibers have defects

```text
highest-root presentation:   -q^3(1+q)^2,
arm presentation:            +q^3(1+q)^2.               (4.4)
```

The defects cancel only after exchanging mass between the two embedded
presentations.  Therefore a bridge which retains `R(Y),L(Y)` as rigid labels
and fixes each label cannot work, even in this smallest multiactive control.
Vanishing of all individual Yoneda classes supplies no preferred exchange.

### 4.2 Lollipop: one nonzero class still needs state-dependent mutation

For `I=kx^2`, the two active presentations are

```text
0 -> S2 -> P2^B -> P2^B -> S2 -> 0,

0 -> S2 -> I2^B -> I1^B plus P2^B -> S2 -> 0.           (4.5)
```

They represent the same nonzero generator of `Ext_B^2(S2,S2)`.  The explicit
rank-preserving four-cycle from
`2026-07-11-1925-lollipop-leaf-boundary-rotation.md` succeeds precisely by
moving between these Schanuel-equivalent presentations.  It does not
preserve the active set or even the active count; the selected-count defect
is

```text
q^5 z(z-1).                                             (4.6)
```

Thus quotienting the embedded diagrams down to their common Yoneda class
forgets the mutation that is required, while retaining them as fixed labels
forbids it.

### 4.3 Outward D4: zero-class presentation overlap

For an arm ideal there are five rank-one active indecomposables, again with
zero individual `Ext^2` classes.  Even the number of selected active
presentations has nonzero bivariate defect

```text
-q^6 z(q+1)(z-1)
 (q^3 z^2+q^2 z^2-q^2 z+q z+z+1).                      (4.7)
```

The exact active-set fibers are more asymmetric still.  Hence a successful
nonmonotone bridge must migrate among overlapping zero-class presentations
and change their selected cardinality.  The class `0` contains no rule for
doing this.  This is the multiactive coherence problem seen from the Yoneda
side.

## 5. Verdict and next viable formulation

There are three distinct levels of data.

1. The class `eta_X` in `Ext_B^2` is too coarse: `A3/D4` collapse every
   active presentation to zero, and the lollipop collapses its two different
   middle presentations to one nonzero class.
2. The individual embedded presentations `(R(X),L(X))` are exactly enough
   in the singleton case, by Proposition 1.1 and Theorem 2.  In the
   multiactive case they are too rigid if they must be preserved objectwise.
3. A viable general ``Yoneda bridge category'' must add elementary mutations
   between equivalent presentations **and** the cross-active Hom-image and
   joint-kernel incidence controlling (4.1)--(4.2).  Coherence of those
   mutations, rather than equality of the underlying `Ext^2` classes, is the
   genuine remaining problem.

Accordingly, the strongest non-circular narrower hypothesis supported here
is:

```text
(YS-singleton)
There is one active indecomposable and its marked four-term presentation is
self-dual under an exact duality of mod(A/I).             (5.1)
```

It is proved, covers `A2`, crossing, and bowtie, and makes no use of the OP
identity for `B`.  The lollipop, `A3`, and `D4` are not counterexamples to
the theorem; they identify exactly what must be added before attempting a
multiactive version.

## Proposed ledger changes

- Record as `proved/agent` the singleton marked-shadow formula (1.2) and the
  singleton self-dual bridge theorem: if the unique active indecomposable has
  `delta L(X) ~= R(X)` under an exact duality of `mod(A/I)`, the two
  minimal-ideal boundary families are explicitly rank-bijective.
- Record crossing and bowtie as instances of this theorem via their displayed
  ideal-fixing anti-involutions, rather than merely numerical singleton
  controls.
- Record the Yoneda-class-only multiactive route as obstructed: outward `A3`
  rules out rigid presentation labels, while the lollipop and outward `D4`
  show that a successful bridge must allow state-dependent migration, even
  changing the active count.  Any future Yoneda bridge must include
  cross-active trace/reject incidence and coherent presentation mutations.
