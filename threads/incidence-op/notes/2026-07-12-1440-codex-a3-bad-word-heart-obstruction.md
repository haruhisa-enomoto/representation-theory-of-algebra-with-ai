Date: 2026-07-12 14:40 JST
Agent: codex
Type: proof

# The asymmetric `A3` PBW words are exactly the non-heart words

## Outcome

The raw one-sided PBW asymmetry for

```text
omega=123212
```

does **not** produce an OP counterexample.  More strongly, it cannot be the
full Hom-forward Hall/PBW word of any connected representation-finite
representation-directed algebra.  This includes every representation-finite
tilted or l-hereditary realization relevant to the incidence campaign.

There are two independent obstructions.

1. A connected representation-directed algebra with three simples and six
   indecomposables is necessarily hereditary of Dynkin type `A3`.
2. The convex root order of `123212` is not Hom-forward for a hereditary
   heart for **any** of the four orientations of `A3`, even after allowing a
   nonstandard Euler/root identification.

The same conclusion holds for all four raw PBW-asymmetric expressions found
in `2026-07-12-1430-codex-hall-pbw-bridge-audit.md`:

```text
123212,  212321,  232123,  321232.                         (0.1)
```

In fact, among the sixteen reduced expressions for `w_0(A3)`, these are
exactly the four expressions which are not sink/source adapted to any
orientation.  Thus the smallest known PBW asymmetry is cleanly separated
from algebraic-heart geometry rather than being a hidden OP counterexample.

The proof also gives two reusable word filters.  If
`beta_1,...,beta_N` is a proposed Hom-forward root word, then:

```text
hereditary heart:  <beta_j,beta_i> <= 0 for every i<j;       (H)

tilted AIRT heart: <beta_f,beta_e> = 0 for first-occurrence
                   positions e<f.                           (P)
```

Condition `(P)` uses the projective-first-occurrence theorem and remains
valid across a tilted wall.  Condition `(H)` is stronger but only hereditary.
It is a useful first filter before any Hall-support/PDS circuit comparison.

## 1. Rank-three directed hearts with six indecomposables

### Lemma 1.1

Let `B` be a connected basic representation-finite algebra over an
algebraically closed field.  If `B` is representation-directed, has three
simple modules, and has six indecomposable modules, then `B` is hereditary of
Dynkin type `A3`.

### Proof

Representation-directedness makes the Gabriel quiver `Q_B` acyclic.  It
also has no parallel arrows.  Indeed, if two parallel arrows survived
between two vertices, quotienting out the third vertex would give the
Kronecker algebra: an admissible ideal contains no length-one relation and
there is no length-two path in that two-vertex acyclic quiver.  This is a
representation-infinite quotient of the representation-finite algebra `B`,
a contradiction.

Hence the underlying simple graph of the connected three-vertex quiver is
either a path or a triangle.

* If it is a path, the only possible admissible relation is the unique
  length-two path in a linear orientation.  With no relation the algebra is
  hereditary `A3` and has six indecomposables.  Killing that path gives the
  radical-square-zero linear Nakayama algebra.  Its indecomposable projective
  lengths are `2,2,1`, so it has exactly `2+2+1=5` indecomposables.  A fork
  orientation has no length-two path and is hereditary.

* If the graph is a triangle, acyclicity gives the transitive orientation

  ```text
  1 -> 2 -> 3,     1 -> 3.
  ```

  Without a relation this is the hereditary algebra of affine underlying
  graph `A~_2`, hence representation infinite.  The only possible
  admissible relation kills the path `1->2->3`.  The resulting algebra has
  at least seven pairwise nonisomorphic indecomposables: the three simples,
  the three two-vertex arrow modules, and the indecomposable projective at
  the unique source, whose support is all three vertices.

Thus six indecomposables occur only in the hereditary `A3` case.  QED

This elementary lemma is slightly stronger than needed.  Assem's exact
classification gives the tilted-only shortcut: every tilted algebra of type
`A3` is a gentle tree, so it is either hereditary `A3` or the zero-relation
line with five indecomposables.  The exact classification statement is at

```text
references/derived/text/assem-tilted-algebras-type-An.txt:38-88,
references/derived/text/assem-simson-skowronski-elements-I.txt:30150-30183.
```

For l-hereditary algebras one can also argue directly.  A killed composable
pair gives a nonzero map between the corresponding representable
projectives which kills the next path, contrary to the defining requirement
that every nonzero map between indecomposable projectives be injective.
Thus the nonhereditary rank-three cases above are not l-hereditary.

## 2. Backward Euler negativity in a hereditary Hom order

Let `H=kQ` be hereditary, and suppose indecomposable modules
`X_1,...,X_N` are in Hom-forward order:

```text
Hom_H(X_j,X_i)=0 for i<j.                                  (2.1)
```

Then, because `H` has global dimension one,

```text
<[X_j],[X_i]>_H
 = dim Hom_H(X_j,X_i)-dim Ext^1_H(X_j,X_i)
 = -dim Ext^1_H(X_j,X_i) <= 0                              (2.2)
```

for every `i<j`.  Any Euler isometry carrying `[X_i]` to a root
`beta_i` transports (2.2) to condition `(H)` in the Outcome.  Thus this
test allows every derived/root identification compatible with one of the
four oriented `A3` Euler forms; it is not merely the observation that the
displayed word fails for one familiar orientation.

## 3. Exact failure for `123212`

For

```text
omega=123212
```

the inversion roots are

```text
beta_1,...,beta_6 = 100,110,111,001,011,010.                (3.1)
```

Use the hereditary Euler convention

```text
<x,y>_Q = sum_r x_r y_r - sum_(r->s in Q) x_r y_s.          (3.2)
```

