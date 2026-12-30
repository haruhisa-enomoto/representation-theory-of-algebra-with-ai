# The first exceptionality defect of image-closed root bases

Date: 2026-08-13T22:51:00+09:00
Agent: codex
Type: proof and literature synthesis
Strand: categorical-spine

## Summary

Let `A=k(1->...->n)` over an arbitrary field, and let `RB_n` be the
image-closed root-basis subcategories from Claim 41.  Define the
*exceptionality defect*

```text
excdef(C)=#{(X,Y) in ind(C)^2:
             Hom_A(Y,X)!=0 and Ext_A^1(X,Y)!=0}.     (1)
```

Then `excdef(C)` is exactly the number of crossing pairs in the interval-
chord tree of `C`.  In particular,

```text
excdef(C)=0
 iff C is the support of a complete exceptional sequence.     (2)
```

Thus

```text
RB_n(q)=sum_(C in RB_n)q^excdef(C)                    (3)
```

is a homological interpolation between Araya's ternary-Catalan exceptional
supports and the generalized-Catalan image-closed root bases:

```text
RB_n(0)={1/(2n+1)}binom(3n,n),
RB_n(1)=a_n.                                          (4)
```

The first positive coefficient has the unexpectedly simple closed form

```text
[q]RB_n(q)=binom(3n-2,n-3)             (n>=3).        (5)
```

If `S=1+xS^3` is the ternary-Catalan series, the all-rank form is

```text
sum_(n>=3)[q]RB_n(q)x^n
 =x^3 S^7/{1-3xS^2}
 =x^3 S^4 S'.                                        (6)
```

There is also a categorical repair theorem.  If `excdef(C)=1`, let `(X,Y)`
be its unique bad ordered pair and let `f:Y->X` be nonzero.  Its kernel,
image, cokernel, and the other middle-term interval give four distinguished
one-summand replacements of `C`, each of which is a complete-exceptional-
sequence support.  Hence every minimally non-exceptional image-closed root
basis is surrounded by four canonical exceptional repairs.

Equations (1)--(6) and the repair theorem are `proved/agent`.  Araya's
exceptional-support classification is `proved/literature`.  Noy's classical
root-degree decomposition of noncrossing trees is used in the enumeration;
the marked-gap refinement and its representation-theoretic interpretation
are new here.

## 1. Hom--Ext pairs are precisely chord crossings

For intervals `X=M[p,q]` and `Y=M[r,s]` in the equioriented path, the usual
interval calculus gives

```text
Hom_A(Y,X)!=0  iff  p<=r<=q<=s,
Ext_A^1(X,Y)!=0 iff p+1<=r<=q+1<=s.                  (7)
```

Both hold exactly when

```text
p<r<q+1<s+1.                                         (8)
```

Under the chord map

```text
M[u,v] |-> {u,v+1},
```

condition (8) says precisely that the chords of `X` and `Y` cross.  The
orientation of the ordered pair is forced, so every crossing contributes
one to (1).  Claim 41 identifies the noncrossing root bases with Araya's
complete exceptional supports, proving (2)--(4).

The first nontrivial row is

```text
RB_3(q)=12+q.                                        (9)
```

The unique positive-defect object in (9) is
`add(M[1,2] direct-sum S_2 direct-sum M[2,3])` from Claim 41.  Only the
constant and linear coefficients are asserted in all ranks here.

## 2. The unique morphism diamond

Suppose `excdef(C)=1`.  Write the unique crossing pair as

```text
X=M[a,c-1],  Y=M[b,d-1],       a<b<c<d.             (10)
```

Image closure forces

```text
Z=M[b,c-1] in C.                                     (11)
```

For a nonzero `f:Y->X`, put

```text
K=ker f=M[c,d-1],
Q=coker f=M[a,b-1],
U=M[a,d-1].                                          (12)
```

The six intervals occur in the exact diamond

```text
0 -> K -> Y -> Z -> 0,
0 -> Z -> X -> Q -> 0,
0 -> Y -> U direct-sum Z -> X -> 0.                 (13)
```

The last sequence is the unique nonsplit extension represented by the
one-dimensional space `Ext_A^1(X,Y)`.

In chord coordinates, the tree `T(C)` contains

```text
{a,c}, {b,c}, {b,d}.                                 (14)
```

The following four basis exchanges replace one of the crossing chords by a
side or the outer chord of the quadrilateral:

```text
C-X+Q,    C-Y+K,    C-X+U,    C-Y+U.                (15)
```

All four new chord sets are trees.  For example, deleting `{a,c}` separates
`a` from the component containing `b,c,d`, so either `{a,b}` or `{a,d}`
reconnects the two components; the other two exchanges are symmetric.
They are noncrossing.  Indeed, all retained old edges were mutually
noncrossing.  An old edge crossing the new side `{a,b}` would cross either
`{a,c}` or `{b,c}`; an old edge crossing `{c,d}` would cross either `{b,c}`
or `{b,d}`.  An old edge crossing the outer chord `{a,d}` would cross
`{a,c}` or `{b,d}`.  Each case contradicts uniqueness of the original
crossing.  By Araya's theorem, every category in (15) is the support of a
complete exceptional sequence.

