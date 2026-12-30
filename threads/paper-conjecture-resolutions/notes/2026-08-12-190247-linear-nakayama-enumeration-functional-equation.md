# Explicit enumeration of Auslander-regular linear Nakayama algebras

Date: 2026-08-12T19:02:47+09:00
Agent: Codex (GPT-5)

## Paper problem

Klász and Marczinzik ask for an explicit enumeration of Auslander-regular
linear Nakayama algebras with `n` simple modules in arXiv:2508.19079v1,
`source/main.tex`, lines 1392--1395.  The literature audit and the homological
reduction to recursively admissible breadth-first trees are recorded in
[`2026-08-12-183215-linear-nakayama-enumeration-frontier.md`](2026-08-12-183215-linear-nakayama-enumeration-frontier.md).

This note solves the enumeration problem by a bivariate generating function.

## Enumeration theorem

Let `a_n` be the number of Morita-equivalence classes of connected basic
Auslander-regular linear Nakayama algebras with `n` simple modules.  There is a
unique formal power series `B(x,y)` with zero constant term satisfying

```text
                         y
B(x,y) = ---------------------------------- .                 (1)
         1 - x + y - B(xy, y(1+x))
```

Then

```text
sum_{n>=1} a_n z^n = B(z,z).                                 (2)
```

In particular, (1) is an effective exact enumeration: its coefficients are
determined successively by total degree.  Its first thirty values are

```text
1, 1, 2, 4, 9, 21, 50, 121, 297, 736,
1836, 4605, 11603, 29344, 74436, 189296, 482417, 1231659,
3149455, 8064296, 20673187, 53051094, 136261538, 350266461,
901013142, 2319196040, 5972945593, 15390729672, 39675956007,
102323131682.
```

The theorem is `proved/agent`.  The first fourteen values were also checked
against the independent inverse Auslander--Reiten-map census; see the result
record linked below.

## Tree model

A connected rank-`n` linear Nakayama algebra is encoded by a nondecreasing
parent word `p(1),...,p(n)` with `p(1)=0` and `p(i)<=i-2` for `i>=2`.
Allowing `p(i)=i-1` concatenates connected components.  As proved in the
frontier note, Auslander regularity is equivalent to the following recursive
condition on the associated breadth-first ordered tree:

1. every leaf satisfies the local `2`-Gorenstein leaf condition; and
2. the tree obtained by deleting all leaves satisfies the same condition,
   component by component.

Call such a parent word admissible.  Deleting its leaves is called pruning.

The global tree convention is compatible with algebra components.  If `P*Q`
denotes concatenation of two connected parent words, the new bridge makes only
the terminal leaf of `P` into a nonleaf.  Hence the local leaf condition on
`P*Q` is exactly the componentwise condition.  Moreover,

```text
prune(P*Q) = prune(P) * (0) * prune(Q),
```

with empty factors omitted: the terminal vertex of `P` survives because it is
the parent of the first vertex of `Q`, and it becomes the singleton component
shown above.  Induction on height therefore shows that global recursive
admissibility is equivalent to admissibility of every connected component.
This justifies using one rooted tree for an ordered product of components.

For a nonempty parent word `S`, let `lambda(S)` and `nu(S)` be the numbers of
nonroot leaves and nonroot nonleaves.  If `S` is connected, define

```text
D(x,y) = sum_S x^lambda(S) y^nu(S),
B(x,y) = (y/x) D(x,y).
```

Every finite rooted tree has a nonroot leaf, so `B` is a genuine formal power
series.  A connected term with `n` nonroot vertices has total degree `n` in
`B`; hence `B(z,z)` is the desired ordinary generating function.

## Leaf-expansion lemma

Fix an admissible pruned tree `S`, and reconstruct a tree `T` with
`prune(T)=S` by inserting new leaves.  Let `u(S)` be the number of nonterminal
levels of `S` on which the unique nonleaf is the last vertex of the level.
Counting new leaves with `t`, the allowed expansions are

```text
E_S(t) = t^L (1+t)^N / (1-t)^(u(S)+1),                       (3)
```

where `L,N` count leaves and nonleaves of `S`, including the root.  For the
root-only tree, (3) reads `t/(1-t)`.

To prove (3), inspect the children of each vertex in breadth-first order.

