# Fixed-edge terrain polynomiality and the Catalan support layer

Date: 2026-08-13T12:07:04+09:00
Agent: codex
Type: proof and computation
Strand: QNEG

## Summary

Let

```text
P_m(q)=sum_(G in TLbar_m) q^|E(G)|
```

be the edge-rank polynomial of path-edge-free terrain graphs on `[m]`.  For
each fixed `k`, the coefficient `[q^k]P_m(q)` is governed by a finite positive
catalog of reduced `k`-edge terrain types.  If `H` is such a type, let `s(H)`
be its number of nonisolated vertices and let `f(H)` count its edges between
consecutive support vertices.  Then the exact support-compression formula is

```text
[q^k]P_m(q)=sum_H binom(m-f(H),s(H)).                 (1)
```

The binomial coefficient is interpreted combinatorially as zero when there
is insufficient room.  Consequently the coefficient is eventually a
polynomial of degree `2k`, with leading coefficient

```text
1/{k!(k+1)!}.                                        (2)
```

The leading support types are noncrossing perfect matchings.  Refining them
by `f(H)` gives the Narayana row.  Thus a Catalan/Narayana layer sits at the
leading edge of every fixed-rank coefficient of the Genocchi terrain model.

The first three nonconstant coefficients have particularly simple all-rank
forms:

```text
[q]P_m   =binom(m-1,2),
[q^2]P_m =2binom(m,4),
[q^3]P_m ={1/4}binom(m,3)binom(m-1,3).               (3)
```

The theorem and (3) are `proved/agent`.  Exact reduced-type enumeration gives
the type distributions through `k=5` and, in particular, certifies the
factored fourth coefficient

```text
[q^4]P_m=
 m(m-1)(m-2)(m-3)(m-4)(m+2)(m^2-4m+19)/2880.        (4)
```

Formula (4) is `verified-computationally` by the complete closed `k=4`
support stratum, with an independent q-Gandhi comparison through `m=14`.

## 1. Reduced terrain types

Let `R_k` consist of terrain-like ordered graphs `H` with exactly `k` edges,
no isolated vertices, and vertex set `[s(H)]`.  Path edges are allowed in
`H`.  Put

```text
F(H)={i in [s(H)-1]:{i,i+1} in E(H)},
f(H)=|F(H)|.
```

### Theorem 1.1: support compression

For every `m,k>=0`, equation (1) holds, with `H` ranging over `R_k`.

### Proof

Take `G in TLbar_m` with `k` edges.  Delete its isolated vertices and relabel
the remaining support increasingly by `[s]`; call the resulting ordered graph
`H`.  The terrain implication depends only on the relative order of edge
endpoints, so `H` lies in `R_k`.

Conversely fix `H in R_k`.  An order-preserving embedding of its support is a
sequence

```text
1<=x_1<...<x_s<=m.
```

The embedded graph is path-edge-free precisely when

```text
x_(i+1)>=x_i+2   for every i in F(H).                (5)
```

No other gap is constrained.  Put

```text
y_j=x_j-#{i in F(H):i<j}.
```

Then (5) is equivalent to

```text
1<=y_1<...<y_s<=m-f(H).
```

Thus `H` has exactly `binom(m-f(H),s(H))` admissible embeddings.  Support
compression and embedding are inverse constructions, proving (1). `square`

## 2. Catalan and Narayana leading terms

Every `H in R_k` has at most `2k` vertices.  Hence (1) has eventual degree at
most `2k`.  Equality `s(H)=2k` means that every vertex has degree one, so `H`
is a perfect matching.  A crossing pair in this matching would force a third
outer edge by the terrain implication, which is impossible.  Thus the
maximal-support types are exactly the noncrossing perfect matchings on
`[2k]`.

There are `Cat_k=(2k)!/{k!(k+1)!}` such matchings.  Each contributes leading
coefficient `1/(2k)!` in (1), proving (2).  Under the usual matching--Dyck-path
bijection, an edge `{i,i+1}` is a peak.  Therefore

```text
#{H in R_k:s(H)=2k, f(H)=j}
 ={1/k}binom(k,j)binom(k,j-1).                       (6)
```

This is the Narayana refinement of the leading Catalan layer.

