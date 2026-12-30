# Proof audit and direct pruning-fiber proof

Date: 2026-08-12T19:32:05+09:00
Agent: Codex (GPT-5)
Status: proved/agent

## Scope and conclusion

Klász and Marczinzik ask for an explicit enumeration of Auslander-regular
linear Nakayama algebras with `n` simple modules in arXiv:2508.19079v1,
`source/main.tex`, lines 1392--1395.  In the connected split quiver-algebra
scope used there, the functional equation recorded in the paper-resolution
umbrella is correct.  This note audits both its homological reduction and its
generating-function argument.

The proof can be shortened.  The former exceptional-level statistic is
unnecessary: the leaf-expansion fiber can be written directly in terms of the
number of algebra components of the pruned parent word.  The resulting proof
below is the preferred manuscript proof.

## Audit of the Nakayama-to-tree reduction

Let `c=(c_1,...,c_n)` be the Kupisch series of a connected split linear
Nakayama algebra, put `f(i)=i+c_i`, and define

```text
g(j)=max({0} union {i<j : f(i)<=j}).
```

Because `c_i<=c_(i+1)+1`, the function `f` is nondecreasing.  Hence `g` is
nondecreasing, `g(1)=0`, and `g(j)<=j-2` for `j>=2`.  Conversely, from any
such parent word one recovers

```text
f(i)-1=max{j:g(j)<i},
```

so this is a bijection between connected Kupisch series and breadth-first
ordered rooted trees on the nonroot vertices `1,...,n`.

Write `q_i=#{j:g(j)=i}`.  Directly from the two inverse formulas,

```text
q_i=f(i+1)-f(i).
```

For `i<n`, the radical of `P(i)` is projective exactly when
`f(i+1)=f(i)`.  Thus `pdim S_i=1` exactly when `q_i=0`, or equivalently when
vertex `i` is a leaf.

Now let `i<n` be a leaf and put `p=g(i)`.  The injective envelope of `S_i` is
the interval from `p+1` through `i`.  Its projective dimension is at most one
exactly when

```text
f(p+1)=i+1  or  f(p+1)=f(i+1).
```

The first equality says that `i` is the last child of `p`.  By
`q_h=f(h+1)-f(h)`, the second says that every vertex
`p+1,...,i` is a leaf.  Shen's `2`-Gorenstein criterion for Nakayama algebras,
arXiv:2607.17497v1, TeX lines 964--1006, therefore becomes the local rule

```text
each leaf i is the last child of g(i),
or every vertex g(i)+1,...,i is a leaf.
```

Here is the exact syzygy-filtration calculation.  List the nonroot nonleaves
as `i_1<...<i_m`.  The base modules are the consecutive intervals

```text
nabla(n)=[1,f(1)),
nabla(i_s)=[f(i_s),f(i_s+1))  for 1<=s<=m.
```

Thus their tops are `1,f(i_1),...,f(i_m)`.  The first base module is `P(1)`
itself and gives a simple direct factor of the syzygy-filtered algebra.  The
projective belonging to the base-module top `f(i_s)` has one base-filtration
factor for every nonleaf `i_r` satisfying

```text
i_s<=i_r<f(i_s).                                  (*)
```

Let `bar(g)` be the parent word induced on the nonleaves, so that
`bar(g)(r)=t` when `g(i_r)=i_t`, with value zero when `g(i_r)=0`.  This is
well defined because the parent of a retained vertex is either the root or is
itself a nonleaf.  The inverse parent formula gives

```text
bar(g)(r)<s  iff  g(i_r)<i_s  iff  i_r<f(i_s).
```

Consequently the Kupisch length recovered from `bar(g)` is exactly the number
of indices in (*).  The nontrivial linear factor of the syzygy-filtered
algebra therefore has the parent word obtained by deleting every leaf and
relabeling the remaining vertices in breadth-first order.  This also agrees
with Shen's displayed reduction `(3,3,3,3,3,2,1)` to `(1,3,3,2,1)` at source
lines 891--898.

Shen proves that a Nakayama algebra is Auslander-Gorenstein exactly when it is
`2`-Gorenstein and its syzygy-filtered algebra is Auslander-Gorenstein, and
equivalently when every iterated syzygy-filtered algebra is `2`-Gorenstein;
see source lines 1189--1304.  The theorem is stated under conditions (N1) and
(N2) at lines 733--741, which hold for the split linear quiver algebras counted
here.  Linear Nakayama algebras have finite global dimension.  Consequently,
the original algebra is Auslander regular exactly when the local leaf rule
holds after every iterated pruning, component by component.

This also explains the scope guard: the argument does not by itself enumerate
arbitrary nonsplit Nakayama species.

## Component bookkeeping

Call a parent word satisfying the leaf rule under every pruning
`admissible`.  Concatenating connected parent words is represented in the
global breadth-first tree by making the terminal vertex of each component the
parent of the first vertex of the next component.  At such a bridge only that
terminal vertex changes from a leaf to a nonleaf.  Hence a word is admissible
exactly when each of its algebra components is admissible.

If a word has connected components `S_1,...,S_k`, and `lambda` and `nu` count
its nonroot leaves and nonroot nonleaves in the global tree, then