These are four canonical repairs, not necessarily all exceptional supports
at basis-exchange distance one from `C`.

## 3. Canonical resolution to a pointed exceptional support

Choose the first repair in (15):

```text
R(C)=C-X+Q.                                          (16)
```

Its chord tree is noncrossing and contains the three-edge fan

```text
{a,b}, {b,c}, {b,d}.                                 (17)
```

Moreover, `{a,b}` uses the smallest neighbor of `b`, while `{b,c}` and
`{b,d}` use the two largest neighbors of `b`.  Indeed, a neighbor of `b`
smaller than `a`, or a neighbor larger than `c` other than `d`, would give a
second edge crossing `{a,c}` in the original tree.

Conversely, let `R` be a noncrossing spanning tree on `[n+1]`, and let `b`
be a vertex with at least one neighbor to its left and at least two neighbors
to its right.  Let

```text
a=the smallest neighbor of b,
c<d=the two largest neighbors of b.                  (18)
```

Replace `{a,b}` by `{a,c}`.  The result is a tree and has exactly one
crossing, namely `{a,c}` with `{b,d}`; its forced middle edge `{b,c}` is
present.  For uniqueness, let `{x,y}` be another edge crossing `{a,c}`.
If `a<x<c<y`, then it crosses `{a,b}` when `x<b`, crosses `{b,c}` when
`b<x`, and, when `x=b`, extremality forces `{x,y}={b,d}`.  The case
`x<a<y<c` is analogous, using the smallest-neighbor condition at `b`.
The new tree is therefore crossing-internally closed.

This proves the bijection

```text
{C in RB_n:excdef(C)=1}
  ~= {(R,b):R a noncrossing tree on [n+1],
             b has left-degree >=1 and right-degree >=2}.      (19)
```

It is the object-level form of the first exceptionality defect.

## 4. Enumeration of the pointed exceptional supports

Let `N=n+1`.  Rotate a pair `(R,b)` from (19) so that `b` becomes vertex
`1`.  The old linear-order cut becomes a marked gap `p`.  If the neighbors
of `1` are

```text
k_1<...<k_d,
```

then the condition in (19) says that, for some `2<=r<=d-1`,

```text
k_r<=p<k_(r+1).                                      (20)
```

Thus the interval between the `r`th and `(r+1)`st neighbors contributes
weight `k_(r+1)-k_r`.

We use the standard noncrossing-tree root decomposition.  If the root has
degree `d`, cutting at its incident edges gives `2d` independently chosen
noncrossing trees.  For the interval between two consecutive neighbors, the
two corresponding tree sizes `u,v` satisfy

```text
u+v-1=k_(r+1)-k_r.                                   (21)
```

This is Noy's Lemma 2.1, but (21) also proves the required refinement
directly.

Let

```text
S=1+xS^3,
T=xS,
W=2xTT'-T^2.                                         (22)
```

Here `T` counts a noncrossing tree by vertices, while `W` counts an ordered
pair of such trees with weight `u+v-1`.  For root degree `d`, there are
`d-2` choices of the distinguished interval in (20), and the component-size
overlap contributes the usual correction `x^(1-d)`.  Hence the vertex-size
generating function for (19) is

```text
P(x)=W sum_(d>=3)(d-2)x^(1-d)T^(2d-2)
    =W{(xS^2)^2/{(1-xS^2)^2}}.                       (23)
```

Differentiate `S=1+xS^3` to obtain

```text
S'=S^3/{1-3xS^2},       1-xS^2=1/S.                 (24)
```

Equations (22)--(24) reduce (23) to

```text
P(x)=x^4S^7/{1-3xS^2}.                               (25)
```

Since `P` uses vertex size and (6) uses rank `n=N-1`, division by `x` proves
(6).  Finally, Lagrange inversion gives the standard identity

```text
[x^m]S^r/{1-3xS^2}=binom(3m+r,m).                   (26)
```

Taking `m=n-3` and `r=7` proves (5).

## 5. Literature boundary

- Tokuji Araya, *Exceptional Sequences over path algebras of type A_n and
  Non-crossing Spanning Trees*, arXiv:0904.2831, source lines `293--300`,
  `383--393`, and `581--598`, supplies the exact exceptional-support/
  noncrossing-tree theorem used in (2) and (15).
- Marc Noy, *Enumeration of noncrossing trees on a circle*, Discrete
  Mathematics 180 (1998), 301--313,
  DOI `10.1016/S0012-365X(97)00121-0`, Theorem 1.1 and Lemma 2.1 on
  pp. 301--303, supplies the ternary-Catalan identity and the `2d`-tree root
  decomposition used in Section 4.

## Canonical implications

- Add the exceptionality-defect polynomial and its two specializations.
- Add the exact first-defect binomial theorem and the four-repair diamond.
- Make this the first refinement of Claim 41 in the representation-theory
  paper spine.
