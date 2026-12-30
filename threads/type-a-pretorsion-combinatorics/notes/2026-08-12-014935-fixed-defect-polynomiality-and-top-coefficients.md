# Fixed-defect polynomiality and the first four top coefficients

Date: 2026-08-12T01:49:35+09:00
Agent: codex
Type: proof and computation
Strand: RANK

## Summary

For `A_n=k(1->...->n)`, put

```text
H_n(q)=sum_((T,F) in PT(A_n)) q^|T intersect F|,
N=binom(n+1,2).
```

For every fixed deficiency `k`, the top coefficient

```text
c_(n,k)=[q^(N-k)] H_n(q)
```

is eventually a polynomial in `n` of degree `k`, with leading coefficient
`2^k/k!`.  The first four diagonals are, whenever `0<=k<=N`,

```text
c_(n,0) = 1,
c_(n,1) = 2n,
c_(n,2) = (n-1)(2n+3),
c_(n,3) = (2n+1)(2n^2+2n-9)/3.                 (1)
```

The mechanism is a bounded-locality theorem for complements of dense terrain
graphs.  A terrain graph missing only `k` edges cannot miss an edge of length
greater than `k+1`.  Thus a fixed top diagonal is described by finitely many
local missing-edge patterns which can be placed along a line.  This is not a
formal consequence of the classification of image-closed subcategories.

## 1. Translation to dense right-covered terrain graphs

By Claim 6, `H_n(q)` is the excess-edge enumerator of right-covered terrain
graphs on `[r]`, where `r=n+2`:

```text
H_n(q)=sum_(G in RCT_r) q^(|E(G)|-(r-1)).       (2)
```

The complete graph `K_r` is terrain and right-covered, and

```text
|E(K_r)|-(r-1)=binom(r-1,2)=N.
```

Consequently `c_(n,k)` counts the sets `M` of `k` missing edges for which
`K_r\M` is terrain and right-covered.

Recall that a graph on `[r]` is terrain when

```text
{a,c},{b,d} in E and a<b<c<d  imply  {a,d} in E.       (3)
```

Taking complements gives the following exact test.

### Lemma 1.1 (missing-edge criterion)

The graph `K_r\M` is terrain if and only if, for every `{a,d} in M` and every
`a<b<c<d`, at least one of `{a,c}` and `{b,d}` belongs to `M`.

### Proof

For fixed `a<b<c<d`, condition (3) fails exactly when the outer edge `{a,d}`
is missing and both premise edges `{a,c}` and `{b,d}` are present. `square`

## 2. The missing-edge span lemma

For an edge `{a,d}`, call `d-a` its length.

### Theorem 2.1 (span lemma)

If `|M|=k` and `K_r\M` is terrain, then every edge in `M` has length at most
`k+1`.

### Proof

Fix `{a,d} in M`, and list its `L=d-a-1` interior vertices as
`v_1<...<v_L`.  In Lemma 1.1, the possible pairs `b<c` form the chain
bipartite graph

```text
B_L:  left vertices v_1,...,v_(L-1),
      right vertices v_2,...,v_L,
      v_i -- v_j iff i<j.
```

Selecting the missing edge `{v_i,d}` corresponds to selecting the left
vertex `v_i`, while selecting `{a,v_j}` corresponds to selecting the right
vertex `v_j`.  Lemma 1.1 says that the selected vertices form a vertex cover
of `B_L`.

For `L>=1`, the edges `v_i--v_(i+1)`, `1<=i<L`, form a matching of size
`L-1`, while all `L-1` left vertices form a vertex cover.  Hence the minimum
vertex-cover size is `L-1`.  Besides `{a,d}`, the set `M` must therefore
contain at least `L-1` further edges.  Thus `k>=L`, so
`d-a=L+1<=k+1`.  The case `L=0` is immediate. `square`

The estimate is sharp: a missing edge of length `k+1` can be supported by a
minimum cover of its chain graph using exactly `k-1` additional missing
edges.

## 3. Eventual polynomiality

### Theorem 3.1

For every fixed `k>=0`, there is a polynomial `P_k(n) in Q[n]` such that

```text
c_(n,k)=P_k(n)
```

for all sufficiently large `n`.  Its degree is `k` and its leading
coefficient is `2^k/k!`.

### Proof

Fix `k`.  Represent a missing edge `{a,d}` by its interval `[a,d]`, and join
two missing edges when their intervals overlap.  By Theorem 2.1, every
interval has length at most `k+1`.  A connected component containing `t`
missing edges consequently has bounded span, at most `t(k+1)`.  There are
therefore only finitely many translation classes of components for fixed
`k`.

The terrain condition is component-local.  Indeed, every supporting edge
which occurs in Lemma 1.1 is contained in the interval of the outer missing
edge, and hence lies in the same overlap component.  Right-covering introduces
only a bounded terminal condition: if row `a` has no right neighbor, then all
`r-a` edges from `a` to its right are missing, so `r-a<=k`.  Thus such a
failure can occur only within the last `k` rows and belongs to a component
meeting the right boundary.

