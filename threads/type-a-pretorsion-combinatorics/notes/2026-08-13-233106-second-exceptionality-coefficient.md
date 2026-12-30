# The second exceptionality coefficient and defect-site calculus

Date: 2026-08-13T23:31:06+09:00
Agent: codex
Type: proof and literature synthesis
Strand: categorical-spine

## Summary

Let `A=k(1->...->n)` over an arbitrary field, let `RB_n` be the
image-closed root-basis subcategories, and retain Claim 42's polynomial

```text
D_n(q)=sum_(C in RB_n)q^excdef(C),
excdef(C)=#{(X,Y):Hom_A(Y,X)!=0 and Ext_A^1(X,Y)!=0}.
```

The second homological layer has exactly three interaction types.  Its two
bad pairs either

1. share the same `X` or the same `Y` and have the same image;
2. form a chain by identifying the `Y` of the first pair with the `X` of the
   second; or
3. use four distinct bad modules.

Call these the coherent, chained, and separated types.  Their respective
numbers are

```text
I_n  =2 binom(3n-3,n-4),
II_n =  binom(3n-4,n-5),
III_n=P_n-2binom(3n-4,n-5),                         (1)

P_n={(n-3)(n-4)}/{6(3n-2)} binom(3n-2,n-3).        (2)
```

Here and below an out-of-range binomial coefficient is zero.  Consequently

```text
[q^2]D_n(q)
 =2binom(3n-3,n-4)-binom(3n-4,n-5)
  +{(n-3)(n-4)}/{6(3n-2)}binom(3n-2,n-3).          (3)
```

The sequence starts

```text
2,25,231,1904,14820,111573,822250,...       (n=4,5,...).  (4)
```

There is a categorical repair calculus behind the three types.  A coherent
double defect has two distinguished one-diamond repairs directly to complete
exceptional supports.  For a chained defect, six of the eight elementary
kernel/cokernel/extension-diamond moves leave a unique defect, while the
other two leave a coherent double defect.  For a separated defect, all eight
moves leave a unique defect.  Thus every object in the second layer reaches
a complete exceptional support by at most two such distinguished moves.
This is not a statement about all basis-exchange neighbors.

All assertions and formulas in this note are `proved/agent`.  Araya's
exceptional-support theorem, Noy's root-degree decomposition, and the
Okoth--Wagner butterfly decomposition are `proved/literature`.

## 1. Defect sites on exceptional supports

Let `R` be a complete-exceptional-sequence support and orient every chord of
its noncrossing tree from its smaller endpoint to its larger endpoint.  Write
`i_R(b)` and `o_R(b)` for the indegree and outdegree of a vertex `b`.

A *defect site* is a vertex `b` satisfying

```text
i_R(b)>=1,    o_R(b)>=2.                            (5)
```

Let `a` be the smallest neighbor of `b`, and let `c<d` be its two largest
neighbors.  Thus `a<b<c<d`, and `R` contains the chords

```text
{a,b}, {b,c}, {b,d}.
```

In module language these are

```text
Q=M[a,b-1],   Z=M[b,c-1],   Y=M[b,d-1].             (6)
```

There is a unique nonsplit sequence

```text
0 -> Z -> X -> Q -> 0,       X=M[a,c-1],            (7)
```

and a nonzero morphism `Y->X` with image `Z`.  Replacing `Q` by `X`
therefore creates one simultaneous `Hom`--`Ext^1` defect.  The extremality
of `a,c,d` makes it the unique defect.  Conversely, Claim 42's canonical
resolution sends every unique-defect root basis to exactly this datum.
Hence defect sites on exceptional supports are in bijection with first-layer
root bases.

More generally, let `H_(n,r)` count pairs `(R,b)` for which

```text
i_R(b)>=1,    o_R(b)>=r.                            (8)
```

Put `S=1+xS^3` and `Delta=1-3xS^2`.  Noy's root decomposition gives

```text
H_r(x)=sum_(n>=r+1)H_(n,r)x^n
      ={x^(r+1)S^(2r+3)}/Delta,                    (9)

H_(n,r)=binom(3n-r,n-r-1).                         (10)
```

For completeness, rotate the marked vertex to the root.  If its degree is
`d`, the old linear-order cut can lie in `d-r` admissible intervals between
successive root neighbors.  With `T=xS`, `y=xS^2`, and

```text
W=2xTT'-T^2,
```

Noy's `2d`-tree decomposition gives the vertex-size series

```text
W sum_(d>=r+1)(d-r)x^(1-d)T^(2d-2)
 =W y^r/(1-y)^2
 ={x^(r+2)S^(2r+3)}/Delta.                         (11)
```

