Date: 2026-07-16T07:49:59+09:00
Agent: codex
Type: proof
Campaign: representation-directed-op-algebraically-closed
Strand: realizable-first-contact
Related strands: low-size-sieve, no-band-strings, Tits-roots

# The fourteen-object boundary with at least six simples

## Outcome

> **Theorem.** Let `k` be algebraically closed and let `A` be a connected
> basic representation-directed finite-dimensional `k`-algebra with exactly
> fourteen indecomposable modules. If `A` has at least six simple modules,
> then
>
> ```text
> R_Q(A;q)=R_S(A;q).
> ```

The only new cases beyond Dynkin-quiver quotients and radical-square-zero
algebras are five monomial gentle tree algebras with six simples. All five
have the field-independent profile

```text
[2]_q [3]_q^2 [4]_q^3
= 1+6q+20q^2+48q^3+90q^4+138q^5+177q^6+192q^7
  +177q^8+138q^9+90q^10+48q^11+20q^12+6q^13+q^14.       (0.1)
```

The exact classification and direct-sum-safe thin-string calculation are
preserved in

```text
experiments/op-invariance/representation_directed_n14_six_simple.py
data/op-invariance/representation_directed_n14_six_simple.json
results/op-invariance/representation_directed_n14_six_simple.md.          (0.2)
```

## 1. Counting restrictions

Use the notation and proved restrictions of the eleven-through-thirteen
object theorems. For a connected algebra, let `r` be the number of simples,
`m` the number of arrows in its ordinary quiver, and

```text
W(Q)=sum_v ( C(indeg(v),2)+C(outdeg(v),2) ).                (1.1)
```

The ordinary quiver is acyclic, simple, and triangle-free, and the simple,
arrow, and same-handed-wedge modules give

```text
14=|ind A| >= r+m+W(Q).                                    (1.2)
```

Every graph cycle contributes at least two wedges. We also use the corrected
projective-exhaustion lemma

```text
|ind A|=r+m+W(Q)  =>  rad^2 A=0.                           (1.3)
```

Since `m>=r-1`, (1.2) gives `r<=7`.

## 2. Seven simples

Here `m=6`, so the underlying graph is a tree and `W<=1`. A tree on seven
vertices with no vertex of degree at least four and at most one trivalent
vertex is one of the Dynkin trees `A_7,D_7,E_7`, or the three-arm tree with
arm lengths `(2,2,2)`. The Dynkin cases satisfy OP by the Dynkin-quotient
theorem. In the last case the trivalent vertex contributes `W>=1`; hence
`W=1`, equality holds in (1.2), and (1.3) reduces the algebra to the proved
radical-square-zero class.

## 3. Six simples: graph reduction

If the underlying graph has a cycle, then `m>=6` and `W>=2`. Thus (1.2)
forces `m=6,W=2` and equality, so (1.3) again gives radical-square-zero.
Larger cyclomatic number is impossible.

It remains to take `m=5`, so the underlying graph is a tree and `W<=3`.
The Dynkin trees `A_6,D_6,E_6` are covered by the Dynkin-quotient theorem.
Among the other three trees on six vertices, the five-arm star has

```text
min_p ( C(p,2)+C(5-p,2) )=4                               (3.1)
```

and is impossible. The two remaining trees are

1. a degree-four center with one subdivided arm; and
2. two adjacent trivalent vertices.

Their minimum wedge count is two. If `W=3`, equality in (1.2) again gives
radical-square-zero. Hence only `W=2` and

```text
r+m+W=13                                                   (3.2)
```

remain.

Each surviving directed length-two path supports a thin three-vertex path
module outside the thirteen modules counted in (3.2). Distinct paths give
distinct supports. Thus at fourteen objects at most one directed length-two
path can survive. A surviving directed path of length at least three would
already contain two surviving length-two subpaths, so none occurs. Since the
underlying graph is a tree, there are no parallel paths and every admissible
relation is monomial. We have therefore reduced to the zero/one-survivor
presentations exhausted in (0.2).

