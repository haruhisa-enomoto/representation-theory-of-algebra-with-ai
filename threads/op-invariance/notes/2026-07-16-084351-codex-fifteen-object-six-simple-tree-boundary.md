Date: 2026-07-16T08:43:51+09:00
Agent: codex
Type: proof
Campaign: representation-directed-op-algebraically-closed
Strand: realizable-first-contact
Related strands: low-size-sieve, Tits-roots, thin-modules

# The fifteen-object six-simple tree boundary

## Outcome

> **Theorem.** Let `k` be algebraically closed and let `A` be a connected
> basic representation-directed finite-dimensional `k`-algebra with exactly
> fifteen indecomposable modules and six simple modules. If the underlying
> graph of the ordinary quiver of `A` is a tree, then
>
> ```text
> R_Q(A;q)=R_S(A;q).
> ```

Together with the seven-simple theorem, this narrows a possible
fifteen-object counterexample to either

1. a connected six-simple algebra with cyclic underlying graph; or
2. a connected algebra with at most five simples.

The two non-Dynkin six-vertex trees produce six canonical boundary
presentations. Their exact classification and field-independent closure
profiles are preserved in

```text
experiments/op-invariance/representation_directed_n15_six_tree.py
data/op-invariance/representation_directed_n15_six_tree.json
results/op-invariance/representation_directed_n15_six_tree.md.            (0.1)
```

## 1. Graph reduction

Let `r=6`, let `m` be the arrow count, and put

```text
W(Q)=sum_v ( C(indeg(v),2)+C(outdeg(v),2) ).                (1.1)
```

The ordinary quiver is acyclic, simple, and triangle-free, and the explicit
simple, arrow, and same-handed-wedge modules give

```text
15=|ind A| >= 6+m+W(Q).                                    (1.2)
```

In the tree case `m=5`, so `W<=4`. The Dynkin trees `A_6,D_6,E_6` are covered
by the Dynkin-quiver-quotient theorem. For the five-arm star `K_(1,5)`, every
orientation has

```text
W >= min_p ( C(p,2)+C(5-p,2) )=4.                          (1.3)
```

Thus equality holds in (1.2), and the projective-exhaustion lemma gives
`rad^2 A=0`. The same conclusion applies whenever either remaining tree has
`W=4`. Radical-square-zero algebras satisfy graded OP.

There remain the two non-Dynkin trees

1. a degree-four vertex with one subdivided arm; and
2. two adjacent trivalent vertices.

Their minimum wedge count is two. The degree-four-tail tree has relevant
orientations with `W=2,3`; the double-trivalent tree has relevant orientations
with `W=2` (its next possible value is four). These are exactly the
presentations classified in (0.1).

## 2. Why the presentation screen is finite and exact

Because the underlying graph is a tree, there is at most one directed path
between any ordered pair of vertices. Hence every admissible relation is a
scalar multiple of one path. After removing redundant generators, the ideal
is determined by an antichain of directed paths of length at least two, where
antichain means that no chosen path contains another. Thus there are no
unrecorded relation parameters or parallel-path relations in this tree layer.

For each presentation, every nonempty connected vertex set which contains no
zero-relation path supports a thin indecomposable: put `k` at its vertices and
the identity on every induced arrow. These modules are pairwise nonisomorphic.
Presentations with more than fifteen such supports are immediately excluded.

For the remaining presentations we use the exact Tits-root screen, without
assuming that the Tits form is positive definite. Write the Tits form as the
unit form

```text
q(x)=sum_i x_i^2
     -sum_(arrows i->j) x_i x_j
     +sum_(minimal relations i...j) x_i x_j.               (2.1)
```

By the checked representation-directed theorem, `q` is weakly positive on
nonzero nonnegative integral vectors, and dimension vector is a bijection
from the indecomposables to the nonnegative roots `q(x)=1`.

The following elementary descent makes the root enumeration exhaustive.
Let `B` be the symmetric polarization of `q`, and let `x` be a nonsimple
nonnegative root. Since

```text
1=q(x)=sum_i x_i B(x,e_i),                                  (2.2)
```

some `i` with `x_i>0` has `B(x,e_i)>0`. The values
`B(x,e_i)` are half-integral. Moreover `x-e_i` is nonzero and weak positivity
gives

```text
0 < q(x-e_i)=q(x)-2B(x,e_i)+q(e_i)=2-2B(x,e_i).             (2.3)
```

The right side is integral. Consequently `B(x,e_i)=1/2` and

```text
q(x-e_i)=1.                                                 (2.4)
```

Thus every positive root is obtained from a simple root by repeatedly adding
a standard basis vector while retaining Tits value one. The script performs
exactly this finite closure. If it reaches sixteen roots, the presentation is
impossible at `|ind A|=15`; if it stops below fifteen, the dimension-vector
bijection also excludes it.