Division by `x` proves (9), and

```text
[x^m]S^s/Delta=binom(3m+s,m)
```

proves (10).  Claim 42 is the case `r=2`.

## 2. Two marked defect sites

For an exceptional support `R`, put

```text
e(R)=#{b:i_R(b)>=1 and o_R(b)>=2},
P_n=sum_R binom(e(R),2).                            (12)
```

We now compute the second site moment.  This is a joint local statistic: it
is not determined merely by the separate indegree and outdegree histograms.

Use the Okoth--Wagner butterfly decomposition.  Let `A(x,u)` count a
noncrossing tree rooted at its minimum vertex of degree one, with the root
not counted, and let `B(x,u)` be the maximum-root analogue.  Mark by `u`
each nonroot vertex satisfying (5).  Specializing their degree variables to
this joint threshold gives

```text
A={x/(1-B)}{1+A+uA^2/(1-A)},
B={x{1+(u-1)AB}}/{(1-A)(1-B)},
T={xA}/{1-A}.                                       (13)
```

Here `T` counts noncrossing trees on at least two vertices.  In the first
butterfly a vertex already has an incoming root edge, so it is marked exactly
when it has at least two outgoing branches.  In the reflected butterfly it
already has an outgoing root edge, so it is marked when it has at least one
further outgoing and one incoming branch.  This proves (13).

Set `h=u-1` and

```text
C=xS^2,       1-C=1/S,       Delta=1-3C.            (14)
```

At `u=1`, both `A` and `B` equal `C`, since `C=x/(1-C)^2`.  Expanding (13)
through order two gives, for both `A` and `B`,

```text
C+{C^3(1-C)/Delta}h
 +{C^5(1-C)(3C^2-6C+2)/Delta^3}h^2+O(h^3).         (15)
```

Substitution into `T=xA/(1-A)` yields

```text
[h]T  ={C^4(1-C)}/Delta
      ={x^4S^7}/Delta,

[h^2]T={C^6(1-C)(2-5C)}/Delta^3
       ={x^6S^11(2-5xS^2)}/Delta^3.                (16)
```

The second line counts (12) by vertices.  Dividing by `x` gives

```text
sum_(n>=5)P_nx^n
 ={x^5S^11(2-5xS^2)}/Delta^3
 ={x^5/42}(S^7)''.                                  (17)
```

Lagrange inversion in the form

```text
[x^m]S^7={7/(3m+7)}binom(3m+7,m)
```

now proves (2).

## 3. Classification of two bad pairs

Write a bad pair in chord form as

```text
X={a,c},   Y={b,d},   Z=im(Y->X)={b,c},
a<b<c<d.                                             (18)
```

Suppose a root basis has exactly two bad pairs.

If they share their `X`, then their two left inner endpoints must coincide.
Indeed, if `b_1<b_2`, the forced image `{b_1,c}` crosses the second `Y`,
creating a third bad pair.  Thus the two images coincide, and the local core
is

```text
{a,c}, {b,c}, {b,d}, {b,e},       a<b<c<d<e.        (19)
```

This is coherent type `I_X`.  Reflection gives coherent type `I_Y`, where
the two pairs share `Y`.

If the common bad module is `Y` in the first pair and `X` in the second,
the core is forced to be

```text
{a,c}, {b,c}, {b,d}, {e,d}, {e,f},
a<b<c<e<d<f.                                         (20)
```

Equality `c=e` would make a triangle, while `e<c` would create a third bad
pair.  This is chained type II.

Finally, if the two bad pairs share no bad module, their images are distinct:
equal images would make each of the two `X` chords cross each of the two `Y`
chords, giving four defects.  The same endpoint check shows that neither
image can be a bad module of the other pair.  This is separated type III.
These cases exhaust all two-edge interaction graphs.

## 4. Counting the three types

### Coherent type

For type `I_X`, resolve (19) by replacing `{a,c}` with `{a,b}`.  The result
is an exceptional support with a marked vertex having one incoming and at
least three outgoing edges.  Conversely, at such a marked vertex take its
three largest right neighbors `c<d<e` and replace `{a,b}` by `{a,c}`.
This is a bijection with the objects counted by `H_(n,3)`.  Reflection gives
type `I_Y`.  Therefore

```text
I_n=2H_(n,3)=2binom(3n-3,n-4).                      (21)
```

Within the two involved morphism diamonds, replacing the common bad module
by the short side or the outer interval gives the two direct exceptional
repairs.

### Chained type

There is a useful branch-slide bijection.  Start from an exceptional support
with a marked vertex `b` having one incoming and at least four outgoing
edges.  Write its four largest right neighbors as

