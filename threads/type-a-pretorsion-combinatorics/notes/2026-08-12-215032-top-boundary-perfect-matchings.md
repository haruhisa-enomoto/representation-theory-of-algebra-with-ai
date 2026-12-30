# The top boundary kernel as image-closed perfect matchings

Date: 2026-08-12T21:50:32+09:00
Agent: codex
Type: theorem with closed finite census
Strand: ORI-KERNEL / BIP-I

## Summary

The last kernel in Claim 65 has a natural all-rank combinatorial model.
A boundary-full rank-`r` family on `2r` cuts is exactly a perfect matching
of `[2r]`: a matching edge `{c<d}` represents the interval `[c+1,d]`.
Moreover, image closure is independent of the two exterior arrow directions,
so the kernel `K_(r,2r)` is intrinsically a statistic of the internal word of
length `2r-2`.

For the linear orientation, the image-closed matchings are exactly the
noncrossing matchings.  Hence, for every `r>=1`,

```text
# linear image-closed top-boundary matchings = C_r,

K_(r,2r)(linear)=(2r-1)!!-C_r.                   (1)
```

For the bipartite orientation, let `A_r` be the number of image-closed
perfect matchings.  An exact closed census through rank seven gives

```text
A_1,...,A_7 = 1, 3, 12, 56, 289, 1600, 9330.    (2)
```

This is a natural new finite enumeration target, not merely another value of
the full subcategory polynomial: it counts perfect matchings avoiding the
complete rooted image-circuit hypergraph induced by the alternating word.

Pairwise crossing obstructions do not suffice.  If `B_r` counts matchings
avoiding every bad binary circuit, then

```text
B_1,...,B_7 = 1, 3, 12, 56, 291, 1640, 9850,
B_r-A_r     = 0, 0, 0, 0, 2, 40, 520.            (3)
```

Thus higher image circuits first change this matching enumeration at rank
five, by exactly two matchings.  Explicit ternary witnesses are given below.
In fact, through rank seven every correction in (3) is already detected by
a ternary subfamily: there is no matching in the closed census whose first
image circuit has four or more premises.

The matching model, exterior-arrow independence, and linear Catalan formula
are `proved/agent` and field-independent.  Equations (2)--(3) are
`verified-computationally` for every matching in the exact stated range.

## 1. Boundary-full families are perfect matchings

Work in `A_(2r+1)`, whose arrow cuts are `[2r]`.  The internal boundary set
of an interval `[a,b]` is

```text
({a-1} if a>1) union ({b} if b<2r+1).             (4)
```

Each of `r` intervals contributes at most two cuts.  If their union is all
`2r` cuts, equality holds throughout: every interval contributes two cuts,
and no two intervals share a cut.  In particular, every interval avoids the
two endpoint vertices.  The map

```text
[a,b] |-> {a-1,b}                                 (5)
```

therefore partitions `[2r]` into pairs.  Conversely, a pair `{c<d}` gives
the interval `[c+1,d]`, and a perfect matching gives a boundary-full
rank-`r` family.  These constructions are inverse.

All matched intervals are supported on the convex subpath with vertices
`2,...,2r`.  A morphism between their direct sums, and its image, are
computed entirely in that subpath.  Hence only arrows `2,...,2r-1` matter;
arrows `1` and `2r` do not.  This proves the exterior-arrow independence of
`K_(r,2r)`.

## 2. Linear orientations give Catalan matchings

For a linear orientation, Claim 60 says that every rooted image circuit is
binary.  Claim 58 says that two intervals fail image closure exactly when
they cross.  Under (5), a pair

```text
[a+1,b], [c+1,d],       a<c<b<d,                 (6)
```

is precisely a crossing pair of matching chords.  Thus a top-boundary
family is image-closed if and only if its matching is noncrossing.

The noncrossing perfect matchings of `[2r]` are counted by the Catalan number

```text
C_r=1/(r+1) binom(2r,r).
```

Since there are `(2r-1)!!` perfect matchings in total, this proves (1).

## 3. Binary obstructions in the bipartite word

Let the cuts carry an alternating word.  For crossing matching edges as in
(6), Claim 58 uses the two inner arrows `c` and `b`.  They have the same
direction exactly when

```text
b-c is even.                                      (7)
```

Call a matching *binary-safe* if it contains no crossing pair satisfying
(7).  Every image-closed matching is binary-safe, but the converse first
fails at rank five.

The two binary-safe, nonclosed matchings on `[10]` are

```text
{(1,10),(2,4),(3,6),(5,8),(7,9)},
{(1,10),(2,7),(3,5),(4,9),(6,8)}.                (8)
```

For the first matching, the intervals

```text
[2,10], [4,6], [6,8]
```

form a ternary rooted circuit at `[4,8]`.  For the second, the intervals

```text
[2,10], [3,7], [5,9]
```

form a ternary rooted circuit at `[3,9]`.  Binary safety makes these
circuits genuinely ternary rather than supersets of binary failures.

This is the first finite place where Claim 60's higher stems affect the
top-boundary matching class.  It also shows why a model based only on a
graph of forbidden chord pairs cannot enumerate `A_r`; the relevant
forbidden object is a hypergraph of rooted circuits.