Up to graph automorphism and passage to the opposite, the screen contains

```text
70 presentations on the degree-four-tail tree,
45 presentations on the double-trivalent tree.             (2.5)
```

Exactly three in each family have fifteen roots. Every one of these thirty
roots is a zero-one vector, and its support is one of the explicit connected
thin modules above. In particular, under the hypothesis `|ind A|=15`, the
displayed fifteen thin modules exhaust `ind A`. This conclusion is over the
given algebraically closed field; the finite-field calculations in (0.1) are
only independent controls.

## 3. The six presentations

The following representatives use the labels in (0.1). The ideal column lists
its minimal zero paths; multiplication is left-to-right.

| name | arrows | minimal zero paths |
|---|---|---|
| `degree4_two_cross_paths` | `0->1,1->2,1->4,5->1,2->3` | `0->1->4`, `1->2->3`, `5->1->2` |
| `degree4_internal_arm` | same | `0->1->2`, `0->1->4`, `5->1->2`, `5->1->4` |
| `degree4_radical_square_zero` | `0->1,1->2,1->4,5->1,3->2` | all four directed length-two paths |
| `double_one_central_path` | `0->1,0->2,3->0,3->4,5->3` | `3->0->1`, `5->3->0`, `5->3->4` |
| `double_two_paths_length_three_zero` | `0->1,0->2,3->0,4->3,5->3` | `3->0->2`, `4->3->0->1`, `5->3->0` |
| `double_balanced_outer_path` | `0->1,2->0,0->3,3->4,5->3` | `0->3->4`, `2->0->1`, `2->0->3` |

The exact symbolic Hom calculation gives three common quotient/submodule
profiles. The first presentation has

```text
P_A(q)=(q+1)^2(q^2+1)(q^2+q+1)^2
       (q^3+q+1)(q^4+2q^3+2q^2+q+1),                      (3.1)

coeff(P_A)=[1,6,20,49,95,152,205,236,234,200,147,92,
            48,20,6,1].                                    (3.2)
```

The second, third, fourth, and sixth presentations have

```text
P_B(q)=[2]_q[3]_q^2[4]_q^2[5]_q,                           (3.3)

coeff(P_B)=[1,6,20,48,91,143,191,220,220,191,143,91,
            48,20,6,1].                                    (3.4)
```

The fifth presentation has

```text
P_C(q)=[2]_q[3]_q[4]_q^4,                                  (3.5)

coeff(P_C)=[1,6,20,49,95,152,206,239,239,206,152,95,
            49,20,6,1].                                    (3.6)
```

In every case

```text
R_Q(A;q)=R_S(A;q)=P_A(q), P_B(q), or P_C(q),               (3.7)
```

as specified above.

## 4. Field-independent closure calculation

For thin modules `X,Y`, put a scalar variable `f_v` at every vertex common to
their supports. Naturality across an arrow imposes only

```text
f_u=f_v,        f_u=0,        or f_v=0.                    (4.1)
```

Thus the union of supports of images of all maps `X->Y` is determined by
equality components and forced-zero components, independently of the field.
For a set `C` of indecomposables,

```text
Y in Fac(add C)
iff the image supports of all maps X->Y, X in C, cover supp(Y),              (4.2)

Y embeds into a sum of objects of C
iff the maps Y->X, X in C, jointly detect every vertex of supp(Y).           (4.3)
```

The calculation in (0.1) exhausts all `2^15` kept sets using (4.2)--(4.3), so
quotients of arbitrary direct sums and embeddings into arbitrary direct sums
are included. It also verifies that the nonzero-Hom graph on the displayed
modules is acyclic. QPA over `GF(2)` and `GF(3)` independently reproduces the
fifteen distinct dimension vectors and all three profile identities, but no
finite-field output is used to extend the theorem's field scope.

## 5. Adversarial audit and remaining boundary

- The presentation classification is up to graph automorphism and opposite,
  with the right-module path convention fixed explicitly.
- No positive-definite Tits bound is assumed. The only Tits-form input is weak
  positivity in the exact representation-directed algebraically closed scope,
  followed by the descent proof (2.2)--(2.4).
- The finite-field calculations are controls, not algebraically closed
  directedness or module-count certificates.
- The closure profiles use traces and joint kernels for arbitrary direct sums,
  not individual quotient/submodule tests.
- This proves only the six-simple **tree** layer at `n=15`. Six-simple cyclic
  graphs and every layer with at most five simples remain open.

## Proposed ledger changes

1. Add the fifteen-object six-simple tree theorem as a durable claim, citing
   the proof and certificate triplet (0.1).
2. Narrow the first possible counterexample at `n=15` to the connected
   six-simple cyclic zone or the connected at-most-five-simple zone.
3. Replace the tree part of the realizable-search opportunity by the
   six-simple unicyclic classification, retaining the exact warning about
   relation spaces when parallel paths occur.
