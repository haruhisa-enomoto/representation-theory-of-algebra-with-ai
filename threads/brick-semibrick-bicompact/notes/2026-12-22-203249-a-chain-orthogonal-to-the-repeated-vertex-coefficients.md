# A chain orthogonal to the repeated-vertex coefficients

Date: 2026-12-22T20:32:49+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Here is the additional matrix calculation for several summands at
a new source. We use algebraically closed k in arbitrary characteristic.
The hypothesis for all allowed supports and multiplicities is
finiteness of bricks at each fixed tuple of dimensions. It suffices
that there be no infinite semibrick at bounded dimensions, since
the families constructed below are pairwise Hom-orthogonal and
the final dimension estimate is strict.

Use (3) of the [one-vertex calculation](2026-12-22-201126-a-subspace-at-one-vertex-of-a-nakayama-module.md)
on a fixed finite list of long labels (a,e) of height two and
short labels (a,e) of height one. We write A_i for the a≥i flag
and E_j for the e≤j flag. Assume the longs lie on a=0 or e=0.
Adjoin a disjoint nonempty chain of labels of height one with
zero maps across to the first list. Write L,N,O for the sums
of the multiplicity spaces on the long labels, the original short
labels and the extra chain, respectively. The problem is a subspace

    H ⊆ L⊕N⊕O⊕L

with maps between such objects of the form

    (t,n,o,s) ↦ (bt, ut+gn, do, pt+vn+bs).                     (1)

Here b,g preserve A and E, d preserves the increasing flag of the
extra chain, u preserves A, v preserves E and p is free. In
particular b is triangular on a chain ordered by (−a,e), with
entries from larger to smaller. We ask for finiteness of bricks
on the fixed support, allowing arbitrary multiplicities.

When both a positive a and a positive e occur on L, we require
the following additional family tests. We may use also the short
label (0,0). For any a and e in the two lists L,N, we
may use (a,e) as a short label if it is coordinatewise below
some short label, or if a is at most some long a or e at most
some long e. This is on the grid of *occurring* individual
coordinates together with zero. The rule includes coordinate
axes, and the short labels can be used together with the given
longs and the whole extra chain. Multiplicities may always be
zero when using family tests.

**Lemma.** Under these hypotheses there are just finitely many
bricks. The proof uses the
[critical poset calculation](2026-12-22-200919-critical-subspace-systems-with-a-common-flag-and-opposite-matrices.md)
and, in the last case, a positive lower bound on the dimension
of the endomorphism space.

## One arm

When L=0 use the critical poset calculation on the rows indexed
by the two disjoint short posets. When O=0 and L has some
position at a=0, the subspace projects onto the first L and misses the
last L by using p alone. Any nonzero projection to N of a vector
with t=0 would allow a nonzero u landing there and p compensating.
If L≠0 we therefore just have a graph on t, with the bottom
entry removable by p and the N entry on the a=0 columns removable
by u. The projection on any such column now gives an idempotent,
leaving only elementary bricks. We will
consider occupied L,O below. The opposite case e=0 can be
transposed throughout by taking annihilators and interchanging
a,e and the two long layers, reversing the extra chain.

By p we again have projection onto the first L and zero intersection
with the last L. Likewise H projects onto O and misses O, by
using d with image in a first occupied flag step or with a
functional from the last one. Suppose first all longs have a=0.
Among vectors with t=0, projection to O is injective: otherwise
use u,p as before. Its image is a subspace V of O. Split
O=V⊕U compatibly with its flag and choose coordinates

    H = { (t, hw, xt+w, yw) : w∈V, t∈L },                      (2)
    h:V→N,         x:L→U onto,          y:V→L.

Indeed we may use u,p to remove the N and bottom components on t.
The map d must preserve V, with induced filtered maps δ on V,
γ on U and off-diagonal from U to V′. Equations on (1) become

    γx=x′b,        gh=h′δ,          by+vh=y′δ.                  (3)