The exact census makes a further distinction.  For every bipartite matching
through rank seven which is nonclosed but binary-safe, the verifier scans all
three-edge submatchings and finds a nonclosed triple.  Hence the corrections

```text
0,0,0,0,2,40,520
```

are entirely ternary in the verified range; the residual correction first
detected at size at least four is identically zero.  This suggests the exact
open *top-matching 3-Helly question*: does every nonclosed top-boundary
matching contain a nonclosed pair or triple?  An affirmative answer would
replace Claim 60's a priori unbounded circuit hypergraph on this stratum by
a graph-plus-3-uniform-hypergraph avoidance model.

## 4. An exact opener-parity transfer for binary safety

Although binary safety does not give the final image-closed class, it has a
compact exact recurrence.  Scan the matching points from left to right.  At
time `k`, let `v` be the parity word of the currently open left endpoints,
listed in increasing order, and put

```text
epsilon=k mod 2.
```

There are two kinds of transition:

```text
open k:       v |-> v epsilon;

close at h:  delete v_h, provided the suffix
             v_(h+1)...v_m contains no epsilon.  (9)
```

To prove (9), suppose the current right endpoint `k` closes the opener `a`
represented by `v_h`.  Every still-open later opener `c>a` will close at
some `d>k`, producing crossing chords

```text
(a,k), (c,d).
```

By (7), this crossing is safe exactly when `c` and `k` have opposite parity.
Thus all entries after `v_h` must differ from `epsilon`, which is precisely
the condition in (9).  Conversely, every forbidden binary crossing is seen
when its earlier-closing chord is processed, so the condition is sufficient.

Let `f_k(v)` count transition histories ending in state `v`, starting with
`f_0(empty)=1`.  Summing the two moves in (9) gives a positive integral
recurrence, and

```text
B_r=f_(2r)(empty).                                (10)
```

There is a useful compressed description of the closing move.  If `epsilon`
occurs, write

```text
v=u epsilon (1-epsilon)^h.
```

Deleting the last `epsilon` gives `u(1-epsilon)^h`, while deleting one of
the `h` trailing opposite-parity entries gives
`u epsilon (1-epsilon)^(h-1)` with multiplicity `h`.  If `epsilon` does not
occur, all entries have the opposite parity and deletion of any of the `h`
entries gives the same next parity word with multiplicity `h`.

This proves an all-rank exact transfer recurrence for the binary-safe row of
(3).  The higher-circuit correction `B_r-A_r`, rather than the pairwise
matching enumeration, is the genuinely representation-theoretic remainder.

## 5. Exact census

The closed computation enumerates perfect matchings directly, rather than
filtering all interval subsets.  It then applies Claim 49's exact
source/sink-cover criterion to the corresponding interval family.  The
complete results are

```text
r              1      2       3       4       5       6        7
(2r-1)!!       1      3      15     105     945   10395   135135
linear closed  1      2       5      14      42     132      429
bip closed     1      3      12      56     289    1600     9330
binary-safe    1      3      12      56     291    1640     9850
correction     0      0       0       0       2      40      520
>3 correction  0      0       0       0       0       0        0
```

The linear row is checked against `C_r` in every stratum.  A focused OEIS
query on the two seven-term non-Catalan rows returned no match; this is only
a discovery aid, not a claim of novelty or a substitute for literature
analysis.

Exact artifacts:

- [`experiments/type-a-pretorsion-combinatorics/top_boundary_matching_kernel.py`](../../../experiments/type-a-pretorsion-combinatorics/top_boundary_matching_kernel.py)
- `data/type-a-pretorsion-combinatorics/top_boundary_matching_kernel_v1.json`
- [`results/type-a-pretorsion-combinatorics/top_boundary_matching_kernel_v1.md`](../../../results/type-a-pretorsion-combinatorics/top_boundary_matching_kernel_v1.md)

## 6. Research consequence

The sequence `A_r` is a closer analogue of the OP-conjecture paper's hidden
numbers than an asymptotic statistic is.  It is an exact all-rank class with
two already-established endpoint structures:

- the linear specialization collapses to Catalan noncrossing matchings;
- the bipartite specialization is governed by the full alternating rooted-
  circuit hypergraph, with the first non-pairwise correction at rank five.

The useful next target is not further blind extension of (2).  It is an exact
recurrence, determinant/Pfaffian, continued fraction, or direct bijection for
the bipartite image-closed matchings, ideally derived from the q-/s-stem
factorization in Claim 60.  The sharp first structural discriminator is the
top-matching 3-Helly question.  It is now resolved affirmatively, in the
stronger all-orientation boundary-matching form, by
[`The boundary-matching 3-Helly theorem`](2026-08-12-221441-boundary-matching-three-helly.md).
Thus the next target is the exact binary-plus-ternary transfer rather than a
search for higher matching obstructions.

## Canonical implications

- Add the perfect-matching model, exterior-arrow independence, and linear
  Catalan formula as Claim 68.
- Record (2)--(3) with their exact verified range and the first two higher-
  circuit witnesses; record that every correction through rank seven is
  detected by a ternary submatching.
- Add the bipartite image-closed matching sequence as the preferred exact
  finite enumeration target emerging from the fixed-rank kernel theory.