The complete reduced-type counts through `k=5` are

```text
k                         0  1  2   3    4     5
#R_k                      1  1  5  34  266  2261.
```

The top-support distributions are respectively

```text
1;  1,1;  1,3,1;  1,6,6,1;  1,10,20,10,1,
```

in agreement with (6).

## 3. The first three exact coefficients

There are

```text
M=binom(m-1,2)
```

available nonpath edges.  This proves the first formula in (3).

A two-edge set fails the terrain condition precisely when it is the crossing
pair `{{a,c},{b,d}}` from a four-subset `a<b<c<d`.  Hence

```text
[q^2]P_m=binom(M,2)-binom(m,4)=2binom(m,4),          (7)
```

proving the second formula.

For triples, form the crossing graph `X_m` whose vertices are the `M`
available edges and whose adjacency is crossing.  It has `binom(m,4)` edges.
A chord of gap `g` has crossing degree

```text
(g-1)(m-g-1),
```

and there are `m-g` chords of that gap.  Thus the number of wedges in `X_m`
is

```text
W=sum_(g=2)^(m-1)(m-g)binom((g-1)(m-g-1),2)
 =m binom(m,5).                                      (8)
```

Its triangles are the three mutually crossing chords on a six-subset, so
their number is `binom(m,6)`.  Inclusion--exclusion shows that the number of
crossing-free triples is

```text
binom(M,3)-binom(m,4)(M-2)+W-binom(m,6).             (9)
```

A terrain triple with a crossing consists uniquely of that crossing pair and
its forced outer edge; there is one such completed triple for each
four-subset.  Adding `binom(m,4)` to (9) and simplifying gives

```text
[q^3]P_m=m(m-1)^2(m-2)^2(m-3)/144,
```

which is the last formula in (3).

## 4. Stable low coefficients of the second-order Genocchi quotient

Let `D_r(q)` be the positive second quotient in Claim 24:

```text
P_(2r)=C_r+(1+q)C_r'+(1+q)^2D_r.
```

The minimum degrees of `C_r` and `(1+q)C_r'` are `r-1` and `r-2`.  Therefore,
for fixed `k` and `r>=k+3`,

```text
[q^k]D_r
 =sum_(j=0)^k (-1)^(k-j)(k-j+1)[q^j]P_(2r).         (10)
```

Combining (1) and (10) proves that `[q^k]D_r` is, in its stable range, a
polynomial in `r` of degree `2k` and leading coefficient

```text
4^k/{k!(k+1)!}.                                      (11)
```

Put `N_r=2r^2-3r-1=deg D_r`.  Equations (3) give the first stable rows:

```text
[q]D_r   =N_r                                      (r>=4),
[q^2]D_r =binom(N_r,2)-binom(2r,4)                 (r>=5),
[q^3]D_r =binom(N_r,3)
 -r(r-1)(r+1)(2r-5)(2r-3)(2r-1)/9                 (r>=6). (12)
```

The term `binom(2r,4)` in the second line is exactly the number of forbidden
crossing pairs.  Thus the new positive Genocchi remainder retains a visible
terrain constraint already in its second coefficient.

## 5. Computational certificate and literature boundary

The complete reduced-type strata through `k=5`, their `(s,f)` distributions,
the Narayana checks, and an independent truncated q-Gandhi comparison through
`m=14` are recorded in:

- `experiments/type-a-pretorsion-combinatorics/terrain_fixed_edge_types.py`;
- `data/type-a-pretorsion-combinatorics/terrain_fixed_edge_types_v1.json`;
- `results/type-a-pretorsion-combinatorics/terrain_fixed_edge_types_v1.md`.

The local reference catalog, the Froese--Renken terrain source, and a targeted
web search revealed the total median-Genocchi enumeration but no fixed-edge
support-compression theorem or the formulas (1)--(4).  This is a search report,
not a definitive novelty claim.

## Canonical implications

- Add fixed-edge support compression and its Catalan/Narayana leading layer
  to the durable type-A claim catalog.
- Record the stable low-coefficient consequence for the positive
  second-order Genocchi quotient.
- Treat exact fixed-edge terrain combinatorics as a paper-facing Genocchi
  strand, not as a bounded census or asymptotic approximation.