## 4. The finite presentation classification

Up to automorphisms of the underlying tree and passage to the opposite, the
degree-four-tail tree has four `W=2` presentations, with numbers of strings

```text
13, 14, 14, 15.                                            (4.1)
```

The double-trivalent tree has nine, with numbers of strings

```text
13, 13, 14, 14, 14, 14, 15, 15, 16.                       (4.2)
```

This leaves precisely six fourteen-object presentations. One is
radical-square-zero and is already covered. Representatives of the five new
ones are listed below; every unlisted length-two path is zero.

```text
degree-four tail:
  arrows 0->1->2, 0->3, 4->0, 5->0;
  survivor 4->0->1 or 4->0->3.

double trivalent, family I:
  arrows 0->1, 0->2, 3->0, 1->4, 1->5;
  survivor 3->0->1 or 3->0->2.

double trivalent, balanced family:
  arrows 0->1, 2->0, 3->0, 1->4, 1->5;
  survivor 0->1->4.                                        (4.3)
```

The remaining radical-square-zero representative has arrows

```text
0->1, 0->2, 3->0, 1->4, 5->1.                             (4.4)
```

Its profile, independently also supplied by the radical-square-zero theorem,
is

```text
[2]_q [3]_q^3 [4]_q [5]_q.                                (4.5)
```

## 5. Field-independent profile calculation

Every presentation in (4.3) is a monomial gentle algebra whose underlying
undirected graph is a tree. Hence there are no bands, a string cannot repeat
a vertex, and its support is a permitted simple path. Thus the string list is
finite and is determined purely by the zero relations.

For completeness, the morphism calculation used in (0.2) is also
field-independent. If `X,Y` are thin strings, put a scalar variable `f_v` at
each vertex common to their supports. Naturality across an arrow imposes only

```text
f_u=f_v,        f_u=0,        or f_v=0.                    (5.1)
```

Consequently the supports of images of all maps `X->Y` are the nonzero
connected components of this equality system; this description is the same
over every field. For a set `C` of strings,

```text
Y in Fac(C)
iff the union of the supports of images of all maps X->Y, X in C,
    equals supp(Y),                                         (5.2)
```

because `Y` is thin. Dually,

```text
Y embeds into a sum of objects of C
iff the union of supports detected by all maps Y->X, X in C,
    equals supp(Y).                                         (5.3)
```

Equations (5.2)--(5.3) include maps from arbitrary finite direct sums, not
only quotients or submodules of individual indecomposables. Exhausting the
`2^14` subsets gives (0.1) on both sides for each of the five presentations.
The same morphism equations show that their nonzero-Hom graphs are acyclic,
so all five are actual representation-directed boundary cases rather than
merely formal presentations.

## 6. Consequence and remaining fourteen-object zone

If an algebra with fourteen indecomposables is disconnected, every connected
component has at most thirteen indecomposables, so claim 80 applies to every
component and the profiles multiply. Thus any fourteen-object
representation-directed counterexample must be connected and have at most
five simples.

The five-simple tree case is already covered by the argument in the
thirteen-object theorem: Dynkin trees are Dynkin-quiver quotients, the balanced
four-arm star is self-opposite, and the other star orientations have at least
fifteen indecomposables when `rad^2` is nonzero. The unresolved fourteen-object
zone is therefore the five-simple cyclic zone: five-edge unicyclic graphs and
the six-edge graph `K_{2,3}`, with one or two modules beyond the
simple/arrow/wedge layer.

## Proposed ledger changes

1. Add the theorem that every fourteen-object representation-directed algebra
   over an algebraically closed field with at least six simples satisfies
   graded OP.
2. Record the five new non-radical six-simple profiles (0.1) and cite the
   permanent certificate (0.2).
3. Narrow the possible fourteen-object counterexample to the connected
   five-simple cyclic zone.
