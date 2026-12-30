Date: 2026-07-16T09:55:39+09:00
Agent: codex
Type: proof
Campaign: representation-directed-op-algebraically-closed
Strand: realizable-first-contact
Related strands: low-size-sieve, Tits-roots

# Graded OP through fifteen indecomposables

## Outcome

> **Theorem.** Let `k` be algebraically closed and let `A` be a basic
> representation-directed finite-dimensional `k`-algebra with at most fifteen
> isomorphism classes of indecomposable modules. Then
>
> ```text
> R_Q(A;q)=R_S(A;q).
> ```

Consequently every representation-directed counterexample to graded OP has at
least sixteen indecomposable modules.

Claims 81--86 prove the theorem for `n<=14` and for every connected
fifteen-object algebra with at least five simples. This note closes the
at-most-four-simple zone and the disconnected case. The exact four-cycle
certificate is

```text
experiments/op-invariance/representation_directed_n15_four_simple.py
data/op-invariance/representation_directed_n15_four_simple.json
results/op-invariance/representation_directed_n15_four_simple.md.          (0.1)
```

## 1. Connected algebras with at most four simples

The ordinary quiver of a representation-directed algebra is acyclic, simple,
and triangle-free. If it has `r<=3` vertices, its connected underlying graph is
a Dynkin tree of type `A_r`. The algebra is a quotient of its hereditary path
algebra, so its module category is a full subcategory of the hereditary module
category. It therefore has at most `1,3,6` indecomposables for `r=1,2,3`.

For `r=4`, a connected simple triangle-free graph is either a tree or `C_4`.
The two trees are `A_4,D_4`; every quotient has at most respectively ten or
twelve indecomposables, the numbers of positive roots of those Dynkin types.
Thus only `C_4` requires attention.

## 2. Exact four-cycle classification

Up to graph automorphism and opposite there are three acyclic orientations of
`C_4`:

1. source-sink arms of lengths one and three;
2. the oriented diamond with two arms of length two; and
3. the alternating orientation with two sources and two sinks.

In the first orientation there is no admissible relation involving the
length-one arm. The zero paths on the length-three arm form, up to opposite,
the four antichains

```text
empty, {012}, {0123}, {012,123}.                           (2.1)
```

Their additive Tits-root closures have respectively

```text
12, 11, 10, 8                                               (2.2)
```

elements.

In the diamond orientation the relation space lies in the two-dimensional
span of the parallel length-two paths. The monomial possibilities have
relation-space dimension zero, a coordinate line, or two, and their root
closures have respectively

```text
12, 11, 10.                                                 (2.3)
```

A noncoordinate line normalizes by arrow rescaling to the commutative relation
between the two paths and has eleven roots. The alternating orientation has no
directed path of length two, hence no admissible relation, and has root closure
twelve.

Thus (0.1) enumerates exactly eight monomial presentations, with histogram

```text
8:1, 10:2, 11:2, 12:3,                                    (2.4)
```

and one genuinely binomial presentation, with eleven roots. These are all
relation ideals: `C_4` has only the stated parallel-path pair, and the
length-three orientation has only the nested zero paths in (2.1).

For a representation-directed algebra the Tits form is weakly positive and
Dräxler's dimension-vector theorem identifies indecomposables with its
nonnegative `1`-roots. Additive root descent is therefore exhaustive. Equations
(2.2)--(2.4) show that every connected four-simple case has at most twelve
indecomposables. In particular none lies at `n=15`.

This conditional argument does not mistake a formal small root closure for a
directed algebra: for example, the relation-free affine orientations are not
weakly positive and are excluded before the root count is interpreted. Under
the representation-directed hypothesis weak positivity is automatic.

## 3. Disconnected algebras

If `A=A_1 x ... x A_t`, then

```text
ind A = disjoint-union_i ind A_i,
R_Q(A;q)=product_i R_Q(A_i;q),
R_S(A;q)=product_i R_S(A_i;q).                              (3.1)
```

For a disconnected algebra with fifteen indecomposables, every connected
component has at most fourteen. Claim 81 gives graded OP for each component,
and (3.1) gives graded OP for `A`. Combined with claims 82--86 and Section 2,
this completes the theorem.

## Proposed ledger changes

1. Add the theorem through fifteen indecomposables as a durable claim.
2. Raise the first possible representation-directed counterexample size from
   fifteen to sixteen.
3. Replace the exhausted fifteen-object opportunity by the exact sixteen-object
   discriminator, retaining the arbitrary-field root and Hom safeguards.
