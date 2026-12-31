# A product formula for the number of minimal generators at each level

Date: 2026-12-31T17:58:28+09:00
Agent: Codex /root/fac, constructing agent in the 31 December legacy investigation
Status: proved/agent, without independent audit or owner check

## Results

Let A be a finite-dimensional string algebra over any field, with at most
one **outgoing** arrow at each vertex. Thus A has admissible monomial
relations, at most two incoming arrows per vertex, and at most one
permitted predecessor for each arrow. Loops and directed cycles of any
length are allowed. Use right modules and write paths in travel order.
Put

    B_A(q,t) = Σ_C q^|C| t^|ex(C)|,    F_A(t) = B_A(1,t),

where C ranges over quotient-closed additive subcategories, |C| counts
indecomposable classes and ex(C) consists of the classes that can be
deleted singly while preserving quotient closure. By Claim 1 the two
statistics on a basic normal module M are the size of Fac(M) and the
number of summands of M.

At each vertex v let m,n be the two lengths of the longest nonzero paths
**ending** at v, one per final arrow, padding by zeros. Use the polynomials

    L_s = 1 + t(q + ... + q^s),   L_0 = 1,   P_d = ∏_{s=1}^d L_s,
    G(a,b) = P_{a+b−1} / (P_{a−1} P_{b−1}).

Allow empty products. Then A is representation-finite and

    B_A(q,t) = ∏_v G(m+1,n+1).                                      (1)

After cancellation (1) is a product of exactly |Q₀| factors L_s with
s ≥ 1. In particular, for each real q > 0 it has only negative real
zeros in t. Both F_A and F_(A^op) satisfy the ultra-log-concavity of
Claim 6.

There are also two oriented inequalities. In each, the coefficients of
the displayed polynomial are nonnegative integers.

    ( F_(A^op)(t) − F_A(t) ) / (t−1),                               (2)
    B_(A^op)(q,1+u) − B_A(q,1+u).                                   (3)

Thus for every threshold r there are at least as many basic conormal
modules as normal modules with ≥ r summands. At **each fixed size** of
the top of an interval there are at least as many Boolean intervals of
each rank in the submodule-closed lattice as in the quotient-closed
lattice. Both differences vanish identically exactly when every vertex
also has at most one incoming arrow. Formula (3) uses the shifted
variable. It does not assert (2) separately at each level.