```text
lambda(S)=sum_i lambda(S_i)-(k-1),
nu(S)=sum_i nu(S_i)+(k-1).                         (1)
```

## Direct pruning-fiber lemma

Let `S` be a nonempty admissible parent word with `lambda` nonroot leaves,
`nu` nonroot nonleaves, and `k` algebra components.  Reconstruct an admissible
word `T` with `prune(T)=S` by adding new leaves.  If `x` marks the new leaves,
then the complete fiber has generating series

```text
x^lambda (1+x)^(nu+1)/(1-x)^(k+1).                (2)
```

Indeed, every leaf of `S` must receive one new child in order to survive the
pruning, giving `x^lambda`.  Every nonleaf of `S`, including the root, may
receive one optional final leaf after its old children, giving
`(1+x)^(nu+1)`.

The local leaf rule permits an arbitrary prefix of new leaves before the old
children precisely on a level whose unique nonleaf is its last vertex.  Such
a level is the beginning of an algebra component: if the vertex is `v`, the
next vertex has parent `v`, so the parent word has a component cut there, and
the converse is immediate from breadth-first order.  There are therefore
exactly `k` such prefixes.  Finally, the last vertex on the deepest level may
receive any positive number of children; after the mandatory child this gives
one further geometric factor.  These `k+1` independent geometric choices give
the denominator in (2).

Conversely, a leaf inserted by these rules is either the last child of its
parent or has only leaves between its parent and itself.  Thus every listed
expansion satisfies the local rule, and pruning recovers `S`.  Formula (2) is
bijective.

This single lemma replaces the separate exceptional-level statistic and the
later proof that it equals the number of components.

## Functional equation

Let `D(x,y)` count connected admissible parent words by nonroot leaves and
nonroot nonleaves:

```text
D(x,y)=sum_S x^lambda(S)y^nu(S),
B(x,y)=(y/x)D(x,y).
```

Every connected word has a nonroot leaf, so `B` is a formal power series.  By
(1), the series of all nonempty admissible parent words is

```text
F(x,y)=D(x,y)/(1-(y/x)D(x,y)).                    (3)
```

Count the same class by pruning once.  An empty skeleton gives a nonempty
star, contributing `x/(1-x)`.  For a nonempty skeleton set

```text
X=xy,  Y=y(1+x),  r=1/(1-x).
```

In (2), an old skeleton leaf contributes `X`, an old skeleton nonleaf
contributes `Y`, and each algebra component contributes `r`.  Summing ordered
components gives

```text
F(x,y)=x/(1-x)
       +(1+x)/(1-x) * rD(X,Y)/(1-r(Y/X)D(X,Y)).    (4)
```

Put `B_0=B(xy,y(1+x))`.  Using `D=(x/y)B`, the left side of (4) is

```text
(x/y)B/(1-B),
```

while the right side simplifies to `x/(1-x-B_0)`.  Therefore

```text
B(x,y)(1-x+y-B(xy,y(1+x)))=y,
```

or

```text
B(x,y)=y/(1-x+y-B(xy,y(1+x))).                    (5)
```

A connected word with `n` nonroot vertices contributes total degree `n` to
`B`.  Thus, if `a_n` is the number of connected basic split
Auslander-regular linear Nakayama algebras with `n` simple modules, then

```text
sum_(n>=1) a_n z^n=B(z,z).                        (6)
```

Equation (5) determines `B` uniquely by total degree.  After multiplication,

```text
B=y+xB-yB+B B(xy,y(1+x)).
```

The degree-`n` part on the right uses only lower-degree parts of `B`, apart
from the degree-`n` term isolated on the left.  This proves both uniqueness
and effective coefficient extraction.  The explicit double-sum recurrence in
the earlier note is algebraically correct but is not needed in the main proof.

## Simplification outcome

The bivariate series records exactly the extra statistic required by pruning.
Rank alone is not closed under the operation: the admissible connected parent
words `(0,0,0)` and `(0,0,1)` have the same size but different leaf counts,
and (2) gives them different pruning fibers.  This does not exclude a new
bijection or an unrelated scalar formula, but it explains why simply summing
over the leaf statistic loses the information used by this proof.

One can rewrite (5) as a one-variable continued fraction along the iterates of
`(x,y) -> (xy,y(1+x))`, but the coefficients then satisfy a nonlinear
auxiliary recurrence and the tail needs a formal convergence convention.  It
is longer than (5) and does not simplify coefficient extraction.  The
bivariate equation is therefore retained as the preferred formula; the
substantive simplification is the direct pruning-fiber proof.

The complete connected Kupisch-series census through rank fourteen agrees
with (5), as does the inverse Auslander--Reiten criterion; the Coxeter test
also agrees through rank eleven.  These checks are recorded in
[`linear-nakayama-auslander-regular-enumeration.md`](../../../results/paper-conjecture-resolutions/linear-nakayama-auslander-regular-enumeration.md).

## Canonical implications

- The functional equation and its full connected split-linear-Nakayama scope
  survive the proof audit.
- The direct pruning-fiber lemma is the preferred proof mechanism for the
  manuscript.
- No simpler scalar formula is presently established; the bivariate
  leaf/nonleaf refinement remains mathematically motivated rather than an
  artifact of the earlier derivation.
