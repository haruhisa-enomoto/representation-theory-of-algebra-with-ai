# Reduced terrain species and the first Catalan support defect

Date: 2026-08-13T12:16:14+09:00
Agent: codex
Type: proof and computation
Strand: QNEG

## Summary

Let `R_s(q)` enumerate terrain-like ordered graphs on `[s]` with no isolated
vertices, by their number of edges.  Isolated-vertex deletion gives an exact
binomial species decomposition of all terrain graphs.  Combined with the free
path-edge normalization, it yields

```text
T_m(q)=(1+q)^(m-1)P_m(q)
      =sum_(s=0)^m binom(m,s)R_s(q).                 (1)
```

This has two consequences.

First, the total number `a_k` of reduced terrain types with `k` edges and
arbitrary support size has an exact diagonal Han--Zeng continued fraction.
The sequence begins

```text
1, 1, 5, 34, 266, 2261, 20294, 189305, 1817209, ... . (2)
```

Second, if `r_(s,k)=[q^k]R_s(q)`, the two maximal-support diagonals are

```text
r_(2k,k)=Cat_k,
r_(2k-1,k)=3(k-1)Cat_k/2.                           (3)
```

The first line is the noncrossing-matching layer from Claim 25.  The second
has a direct bijection: contract a chosen non-edge gap of a noncrossing
perfect matching.  Thus the first departure from the Catalan boundary is
still controlled by Catalan objects with one local contraction.

Equations (1) and (3), and the continued-fraction identity below, are
`proved/agent`.  The complete support triangle is
`verified-computationally` for `0<=k<=15`, independently by direct reduced
enumeration for `0<=k<=5`.

## 1. Isolated-vertex binomial inversion

Put `T_0(q)=R_0(q)=1`.  For `m>=1`, let

```text
T_m(q)=sum_(G in TL_m)q^|E(G)|,
P_m(q)=sum_(G in TLbar_m)q^|E(G)|.
```

Path edges are freely toggleable, so Claim 3 gives

```text
T_m(q)=(1+q)^(m-1)P_m(q).                           (4)
```

Deleting the isolated vertices of a terrain graph preserves the relative
order of every edge endpoint and hence preserves the terrain implication.
Conversely, choosing an `s`-subset of `[m]` and embedding a reduced terrain
graph increasingly produces a unique terrain graph with that support.  This
proves the second equality in (1).  Binomial inversion gives

```text
R_s(q)=sum_(m=0)^s(-1)^(s-m)binom(s,m)T_m(q).        (5)
```

In particular, the complete reduced edge/support triangle is determined by
the normalized q-Gandhi polynomials without enumerating ambient graphs.

## 2. A diagonal continued fraction

Define ordinary generating functions

```text
T(z,q)=sum_(m>=0)T_m(q)z^m,
R(z,q)=sum_(s>=0)R_s(q)z^s.
```

The binomial transform (1) is equivalent to

```text
R(z,q)={1/(1+z)}T(z/(1+z),q).                       (6)
```

Since a reduced `k`-edge graph has at most `2k` vertices, the coefficient of
`q^k` in `R(z,q)` is a polynomial in `z`.  Hence evaluation at `z=1` is
coefficientwise meaningful, and

```text
A(q):=sum_(k>=0)a_k q^k=R(1,q)={1/2}T(1/2,q).       (7)
```

Let

```text
F(t,q)=sum_(n>=0)P_(n+1)(q)t^n.
```

This is Han--Zeng's normalized second-kind Stieltjes fraction, with weights

```text
lambda_(2i-1)=a_i(q),   lambda_(2i)=q a_i(q),
a_(2j-1)=[2j-1]_q[j]_(q^2),
a_(2j)=[j]_(q^2)[2j+1]_q.
```

Equation (4) gives

```text
T(z,q)=1+zF((1+q)z,q).
```

Substitution in (7) yields the promised exact diagonal fraction

```text
A(q)=1/2+1/4 F((1+q)/2,q).                           (8)
```

The substitution is convergent coefficientwise near `q=0`; equivalently,
(8) follows algebraically from the finite-support coefficients in (6).

## 3. The first support defect

The equality `r_(2k,k)=Cat_k` was proved in Claim 25: a reduced graph with
`k` edges on `2k` vertices is a perfect matching, and the terrain condition
forces it to be noncrossing.

Now let `H` have `k` edges and `2k-1` nonisolated vertices.  Its degree sum is
`2k`, so exactly one vertex has degree two and all other vertices have degree
one.  The graph cannot contain a crossing pair.  Indeed, the terrain
condition would add the outer edge completing that pair, and the resulting
three-edge configuration has two vertices of degree two.

Start instead from a noncrossing perfect matching `M` on `[2k]`.  Choose one
of the `2k-1` gaps between consecutive vertices which is not itself an edge
of `M`, and contract that gap.  The two matching edges incident with the
contracted vertices become the unique degree-two vertex.  The resulting
ordered graph is noncrossing, has `k` edges, and has support `2k-1`.

Conversely, split the unique degree-two vertex into two consecutive vertices.
There is a unique assignment of its two incident edges for which the result
is noncrossing: the alternative assignment crosses them.  This recovers `M`
and the contracted non-edge gap.  Thus the construction is a bijection.

The total number of consecutive gaps over all `Cat_k` matchings is
`(2k-1)Cat_k`.  Short matching edges correspond to Dyck peaks, whose total
over the Narayana distribution is `(k+1)Cat_k/2`.  Subtracting the forbidden
short-edge gaps gives

```text
r_(2k-1,k)
 ={(2k-1)-(k+1)/2}Cat_k
 =3(k-1)Cat_k/2,
```

proving the second line of (3).

## 4. Exact support triangle

Equations (4)--(5) compute the triangle through `k=15`.  The reduced totals
are

```text
k     a_k
0     1
1     1
2     5
3     34
4     266
5     2261
6     20294
7     189305
8     1817209
9     17834847
10    178152321
11    1805308950
12    18513581646
13    191777331458
14    2003721738418
15    21091379816839.
```

The exact script, machine artifact, and summary are:

- `experiments/type-a-pretorsion-combinatorics/terrain_reduced_support_triangle.py`;
- `data/type-a-pretorsion-combinatorics/terrain_reduced_support_triangle_v1.json`;
- `results/type-a-pretorsion-combinatorics/terrain_reduced_support_triangle_v1.md`.

A targeted local-catalog and web search found no occurrence of the initial
sequence (2) or this reduced terrain interpretation.  This is a search report,
not a definitive novelty claim.

## Canonical implications

- Add the isolated-vertex species transform and diagonal continued fraction
  to the durable type-A theory.
- Record the exact first Catalan support-defect formula (3).
- Replace the open-ended reduced-type census opportunity by the sharper task
  of explaining the lower support defects and the diagonal fraction directly.
