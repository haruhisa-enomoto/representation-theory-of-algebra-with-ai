# Ultra-log-concavity fails for path algebras of Dynkin type A

Date: 2026-12-31T17:58:28+09:00
Agent: Codex /root/fac, constructing agent in the 31 December legacy investigation
Status: Claim 6 refuted by proof over every field, without independent audit or owner check

## Counterexample

For a representation-finite algebra A write N = |ind A|, let a_k count
basic normal right modules with k indecomposable summands, and set
p_k = a_k / binom(N,k).

**Theorem.** Over any field, take the path algebra of the oriented line

    R^(24m) L^m R^m L^(24m),       m ≥ 100000,                        (1)

where each letter denotes an arrow, R to the right and L to the left.
There are n = 50m+1 vertices. Then

    p₄² < p₃ p₅.

This is an analytic family, including n = 5,000,001. No search or
coefficient computation for that quiver is needed. The witness concerns
the normalization in Claim 6. It gives no failure of ordinary
log-concavity. A variant below works at **every prescribed index k ≥ 4**.

## Why two short arms matter

First use the word R^a L^b R^b L^a for positive a,b. Number the vertices
from 1 on the left, so n = 2a+2b+1. The indecomposables are the thin
intervals [l,r], with identity maps on their support, hence
N = n(n+1)/2. This is also immediate from the string classification
over any field, since a reduced walk on the line is an interval and
there are no bands. See W. Crawley-Boevey, *Classification of modules
for infinite-dimensional string algebras*, arXiv:1308.6410v2, source
`arxiv-source.tex`, lines 87–118, 179–204, 350–366. Its conventions
for representations use left modules and the reversed path product.

Call X = [l,r] central if the arrow immediately outside each endpoint
exists and points out of X on that side. Such intervals are exactly

    a+2 ≤ l ≤ a+b+1 ≤ r ≤ a+2b.

They have a single top at s = a+b+1, with all internal arrows
directed away from s. For a finite collection of other intervals,
X lies in their Fac exactly when one of them contains X. Indeed, a
map hitting the top generates X, hence must come from an interval
containing X. To hit this one-dimensional top from a sum, at least
one component must hit it. Conversely, a containing interval projects
onto X because both boundary arrows point out. Thus the fraction of
all intervals that contain X, including X itself, is

    h_X = l(n−r+1) / N.

For any noncentral interval at least one boundary arrow is missing or
points in. If this happens at the left end, any map to the interval
nonzero at l must come from an interval with the same left endpoint.
Indeed an interval starting later is zero there, and for one starting
earlier and reaching l the arrow into l forces the map to vanish there.
At the right end the same argument uses right endpoints. Thus, apart
from pairs sharing a left or a right endpoint, a failure of normality
can occur only at a central interval. This handles generation by sums.

## Counting bounds

Use ordered k-tuples of intervals with repetitions allowed in the ambient
count, each of the N^k tuples counted once. Put

    δ = b² / N,         z_X = 1−h_X,
    C_k = k · average_X (1−z_X^(k−1)),

where the average is over the b² central intervals. At each position i
count the event that its interval is central and contained in another
position's interval. The sum of the k event fractions is δ C_k. Two
specified events overlap in a fraction at most δ² since both positions
must be central. Consequently the union fraction lies between
δ C_k − binom(k,2)δ² and δ C_k.

The fraction of ordered k-tuples with distinct entries forming a normal
module is p_k times the fraction of tuples with distinct entries.
It is at most one minus the union fraction. Conversely, avoiding both
the union and all coincidences of left or right endpoints suffices
for distinctness and normality. For each pair the fraction sharing
a left endpoint is at most n/N = 2/(n+1), by fixing the first entry.
The same bound applies at the right. The fraction with any identical
entries is at most binom(k,2)/N. Since p_k ≤ 1, we get

    1−δ C_k − 4 binom(k,2)/(n+1)
       ≤ p_k ≤ 1−δ C_k + binom(k,2)(δ² + 1/N).                       (2)

For (1) put a=24m, b=m. Then N = (50m+1)(25m+1),

    1/1300 < δ < 1/1250,       0.49 < z_X < 0.54.

Indeed l and n−r+1 lie between 24m+2 and 25m+1. The key difference is

    2C₄−C₃−C₅ = average_X z_X²(1−z_X)(3−5z_X)
                > 0.49² · 0.46 · 0.30 > 0.033.

Also C₄ ≤ 4, C₃ > 2 and C₅ > 4. Apply the lower estimates in (2) at
3 and 5 and the upper estimate at 4. For numbers in [0,1], a product
changes by at most the sum of the changes of its factors. Hence

    p₃ p₅ − p₄²
       ≥ δ(2C₄−C₃−C₅) − δ²(C₄²−C₃ C₅+12) − 52/(n+1) − 12/N
       > δ(0.033−20δ) − 52/(n+1) − 12/N
       > 0.

In the last line the positive term exceeds 0.017/1300 and the two
subtracted terms sum to less than 0.000011.

More generally put a = d³, b = d² and let d grow. Then δ is asymptotic
to 1/(2d²), 1/n is negligible compared with δ, and z_X tends uniformly
to 1/2. For each fixed k, (2) gives

    p_k = 1 − δ k(1−2^(1−k)) + o(δ).

Taking the second difference gives

    p_{k−1} p_{k+1} − p_k² = δ (k−3)/2^k + o(δ).

This proves the claimed failures at every fixed k ≥ 4.

## The quadratic coefficient in any orientation

For a hereditary oriented line on n vertices, let L and R now be
the sets of edge indices oriented left and right, edge i connecting
i to i+1. For X = [l,r], a single interval surjects onto X exactly
when it contains X and every boundary where it extends beyond X
points out. This follows by commutation at the boundary. The number
including X is the product of

    1 + (l−1) [l−1 ∈ L],     1 + (n−r) [r ∈ R].