The off-diagonal is free and determines u,p together with the
other data, by comparing t-vectors. Therefore on a brick every
occupied flag position of U is strictly below every occupied
position of V. On this fixed choice of positions the off-diagonal
vanishes also between objects.

Replace U by the quotient of L with the inverse image flag
including ker x. Then b preserves two flags on L and determines
γ. Split these flags simultaneously. The L labels are refined
by pairs of positions, ordered in both coordinates. Equations
(3) are now the row case of the critical poset calculation on
V with its flag, with all rows on V. Use the N rows ordered by
(−a,e) and the refined L rows. Entries from an N row to an L row
are allowed if e_N≥e_L. These are poset operations, by monotonicity
of e on both lists. Conversely any such system lifts, including
when some labels vanish. Take U as the quotient specified by the
pairs, O with its split flag and use (2). The disjoint ordered
positions of U,V ensure the same Hom description for all lifts.
The infinite alternative of the critical poset calculation is
excluded. There are finitely many flag positions and choices,
proving finiteness for one arm.

## Both arms and the length of the extra chain

Now some long a and some long e are positive. Write L=R⊕P,
where R has e=0 and P has e>0. Maps P→R are unrestricted in b.
We first exclude a chain of length at least three.

Use one long of each strict arm R,P, one (0,0) short, and three
successive occupied positions of O in increasing order. In
coordinates on R,P take, for varying λ∈k,

    ((r,s), n+r, (r,n,w), (λw,w+n)),          r,s,n,w∈k.        (4)

To map the λ space to the μ space, the first O-coordinate forces
b diagonal and the first row of d zero outside its diagonal.
Comparing the short coordinate with the second O-coordinate forces
the second row diagonal too, since u on R is zero. It equates g
with the R scalar and both of the first two O scalars. At the
bottom P comparison on w,n equates the P scalar and the third
O scalar with g, since v into P vanishes. In R the w coefficient
gives (λ−μ)g=0. These comparisons determine all of u,v,p.
This gives an infinite semibrick.

For a chain of length one there cannot be a brick with both arms
occupied. Here are the details. Among t=0 vectors, projection
to O is injective since a=0 occurs on L. Let W be its image,
with maps h:W→N, y:W→L to the short and bottom parts. Since e=0
occurs, h is onto: otherwise take a nonzero row v to R killing
h(W) and compensate by p. Write K=ker h and U=O/W. A nonzero
map U→K acting on O alone preserves H. Thus K=0 or U=0. By
transposition we may assume K=0: the projection for the annihilator
is the annihilator of K in O*, with kernel the annihilator of W
for its map to N*. This follows by taking the annihilator of
the graph of h in N⊕O (the first layer in the dual is the old
last layer).

Use h to write O=N⊕U. Then for some maps x:L→N, q:L→U onto
and y:N→L, the space is

    (t, n+xt, (n,qt), yn).

By p and the choice of the t-lifts this form is general.
Necessarily q|_R is injective. Indeed any nonzero b from P
into its kernel, extended by zero, works with g=d=0. Supply
x b by u on P and cancel b y by v into R, then use p on t.
Split U=qR⊕U′ and change the P columns by R to make qP⊆U′.
The off-diagonal U→N of a change of basis on O removes x on
R since q|_R is injective (choose p again). Now the projection
b onto R and d onto qR with g=0 works: the N equation has
x b=0, the bottom equation is met with v=−b y and the
compensating p. This is nonscalar, as claimed.

## Two positions and both arms

Index the distinct positive a values by 1,2,... in increasing
order and likewise the e values. Include 0 in each list. We
henceforth use these indices.

No long R can have a>1. Otherwise use also short labels
(0,0),(1,1), available by the tests. They have diagonal maps
on their plane N. Use the two labels of O once each and choose
an identification N≅O taking a third line of N to the first
step of O. For just the indicated R line take

    (t, n+xt, n, 0),               0≠x:R→N.