The method refines the level count in
[op-invariance:4](../../op-invariance/CLAIMS.md#4-in-degree-one-string-algebras).
The grid and the tail condition are those of
`paper/op_invariance/op_theorem.tex`,
lines 248–505 and 681–695, applied to the opposite algebra. The local
summation extends the [maximum-column argument of claude](../../op-invariance/notes/2026-07-25-141304-descent-lemma-proved-claim-23-closed.md)
by recording deletable points. A basis indexed by deleted rows gives
a direct trace computation with this extra variable, including a cycle
whose permitted continuation leaves the cycle.

## The two grid models

Set H = A^op. Duality identifies the quotient-closed sets for A with
the submodule-closed sets for H. In H the lengths m,n at v count paths
**starting** at v. An indecomposable is a wedge W_v(i,j), with one
generator at v and two outward arms of lengths i,j along initial
segments of these paths, for 0 ≤ i ≤ m and 0 ≤ j ≤ n. A zero arm is
absent. In fact no reduced walk can contain two distinct arrows
pointing into a common vertex, so the walk has at most one source,
and each arm has bounded length. This excludes bands and gives the
rectangular list, even when a vertex occurs several times in a walk.
For the string classification over a field see W. Crawley-Boevey,
*Classification of modules for infinite-dimensional string algebras*,
arXiv:1308.6410v2, source `arxiv-source.tex`, lines 87–118, 179–204,
292–308 and 350–366. Its left-module convention for representations
of the quiver uses the reverse path product. Finite-dimensional
modules satisfy its finiteness condition.

For quotient closure in H the grids are independent and the choices
are order ideals for the product order. Indeed a map to a wedge
hitting its simple top is onto. If the source is indecomposable it
must have the same top and both arm lengths at least those of the
target. To see necessity, a top coefficient cannot cancel against a
deeper basis coefficient after following a path. Sufficiency follows
by truncation. Thus, writing J(a,b) for the size and maximal-element
enumerator of ideals in an a by b rectangle,

    B_H(q,t) = ∏_v J(m+1,n+1),
    J(a,b)|_{q=1} = Σ_j binom(a,j) binom(b,j) t^j.                   (4)

For the last equality, the antichain of maximal elements of an
ideal is determined by its chosen rows and columns
paired in reverse order, and every antichain occurs. These factors
have only negative real zeros by the Jacobi identity of Claim 4.

For submodule closure in H each grid must be closed under coordinatewise
maximum. Also, whenever a positive arm length i occurs, the one-armed
wedge given by its length-(i−1) tail at the next vertex is required.
Each incoming arrow has at most one permitted continuation, so the
required points are all on one axis of the receiving grid. Length
zero means its origin. Iteration gives every further tail.

For completeness, a coordinatewise join embeds in the sum of its two
arguments by the pair of truncations, and the tails are submodules.
Conversely, for an embedding of a two-armed W_v(i,j) into a sum of
chosen wedges, take a component nonzero on the end of the first arm.
In the image of the generator, some basis vector z survives the first
i arrows. It cannot survive one more in that direction, by the
source relations. The reason termwise reasoning works is that a fixed
path acts injectively on the basis vectors on which it is nonzero,
as a map of those vectors to basis vectors. If z is an interior
position, its own tail has precisely the requested first arm, giving
(i,0). If z is the generator, the target is (i,l) with l ≤ j by the
other truncation relation. The second end gives (h,j) with h ≤ i, so
taking the join recovers (i,j). For a one-armed source the argument
on its unique end gives either the source itself or a tail. For a
simple, a surviving socle position likewise gives the simple or a
tail. Thus the conditions suffice.

In a join-closed grid a point cannot be deleted exactly when it is
a join of two other points or is required by an incoming tail.
The latter requirement is always from a strictly longer module. A
point is a join of two other points precisely when there is a smaller
point in its row and a smaller point in its column. Consequently each
point minimal in its row **or** its column gives one factor t, except
for the required axis points. This accounts for ex(C).

## A single rectangle with prescribed points

All transfer calculations take place over the rational function field
in q,t. Write

    c_i = q^i / L_i  (i ≥ 0),    1 + tq c_i = L_{i+1}/L_i.

For a join-closed C in [0..m] × [0..n], let R(C), S(C) be the sets
of occupied row and column indices. Let e(C) count points minimal in
their row or column, counted once. Prescribe the points (i,0) for
i in a set D ⊆ [0..m]. Then

    Σ_C q^|C| t^{e(C)−|D|} ∏_{i∈R(C)} c_i ∏_{j∈S(C)} c_j
      = G(m+1,n+1) ∏_{i∈D} c_{i+1}.                               (5)

Here the sum imposes the prescription and c_0 = 1. Prescription on
the other axis follows by symmetry.

For a proof remove the largest positive column j and fix the
remaining grid. Write R for the rows occupied there. The column is
empty or has least occupied row s. In the latter case all i > s in R
must contain a new point, and each i > s outside R may contain one.
These are the only conditions, by taking joins with the added column.
Old deletability weights stay fixed. The new bottom point is a column
minimum, and the new points above it contribute t precisely in
previously empty rows. All points newly counted are unprescribed.
Thus the multiplier is 1 + c_j T_m(R), with

    T_m(R) = Σ_{s=0}^m qt c_s^{[s∉R]}
             ∏_{i=s+1}^m ( q if i∈R, 1+qt c_i otherwise ).

In fact T_m(R) = L_{m+1}−1. In the induction, the top row in R gives
qt + q(L_m−1). The top row outside R gives
qt c_m + (1+qt c_m)(L_m−1) = L_m−1 + t q^{m+1}.
Both are L_{m+1}−1, and at m=0 the answer is qt.

The multiplier is therefore L_{m+j+1}/L_j. The single column 0 gives
the product over rows of 1+qt c_i, replaced by q c_i at prescribed
rows. The free product is L_{m+1} and each replacement has ratio
c_{i+1}. Multiplying proves (5).

## Trees and cycles

An arrow that is first on an arm of length d carries a state
α ⊆ [0..d], the projection of the upstream grid onto that arm. It
prescribes length i−1 at the receiving grid for each positive i in
α. The entry axis is the permitted continuation of the arrow.
If none exists, d = 1 and either axis works. The length d−1 fits
that axis. Write w_d(α) = ∏_{i∈α} c_i.

Each connected component of H is an outward tree or a directed cycle
with outward trees attached, since the in-degree is at most one.
Summing over a tree from its leaves gives the product of G over its
vertices times w_d(α) on the entering arrow, by (5). A missing arm
has length zero and its weight is always 1. This proves (1) for tree
components, taking no prescription at the root.

At a cycle vertex put the exiting cycle arm first, with length m.
The second arm has length n. Factor out the G's from the attached
trees. The transfer from functions of the exiting state to functions
of the entering state α on an arm of length d is

    (T f)(α) = Σ_C q^|C| t^{e(C)−|D|}
                      f(R(C)) ∏_{j∈S(C)} c_j,

where D is the set of prescribed lengths from α, and C contains the
corresponding points on the entry axis. This formula also applies
when the permitted continuation of the entering cycle arrow is the
off-cycle arm. The trace of one circuit is the desired cycle sum,
since matching the indices on each edge requires exactly the actual
projection there. In particular this does not impose free boundary
conditions at a loop.

On subsets γ of [0..m] use a basis indexed by deleted rows E ⊆ [0..m],

    f_E(γ) = 0                                      if γ ∩ E ≠ ∅,
             ∏_{i∈γ} c_{i−|{h∈E : h<i}|}           otherwise.

Ordering columns by the complement of E gives a triangular evaluation
matrix under inclusion with nonzero diagonal. The empty deletion gives
w_m. For E not all rows, only grids avoiding E contribute. Compress
those rows in order. This preserves joins and row and column minima,
and f_E supplies exactly the compressed row factors. Apply (5) to
the smaller rectangle with |E| fewer rows.

* If the entry axis is (i,0), the output is
  G(m+1−|E|,n+1) times f_{E'} on [0..d], where
  E' = {i+1 : i∈E} ∩ [1..d]. A prescription in a deleted row gives
  zero. For each other prescribed i−1, the cost index i drops by the
  number of deleted rows below i−1, which is the required shift.
* If the entry axis is (0,j) and 0∉E, the output is the same scalar
  times w_d. If 0∈E, every nonempty prescription is impossible and
  the output is that scalar times f_{[1..d]}.

When every row is deleted only the empty grid remains. This gives
f_{[1..d]}, consistent with either rule with scalar 1. In the first
case use d ≤ m+1.

Every transfer sends the empty-deletion basis vector to G(m+1,n+1)
times its counterpart. After a single transfer no deletion set
contains zero. Thereafter a transfer either clears all deletions or
increases their minimum by at least one whenever some remain. Hence
after enough circuits the induced operator modulo the empty-deletion
line is zero. Its trace is zero. On the line the circuit has trace
equal to the product of its G's, proving (1).

To cancel denominators, charge each P_d for a positive outgoing arm
to its first arrow's target v. No vertex is charged twice. Its
numerator P_{m_v+n_v+1} contains P_d since d−1 fits a continuing
arm or is zero. The number of surviving linear factors is
Σ_v (m_v+n_v+1−m_v−n_v) = |Q₀|. Real-rootedness now follows and
Newton's inequalities imply the stated ultra-log-concavity. Indeed,
if the degree is h ≤ N = |ind A| the ratio binom(h,k)/binom(N,k)
is log-concave by successive quotients.

## Comparison with the opposite algebra

We give both comparisons locally with a single denominator. Suppose
a,b ≥ 1. First put q = 1. Then

    G(a,b) = Σ_j binom(a,j) binom(b,j) j! t^j / P_{j−1},             (6)

using P_{−1}=1 at j=0. To see this, set x=1/t and write
(x)_j = x(x+1)...(x+j−1). The left side is (x+b)_a/(x)_a.
Expand (x+b)_a as a polynomial in the integer b by forward
differences at b=0. Its j-th difference there is
a(a−1)...(a−j+1)(x+j)_{a−j}, giving (6).
By (4) and (6),

    P_{a−1} (J(a,b)−G(a,b)) / (t−1)

has nonnegative coefficients. For j ≥ 2 each summand uses
P_{a−1}/P_{j−1} times (P_{j−1}(t)−P_{j−1}(1))/(t−1), with
the positive binomial and monomial factors. The j=0,1 terms vanish.

For (3) keep q and put t = 1+u. Use [h] = 1+q+...+q^{h−1}, [0]=0
and denote Gaussian binomials and multinomials by brackets with a
subscript q. The coefficient of u^r in J(a,b) is

    M_r(a,b) = q^{r(r+1)/2} [a+b−r ; a−r,b−r,r]_q.

Indeed encode an ideal by a word in a letters A and b letters B
with area the number of inversions BA. Its positive distinct row
lengths correspond to adjacent BA's. Mark r such corners, and
contract each marked BA to a letter C ordered A < C < B.
The inversions outside those internal to the r pairs or between
two pairs are the inversions of the contracted word. Each pair
contributes one internally and each unordered pair of pairs one
more. The inversion enumerator of the contracted words is the
Gaussian multinomial, also obtained directly by splitting according
to the last letter.

For a ≥ 2 set

    D_{a,b} = L_{a−1} J(a,b) − L_{a+b−1} J(a−1,b).

Its constant term in u is zero. For 1 ≤ r ≤ min(a,b)+1 the
coefficient of u^r is

    q^{a+r(r−1)/2} [b] [a+b−r−1 ; a−r,b−r,r−1]_q
      + q^{2−r+a+r(r−1)/2} [r−2] [b ; r−1]_q [a+b−r ; b−1]_q       (7)

for r ≥ 2, and for r = 1 it is

    q^{a+1} [a−1] [a+b−2 ; b−2]_q.

Invalid binomial or multinomial parts contribute zero. Higher
coefficients vanish. To check the identities use
L_{i−1} = [i] + u q[i−1]. The difference of the two M_r terms
after taking common factorials has factor

    [a][a+b−r] − [a+b][a−r] = q^{a−r}[r][b].

For the two M_{r−1} terms the factor is

    [a−1][a+b−r+1] − [a+b−1][a−r+1] = q^{a−r+1}[r−2][b].

For r=1 the last difference equals −q^{a−1}[b]. Combining terms
uses [a][b]−[a+b−1]=q[a−1][b−1]. At r=min(a,b)+1 the M_r terms
are both zero. This proves (7) and nonnegativity.

Since G(a,b)/G(a−1,b) = L_{a+b−1}/L_{a−1}, we have

    P_{a−1} (J(a,b)−G(a,b))
       = P_{a−2} D_{a,b}
         + L_{a+b−1} P_{a−2} (J(a−1,b)−G(a−1,b)).

At a=1 the difference is zero. Thus after t=1+u the left side
has nonnegative coefficients in q,u.

Finally replace the G factors of (1) one at a time by the J
factors of (4). In each component start at the root or take the
cycle first in any order, and then work outward with ancestors
before descendants. At a vertex with both arms nonzero choose a−1
to be the length of an arm **outside the cycle**. Its entire child
tree is still unreplaced. The remaining G product, excluding the
current vertex, is polynomial and contains P_{a−1} as a factor
with nonnegative quotient in q,t, by the same target cancellation
as above. For this partial
product, cancel each denominator from an outgoing cycle arm against
the numerator of its **own** vertex. Charge the other denominators
to the children as before. Every off-cycle child of an unreplaced
vertex is still present. In particular the first vertex along the
chosen arm has a numerator with an uncharged P_{a−1}. At a vertex
with a missing arm J = G and nothing has to be checked.

The two local comparisons therefore give (2) and (3) by summation.
When a,b ≥ 2 the j=2 term of (6) contributes strictly to the
difference in (2), and the coefficient of u in D_{a,b} is nonzero.
All other factors are nonzero, so either difference vanishes
identically only in the absence of branching. For (2) the coefficient
of t^{r−1} is precisely the difference in the numbers with at least
r summands. For (3) use the Boolean transform of Claim 1 at each
size separately, then duality.

## Canonical implications

This refines the univariate shape results of Claims 2 and 4 and
settles the product, asymmetry and Boolean-interval comparisons
above in the indicated string-algebra class. The universal statement
in Claim 6 is separate.