- A leaf of `S` must receive one new leaf child, while a nonleaf of `S` may
  receive one optional final leaf child.
- No new leaf can occur between old children.  A prefix of arbitrarily many
  new leaves before the first old child is possible exactly when the parent is
  the unique nonleaf and the last vertex on its level.  Each such level gives
  one factor `(1-t)^(-1)`.
- The last vertex on the deepest level may receive any positive number of new
  leaf children, giving the final factor `(1-t)^(-1)` beyond the mandatory
  leaf factor.

These choices are independent.  Conversely, every listed choice satisfies
the leaf condition: a non-final inserted leaf has only leaves between its
parent and itself.  Thus (3) is an exact bijective count, not merely a
necessary condition.

## Components remove the apparent extra statistic

The statistic `u(S)` has a simple interpretation.  A nonterminal level has a
unique nonleaf at its last vertex `v` exactly when the first vertex of the
next level is `v+1` and has parent `v`.  In the parent word this is precisely
a cut `p(v+1)=v`.  Therefore

```text
u(S) = number of connected components of S.                  (4)
```

There is one such level for the first component, beginning with the root, and
one for every later cut.

Concatenating `k` connected parent words changes the leaf statistics by

```text
lambda(S) = sum_i lambda(S_i) - (k-1),
nu(S)     = sum_i nu(S_i)     + (k-1),                       (5)
```

because the last leaf of each preceding component becomes the parent of the
first vertex of the next component.

## Derivation of the functional equation

By (5), the bivariate series of all nonempty admissible parent words is

```text
D(x,y) / (1 - y D(x,y)/x).
```

Now obtain the same class by pruning once and applying (3).  The empty
skeleton contributes `x/(1-x)`.  For a nonempty skeleton put

```text
X = xy,       Y = y(1+x),       r = 1/(1-x).
```

An old skeleton leaf contributes `X`, an old nonleaf contributes `Y`, and
each component contributes `r`; the root supplies the remaining factor
`(1+x)/(1-x)`.  Equations (4)--(5) therefore give

```text
D(x,y) / (1-yD(x,y)/x)
  = x/(1-x)
    + (1+x)/(1-x) * rD(X,Y) / (1-r(Y/X)D(X,Y)).              (6)
```

Use `D=(x/y)B` in (6), and set `B_0=B(xy,y(1+x))`.  The left side becomes
`xB/(y(1-B))`, while the right side simplifies to `x/(1-x-B_0)`.
Solving for `B` gives exactly (1).

Finally, (1) determines `B` uniquely by induction on total degree.  More
explicitly, write

```text
B(x,y) = sum_{r>=0,s>=1} b_(r,s) x^r y^s.
```

With coefficients having a negative index interpreted as zero,

```text
b_(r,s) = [r=0,s=1] + b_(r-1,s) - b_(r,s-1) + P_(r,s),      (7)
```

where

```text
P_(r,s) = sum b_(a,b) b_(u,v) binom(v,j)
```

over `a+u+j=r`, `b+u+v=s`, and `0<=j<=v`.  Every coefficient in this sum has
smaller total degree than `r+s`.  Thus (7) is a finite coefficient recurrence,
and

```text
a_n = sum_{r+s=n} b_(r,s).
```

## Computational audit

The exact coefficient recurrence is implemented in
[`linear_nakayama_auslander_regular_enumeration.py`](../../../experiments/paper-conjecture-resolutions/linear_nakayama_auslander_regular_enumeration.py).
It agrees through rank fourteen with all `1033412` connected Kupisch series
tested by the inverse Auslander--Reiten criterion and the recursive pruning
criterion.  The Coxeter leading-position criterion independently agrees
through rank eleven.  The manifest is
[`linear-nakayama-auslander-regular-enumeration.md`](../../../results/paper-conjecture-resolutions/linear-nakayama-auslander-regular-enumeration.md).

## Canonical implications

- The explicit-enumeration problem of Klász--Marczinzik is solved at its full
  connected linear-Nakayama scope.
- The answer is the unique bivariate functional equation (1), specialized by
  (2), with the finite coefficient recurrence (7).
- The earlier OEIS `A092422`/`A092423` coincidence remains only a false initial
  segment and is not part of the formula.