Then g=d preserves three fixed lines, hence is scalar. Also
gx=x′b since u=0, and the bottom comparison determines v,p.
Varying the fourth line im x gives an infinite semibrick.
Transpose for P. Thus we have only the long positions
(1,0),(0,0),(0,1).

The short labels used by the brick lie on the axes or at

    (1,1),  (2,1),  (1,2).

In fact a short (2,2) together with (0,0),(1,1) and one O
label gives the critical four incomparable nodes. A short
(3,1) gives the two mutually incomparable chains
{(0,0),(1,0)} and {(2,1),(3,1)}. With O this gives the critical
(2,2,2). Apply the same argument after transposition. These
exclusions use downward closure on the grid in the family tests,
and the row case of the critical poset calculation.

We finish with a dimension estimate. Lower case letters in the rest
of the proof are dimensions, with the following assignments:

* r,m,p on the three long positions in the indicated order, ℓ=r+m+p,
* n=dim N, o=dim O, w=dim H−ℓ,
* x on (0,0), b_i on (i,0) and c_j on (0,j) for positive indices,
  b=Σ b_i, c=Σ c_j,
* y₀,y₁,y₂ on (1,1),(2,1),(1,2) respectively, y=y₀+y₁+y₂.

Allow zero counts. Thus n=x+b+c+y. Let G be the dimension of
the space of allowed g. Counting comparable pairs gives

    2G = n²+x²+Σ b_i²+Σ c_j²+Σ y_i² − 2xy−2b₁y₁−2c₁y₂.         (5)

The dimension of End(H) is bounded below by the number of free
matrix entries in (1) minus the dimension of the Grassmannian,
since the constraint on H maps linearly to Hom(H,ambient/H).
The latter dimension is

    ℓ²+ℓ(n+o)+w(n+o−w).

Counting p in (1) gives ℓ², and u,v give
ℓn+r(b+y)+p(c+y)+mn. The b block of (1) gives
(ℓ²+r²+m²+p²)/2 and d gives at least 3o²/4. Thus the lower
bound is at least

    (ℓ−o)²/2 + (r²+m²+p²)/2 + G − n²/4 − no/2
       + r(b+y) + p(c+y) + mn.                                (6)

Here we used w(n+o−w)≤(n+o)²/4. Minimize first over real o,
at o=ℓ+n/2. Then minimize over nonnegative r,m,p. Eight times
the resulting bound is

    8G − 3n² − (x−y+c−b)₊² − (x−y+b−c)₊²,

where t₊=max(t,0). By (5) this equals

    n²−4y² + 4(x−y)²
      + 4[y₀²+(b₁−y₁)²+(c₁−y₂)²+Σ_{i≥2}(b_i²+c_i²)]
      − (x−y+c−b)₊² − (x−y+b−c)₊².                            (7)

It is strictly positive when n>0. If both positive parts are
positive, their squared sum is at most 4(x−y)², and n>2y. If
just one is positive then

    n²−(x−y+|b−c|)² = 4(y+min(b,c))(x+max(b,c)) ≥ 4y²

with strict inequality for y>0. For y=0 equality here still
leaves a positive square in (7) since n>0. If both vanish put
z=b+c. The first line of (7) is at least
4((2y+z)²−5y²)/5, by minimizing over x. The second is at
least 4(y−z)₊²/3 by the sum of squares inequality. Their sum
is positive for y+z>0 by expansion (for z≥y the first bound
already suffices). The case y+z=0 is immediate.

When n=0, (6) itself is strictly positive unless all counts vanish.
Thus (6) is a continuous homogeneous quadratic lower bound positive
on the nonnegative cone away from zero. Compactness after normalizing
the sum of the counts bounds every count for a brick. This proves
finiteness using the hypothesis on fixed dimensions. Even using
only the hypothesis on semibricks gives the same conclusion: the
actual number of free entries minus the Grassmannian dimension is
a positive integer, hence equals one at a brick. The orbit then has
full Grassmannian dimension, since invertibility is open and the
stabilizer is the scalar group. There is at most one such orbit
for each tuple of counts and subspace dimension.