Fix an ordered list of component translation types, together with one of the
finitely many allowed right-boundary states.  Its placements in `[r]` are
described by nonnegative gaps subject only to fixed lower bounds.  By
stars-and-bars, their number is a binomial polynomial in `r` once `r` exceeds
the total fixed span.  Summing over the finitely many type lists and boundary
states proves eventual polynomiality.  A pattern with `s` components
contributes degree at most `s`, and `s<=k`, so `deg P_k<=k`.

It remains to identify the top term.  A terrain-valid component containing a
single missing edge has edge length at most two: a lone edge of length at
least three violates Lemma 1.1.  Hence the `k`-component patterns consist of
`k` pairwise separated missing edges, each of length one or two.  Before the
bounded overlap and terminal exclusions there are `2r+O(1)` choices per edge.
The number of unordered `k`-sets of such edges is therefore

```text
(2^k/k!) r^k + O(r^(k-1)).
```

Overlap and right-boundary exclusions affect only the lower-order term.
Since `r=n+2`, the leading term is `(2^k/k!)n^k`.  This proves both
`deg P_k=k` and the asserted leading coefficient. `square`

## 4. Explicit enumeration for deficiencies at most three

Let `S_r` consist of the edges of length one or two other than the terminal
path edge `{r-1,r}`.  A single missing terminal path edge would uncover row
`r-1`, while every member of `S_r` is individually allowed.  Since

```text
|S_r|=(r-2)+(r-2)=2n,                                (4)
```

equation (4) immediately gives `c_(n,1)=2n`.

For `k=2`, either both edges lie in `S_r`, or one has length three.

- Among the `binom(2n,2)` pairs from `S_r`, exactly one is not right-covered:
  `{{r-2,r-1},{r-2,r}}` uncovers row `r-2`.
- A missing edge `{a,a+3}` must be accompanied by one of its two length-two
  shoulders `{a,a+2}` and `{a+1,a+3}`.  There are `n-1` positions and two
  choices.

Thus

```text
c_(n,2)=binom(2n,2)-1+2(n-1)=(n-1)(2n+3).            (5)
```

For `k=3`, split according to the maximum missing-edge length.

### All missing edges have length at most two

Choose three edges from `S_r`.  Right-covering fails exactly when the two
edges out of row `r-2` are both chosen; the third edge then has `2n-2`
choices.  This contributes

```text
A=binom(2n,3)-(2n-2).                                 (6)
```

### Maximum length three

If exactly one length-three edge is chosen, at least one of its two shoulders
must also be chosen.  For each of its `n-1` positions, choosing a shoulder
and a third member of `S_r` gives

```text
2(2n-1)-1=4n-3
```

sets; the subtraction corrects the double count when both shoulders are
chosen.  Exactly two of all these sets fail right-covering: the sets which
uncover row `r-3` or row `r-2` at the terminal end.

If exactly two length-three edges are chosen, they must be consecutive and
their third missing edge must be their common length-two shoulder.  There are
`n-2` such sets.  The total contribution is therefore

```text
B=(n-1)(4n-3)-2+(n-2)=4n^2-6n-1.                    (7)
```

### Maximum length four

For `{a,a+4}` to be missing, its other two missing edges must form a minimum
vertex cover of the three-interior-vertex chain graph.  There are three such
covers.  The cover formed by the two length-three shoulders is invalid,
because neither of those shoulders is itself supported.  The other two
covers are valid.  Hence the contribution is

```text
C=2(r-4)=2(n-2).                                      (8)
```

The span lemma excludes longer missing edges.  Adding (6)--(8) gives

```text
c_(n,3)=A+B+C=(2n+1)(2n^2+2n-9)/3.                  (9)
```

Together with the unique complete graph for `k=0`, equations (4), (5), and
(9) prove (1).  The formulas are interpreted only when `k<=N`; in particular
the cubic formula begins at `n=2`.

## 5. Computational audit

The deterministic verifier enumerates every missing-edge set in the exhaustive
band supplied by Theorem 2.1 and checks (1) for all `1<=n<=24`.  It also
cross-checks the stored first-kind q-Gandhi coefficient rows through `n<=12`.
The exact command is

```text
bash tools/uv-run python experiments/type-a-pretorsion-combinatorics/pretorsion_top_defects.py --max-n 24
```

Evidence files:

- `experiments/type-a-pretorsion-combinatorics/pretorsion_top_defects.py`;
- `data/type-a-pretorsion-combinatorics/pretorsion_top_defects_v1.json`;
- `results/type-a-pretorsion-combinatorics/pretorsion_top_defects_v1.md`.

The computation is a check on the explicit formulas, not the evidence for
the all-rank polynomiality theorem.

## Canonical implications

- Add the fixed-defect theorem and formulas (1) as Claim 7.
- The top tail of the pretorsion middle-size distribution now has an all-rank
  local structure.  This strengthens the RANK route but does not prove global
  log-concavity or unimodality.
- The next numerical refinement is to classify the finite component types for
  general `k`, which could produce an effective binomial-basis formula for
  `P_k(n)` rather than only eventual polynomiality.
