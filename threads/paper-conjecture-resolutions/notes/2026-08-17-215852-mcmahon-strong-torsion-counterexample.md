# McMahon's strong-torsion/maximal-pre-tilting conjecture is false

Date: 2026-08-17T21:58:52+09:00
Agent: Codex (GPT-5)
Evidence status: proved/agent; verified computationally over `GF(2)`

## Exact paper conjecture and interpretation

Jordan McMahon, *Higher support tilting I: higher Auslander algebras of
linearly oriented type A*, arXiv:1808.05184v1, conjectures at TeX lines
535--537 that, for an almost-directed `d`-homological pair `(A,C)` with
`gldim A<=d`, there is a bijection between the `d`-strong torsion classes in
`C` and the maximal support pre-`d`-tilting `A`-modules.

The relevant definitions are at lines 391--440 and 453--459.  In particular,
a pre-`d`-tilting module has projective dimension at most `d` and no positive
self-Ext through degree `d`; a maximal pre-`d`-tilting module cannot be
enlarged by an indecomposable while retaining that property.  The paper says
only that maximal support pre-`d`-tilting is defined similarly.  Accordingly,
modules are counted up to additive equivalence, and support-maximality means
that no indecomposable can be added without enlarging the vertex support.
This is one natural reading of the preceding definition.  A second reading is
suggested by lines 411--425: require `T` to be faithful and pre-`d`-tilting
over the support quotient `A/<e_T>`.  Both readings are checked below.
Requiring maximality against all of `mod A`, rather than only against objects
of `C`, or imposing proper support can only shrink the candidate sets.

The repository's local source catalog was searched by author and by the exact
terminology `strong torsion` and `maximal support pre`.  It contains the v1
source above and no later local resolution of this conjecture.  No web fetch
was used.

## The paper's type-A3 pair

Work over `k=GF(2)` and take the paper's `2`-Auslander algebra of linearly
oriented type `A_3`.  Its displayed bound quiver has arrows

```text
1-a->2, 2-b->4, 2-c->3, 4-d->5, 3-e->5, 5-f->6
```

and relations

```text
ab=0, df=0, bd=ce.
```

The paper states that its displayed `2`-cluster-tilting category `C` makes
`(A,C)` almost directed.  Label its ten indecomposables as

```text
P1=(1,0,0,0,0,0)       P2=(1,1,0,0,0,0)
P3=(1,1,1,0,0,0)       P4=(0,1,0,1,0,0)
P5=(0,1,1,1,1,0)       P6=(0,0,1,0,1,1)
I4=(0,0,0,1,1,0)       I5=(0,0,0,0,1,1)
I6=(0,0,0,0,0,1)       S4=(0,0,0,1,0,0).
```

These are exactly the ten modules displayed in the source.  The verifier uses
right modules over the opposite algebra, so these vectors and labels directly
encode the paper's left-module convention.  It checks `dim A=15` and

```text
pd(S1),...,pd(S6) = 0,1,1,2,2,2,
```

so `gldim A=2`.

## At least 64 strong torsion classes

Let `v_X` be the dimension vector of an indecomposable `X` in `C`.  Suppose
that `ell:Z^6->Z` is nonnegative on all ten vectors and define

```text
T_ell = add{X in ind(C) : ell(v_X)=0}.
```

If `T_ell` is quotient closed, then it is a `2`-strong torsion class.  Indeed,
quotient closure is (T1).  For a `2`-exact sequence

```text
0 -> M0 -> M1 -> M2 -> M3 -> 0
```

the dimension-vector equality is `v_M0+v_M2=v_M1+v_M3`.  If `M0,M2` belong
to `T_ell`, applying `ell` gives

```text
0 = ell(v_M1)+ell(v_M3).
```

Both summands are nonnegative, so `M1` lies in `T_ell`.  The same argument
with the other alternating pair proves the second implication in (T2).  This
is the exposed-face lemma.

The verifier records twelve integral functionals nonnegative on the ten
displayed dimension vectors.  Taking sums of these functionals is equivalent
to intersecting their zero sets and produces `154` distinct explicitly
exposed faces of the dimension-vector cone.  Exact QPA evaluation maps check
which faces are quotient closed inside `C`: there are `64`.  The exposed-face
lemma proves that all `64` are `2`-strong torsion classes, with arbitrary
module multiplicities.  This is a lower bound; no classification of all
strong classes is needed.

## At most 59 maximal support pre-2-tilting modules

Since `gldim A=2`, the projective-dimension condition is automatic.  The exact
Ext census within `C` gives `Ext^1_A(C,C)=0`; the only nonzero ordered
`Ext^2` pairs, all one-dimensional, are

```text
(I4,P1), (I4,P2), (I5,P2), (I5,P4),
(I6,P4), (I6,S4), (S4,P1).
```

Thus a basic object of `C` is pre-`2`-tilting precisely when its set of
indecomposable summands is independent in the seven-edge incompatibility
graph obtained from this list.  There are `232` such subsets.

For each subset, take the union of the six-vertex supports of its summands and
ask whether another compatible indecomposable of `C` supported inside that
union can be added.  Exhausting all `2^10=1024` subsets leaves exactly `40`
support-maximal candidates.  Any maximality test that also permits adding
indecomposables outside `C` can only remove candidates.  Therefore the
conjectured pre-tilting side has cardinality at most `40` under the direct
`A`-pre-tilting reading.

For the broader support-quotient reading, the verifier constructs each of the
vertex quotients `B=A/<e_T>` and regards the supported objects of `C` as
`B`-modules.  Among all `1024` subsets it finds exactly `171` for which

```text
ann_B(T)=0, pd_B(T)<=2, Ext_B^1(T,T)=0=Ext_B^2(T,T).
```

Testing addition of every object of `C` without enlarging support leaves `59`
support-maximal candidates.  Again, allowing additions from all of `mod A` or
requiring proper support can only lower this number.  Thus `59` is an upper
bound under the broader natural reading.

The complete finite certificate, including both maximality counts and the
`40`-count partitioned by vertex support, is recorded in
[`mcmahon-strong-torsion-counterexample.md`](../../../results/paper-conjecture-resolutions/mcmahon-strong-torsion-counterexample.md).

## Refutation

For this almost-directed `2`-homological pair over `GF(2)`, the two sides of
the conjectured bijection have cardinalities satisfying

```text
# {2-strong torsion classes in C} >= 64 > 59
    >= # {maximal support pre-2-tilting modules}.
```

No bijection can exist.  Thus McMahon's formal conjecture is false already in
the paper's own first worked higher-Auslander example.

## Canonical implications

- McMahon's formal strong-torsion/maximal-support-pre-tilting conjecture is
  `refuted` over `GF(2)` for `d=2` and type `A_3`.
- The target is closed for future paper-conjecture selection.
- No claim is made here about a repaired correspondence using a different
  closure axiom or a newly defined restricted class of strong torsion classes.