```text
c<e<d<f.
```

Slide the edges `{b,d},{b,f}` to `{e,d},{e,f}`.  The result is still a
noncrossing tree, now with adjacent defect sites at `b` and `e`.  Performing
the two site surgeries produces exactly the chain (20).  Conversely, resolve
the two bad pairs in (20), then slide `{e,d},{e,f}` back to `{b,d},{b,f}`.
Noncrossing forces all other incident sectors to remain untouched, so the two
constructions are inverse.  Hence

```text
II_n=H_(n,4)=binom(3n-4,n-5).                       (22)
```

Inspection of (20) gives the repair profile.  Of its eight diamond moves,
six leave one bad pair.  The remaining two replace the chain by a coherent
double defect, which then has a direct exceptional repair.

### Separated type

Take an exceptional support with an unordered pair of defect sites.  Perform
the two site surgeries simultaneously.  There are three possibilities.

The elementary two-site interaction lemma is useful here.  Suppose the sites
are `b<e`, and write the first site's two largest right neighbors as `c<d`.
If the new chord created at one site meets the other new chord or one surgery
removes an edge in the other's morphism diamond, then the smallest left
neighbor of `e` is `b` and `e` is either `c` or `d`.  Indeed, compare the
endpoints of the two new chords; any other interlacing makes one of the old
edges `{a,b},{b,c},{b,d}` cross an old edge at `e`, contrary to
noncrossing.  Away from these two cases, the individual unique-defect lemma
applies in disjoint sectors and the surgeries commute.

- If the second site is attached through the largest right neighbor used by
  the first, the result is the chained type.  These compatible adjacent pairs
  are counted by `H_(n,4)` through the branch slide above.
- If it is attached through the second-largest right neighbor, the surgery
  removes the forced image of the first prospective defect.  It creates three
  crossings and is not image-closed.  This class is also bijective with the
  `H_(n,4)` objects: if the four largest right neighbors of the high site are
  `r_1<r_2<r_3<r_4`, move the branches at `r_2,r_3` from the high site to
  `r_1`.  Then `r_1` becomes a second defect site and is the second-largest
  retained right neighbor of the first.  Sliding those two branches back is
  the inverse.
- Every other pair lies in separated noncrossing sectors.  The two surgeries
  commute and give two bad pairs on four distinct modules.  Conversely, the
  two short-side repairs of a type-III object recover this unique marked
  exceptional support.

Since (12) counts all pairs, this proves

```text
III_n=P_n-2H_(n,4).                                 (23)
```

Each of the eight diamond moves at a separated object repairs one of the two
defects without changing the other, so the result has defect one.

Combining (21)--(23) proves (1) and (3).  In generating-function form,

```text
sum I_nx^n  ={2x^4S^9}/Delta,
sum II_nx^n ={x^5S^11}/Delta,
sum III_nx^n={x^6S^13(7-18xS^2)}/Delta^3.           (24)
```

## 5. Literature boundary

- Tokuji Araya, *Exceptional Sequences over path algebras of type A_n and
  Non-crossing Spanning Trees*, arXiv:0904.2831, source lines `293--300`,
  `383--393`, and `581--598`, supplies the exceptional-support/noncrossing-
  tree theorem.
- Marc Noy, *Enumeration of noncrossing trees on a circle*, Discrete
  Mathematics 180 (1998), 301--313,
  DOI `10.1016/S0012-365X(97)00121-0`, Lemma 2.1 and Theorem 2.3 on
  pp. 302--304, supplies the root-degree decomposition used in (9)--(11).
- Isaac Owino Okoth and Stephan Wagner, *Locally Oriented Noncrossing
  Trees*, Electronic Journal of Combinatorics 22(3) (2015), P3.36,
  DOI `10.37236/5164`, equations (2.1)--(2.3) on pp. 3--5, supplies the
  butterfly decomposition underlying (13).  Their main theorem prescribes
  the global indegree and outdegree histograms.  The joint per-vertex defect-
  site marking, its second moment, and its representation-theoretic surgery
  interpretation are the refinement used here.

The three Hom--Ext interaction types, their repair profiles, formulas
(1)--(4), and the defect-site moment (17) were not found in the targeted
local catalog and web search.  This is a novelty boundary, not a substitute
for a full priority search before publication.

## Canonical implications

- Add the exact second coefficient of the exceptionality-defect polynomial.
- Add the coherent/chained/separated Hom--Ext classification and the
  two-step distinguished repair theorem.
- Make the first two exceptionality coefficients, rather than terrain genus,
  the numerical center of the representation-theory paper.