Every orientation has a positive backward pairing:

| orientation `Q` | forbidden backward pairing |
|---|---|
| `1->2->3` | `<beta_2,beta_1>=1` |
| `1->2<-3` | `<beta_2,beta_1>=1` |
| `1<-2->3` | `<beta_3,beta_2>=1` |
| `1<-2<-3` | `<beta_5,beta_4>=1` |

This contradicts (2.2) in all four cases.  Combining with Lemma 1.1 proves:

### Theorem 3.1

There is no connected three-simple, six-indecomposable,
representation-directed algebra whose complete indecomposable Hall basis is
labelled by the root vectors of `123212` in Hom-forward order.  In
particular `123212` has no full tilted or l-hereditary AIRT/Hall-heart
realization.

The point of Lemma 1.1 is essential here.  In a nonhereditary tilted heart,
`Ext^2` can make a backward Euler pairing positive, so positivity alone is
not a general tilted obstruction.  At rank three and length six, however,
the only possible directed heart is hereditary, and (2.2) becomes decisive.

## 4. All four asymmetric words

The root sequences of the four words (0.1) are

```text
123212 : 100,110,111,001,011,010
212321 : 010,110,100,111,011,001
232123 : 010,011,001,111,110,100
321232 : 001,011,111,100,110,010.                           (4.1)
```

In the following table `>>`, `><`, `<>`, `<<` denote respectively
`1->2->3`, `1->2<-3`, `1<-2->3`, `1<-2<-3`.  An entry `(j,i)` means
`<beta_j,beta_i>=1`, contradicting Hom-forwardness by (2.2).

| word | `>>` | `><` | `<>` | `<<` |
|---|---:|---:|---:|---:|
| `123212` | `(2,1)` | `(2,1)` | `(3,2)` | `(5,4)` |
| `212321` | `(4,2)` | `(4,3)` | `(2,1)` | `(2,1)` |
| `232123` | `(2,1)` | `(4,3)` | `(2,1)` | `(4,2)` |
| `321232` | `(5,4)` | `(2,1)` | `(3,2)` | `(2,1)` |

All entries follow immediately from (3.2) and (4.1).  Hence none of the
four asymmetric words is a hereditary Hom word for any orientation, and
Lemma 1.1 excludes every other directed six-object heart.

There is also a purely Coxeter reading.  In a sink- or source-admissible
sequence, the restriction to the two letters on either edge must alternate:
after reflecting one endpoint, it cannot be chosen again before the other
endpoint has been reflected.  Each word in (0.1) has a repeated `2` in one
of these edge restrictions.  Conversely, the other twelve reduced
expressions split into the four orientation-adapted commutation classes:

```text
1<-2<-3 : 121321, 123121
1<-2->3 : 132132, 132312, 312132, 312312
1->2<-3 : 213213, 213231, 231213, 231231
1->2->3 : 321323, 323123.                                  (4.2)
```

The existing exact QuaGroup certificate proves that precisely the four
words (0.1), and no word in (4.2), have unequal raw right/left coordinate
ideal profiles:

```text
experiments/incidence-op/a3_pbw_one_sided_counterexample.g
data/incidence-op/a3_pbw_one_sided_counterexample.json
results/incidence-op/a3_pbw_one_sided_counterexample.md.
```

Thus, in type `A3`, one-sided raw PBW asymmetry is equivalent to failure of
orientation-adaptedness and occurs in no full directed module heart.

## 5. A reusable tilted-word filter

For completeness, suppose `B=End_H(T)` is a representation-finite tilted
algebra and `Omega` is its AIRT word.  The first occurrence of every simple
reflection labels an indecomposable projective `B`-module; the proof in
`2026-07-12-1405-codex-airt-projective-adapted-root-word.md`, Section 3,
follows directly from AIRT's description of the Ext-projective generators
of `Fac T`.  I independently checked that argument: the last occurrence of
each vertex in the co-sortable word is a summand of `T`, and reversal to the
`a` block makes it the first occurrence.

Let `e<f` be two first-occurrence positions.  Hom-forwardness gives

```text
Hom_B(X_f,X_e)=0,
```

while projectivity of `X_f` kills every higher Ext group.  Hence

```text
<beta_f,beta_e>=0.                                          (5.1)
```

This is condition `(P)`.  For `212321` and `232123`, no orientation of the
`A3` Euler form satisfies (5.1), so they are excluded before using the
rank-three classification.  For `123212` and `321232`, exactly one
orientation survives (5.1), but the later positive pair in Section 4 then
forces a genuinely nonhereditary `Ext^2` contribution.  Lemma 1.1 says that
no six-object rank-three directed heart exists in which that contribution
could occur.

For larger words, `(P)` is a cheap necessary test for any tilted-heart
realization.  Only words passing `(P)` should enter the much harder
Hall-support/PDS rooted-circuit audit.  This does not prove the circuit
lemma, but it prevents arbitrary PBW counterexamples such as (0.1) from
being mistaken for heart counterexamples.

## Proposed ledger changes

- Add `proved/agent`: a connected representation-directed algebra with three
  simples and six indecomposables is hereditary of type `A3`.
- Add `proved/agent`: none of the four raw PBW-asymmetric `A3` words admits a
  full Hom-forward realization by a representation-finite directed, tilted,
  or l-hereditary heart; hence the `123212` calculation is not an OP
  counterexample.
- Add the necessary tilted projective-first-occurrence Euler condition `(P)`
  and hereditary backward-negativity condition `(H)` as realization filters.
- Record that, among all sixteen `w_0(A3)` words, raw one-sided PBW asymmetry
  occurs exactly in the four non-orientation-adapted commutation classes.