A sum of copies of a single interval cannot do more, since any
epimorphism requires containment and an inward extension forces
vanishing at that boundary. A bad pair therefore has a unique proper
quotient direction. Summing the product minus 1 over l ≤ r gives

    a₂ = binom(N,2) − binom(n+1,3) − Σ_{i<j, i∈L, j∈R} i(n−j).         (3)

The two linear contributions sum to Σ_i i(n−i) = binom(n+1,3).
In particular the difference a₂(A)−a₂(A^op) equals
−(1/2) Σ_{i∈L} i(n−i)(n−2i), by collecting the terms with i∈L.

The quadratic coefficient is maximal precisely when all R precede
all L, equivalently there is no interior source. In those orientations
the bivariate product formula in [the grid note](2026-12-31-175828-minimal-generators-at-each-level-for-string-algebras.md) telescopes
to ∏_{j=1}^n (1+t(q+...+q^j)). In detail, at the common sink the
numerator is P_n and the two straight arms of lengths m,n−1−m
supply exactly the two denominator factors. In particular the
univariate polynomial is ∏_{j=1}^n (1+j t), and (3) proves that no
other orientations give this polynomial.

There is a dual orientation test for the distributive case of
Claim 4. For any admissible quotient of the line the quotient-closed
lattice is distributive exactly when all L precede all R. Those
orientations satisfy the independent order-ideal description of (4)
in the grid note. Conversely an interior sink supports the three
vertex inward fork. The modules on these vertices form the module
category of a factor algebra, and its quotient-closed lattice is the
lower interval below that category. This fork is unaffected by
admissible relations. Writing X,Y for its two length-two intervals
and Z for the full interval, the closure of Z is join-irreducible,
since besides Z it contains only the two outer simples. It is below
the join of the closures of X,Y by the map from their sum, and below
neither of them, contradicting distributivity. In the hereditary
scope of Claim 3 the sorting order is dual to this lattice.

## An interval recurrence for arbitrary orientations and relations

The same elementary argument gives a formula for F beyond the
single-sink orientations. It allows any admissible relations on the
line. The surviving indecomposables are the intervals containing no
zero path, since between any two vertices there is at most one path
and decomposition as representations of the line respects the
relations. Make two lists, each in order of decreasing priority.

* For left endpoints, take i+1 for i∈R in decreasing order, then
  1, then i+1 for i∈L in increasing order.
* For right endpoints, take i for i∈L in increasing order, then
  n, then i for i∈R in decreasing order. Write ρ(r) for its priority
  numbered from n down to 1.

For two intersecting intervals a nonzero map Y → X exists exactly
when both endpoints of Y have at least the respective priorities of
those of X. It has image the whole intersection. In fact on the
intersection the map is a single scalar, and a nonzero scalar works
exactly when a boundary in Y alone points out of the intersection,
and a boundary in X alone points in. These are precisely the two
list comparisons.

Process surviving intervals in lexicographic order of decreasing
left and then decreasing right priority. Start with h=(0,...,0) and
weight 1. At [l,r] either keep h unchanged or replace each h_x for
l ≤ x ≤ r by max(h_x,ρ(r)), multiplying by t in the latter case.
Allow the latter choice only if it changes at least one coordinate.
Sum weights at identical states and finally over all states.

Indeed h_x records the largest right priority of a chosen interval
containing x. Every earlier choice already has sufficient left
priority. A new interval is generated by the earlier ones precisely
when at every x in it some earlier map hits its coordinate line,
that is, h_x ≥ ρ(r) throughout. No later interval can map nontrivially
to an earlier one. Thus the recursion counts exactly the normal sets.
One may discard all earlier states except their totals by h. No Weyl
group or module enumeration beyond the surviving interval list is
needed.

## The sorting formula beyond hereditary algebras

Here assume A is basic representation-directed over an algebraically
closed field, as in [op-invariance:14](../../op-invariance/CLAIMS.md#14-representation-directed-graded-op)
(`proved/agent`, independently reproved there). Write ω for its reduced
Auslander–Reiten mesh word, N for its length and w_A for its product.
For each w in the Bruhat interval [1,w_A] let D be the lexicographically
first reduced support for w in ω. At every position i with letter s_i
write α_i for that letter's simple root and v_i for the product selected
strictly after i. Set β_i = v_i⁻¹ α_i. Define

    e(D) = #{h outside D : s_{β_h} β_i is positive for every i < h},

where s_β denotes reflection in the root β. Then the level and minimal
generator enumerator is

    B_A(q,t) = Σ_{w ≤ w_A} q^{N−ℓ(w)} t^{e(D)}.

For B_(A^op) use ω in reverse. Indeed the
[directed proof](../../op-invariance/representation-directed-graded-op-categorical-proof.tex),
lines 1689–1710 and 2193–2223, identifies the deleted sets with the
sorted supports and tests them by positivity of all β_i. This last
test is the left-ascent condition on v_i. Inserting h into D leaves
all β_i for i ≥ h unchanged. For i < h it multiplies v_i on the
right by v_h⁻¹ s_h v_h = s_{β_h}, so the earlier β_i are precisely
the ones reflected. A surviving insertion means exactly that deleting
one more indecomposable preserves closure. This proves the formula
and gives the extension sought in O2 without a fresh enumeration
of adjoining supports. The right-sorted description gives the reversed
case by duality.

## Canonical implications

Claim 6 is refuted, including within hereditary type A. The exact
orientation test (3), the product in the maximizing case and the
recurrence answer the stated formula and asymmetry directions in
these scopes. Neither the finite positive corpus nor the earlier
class theorems are contradicted.
