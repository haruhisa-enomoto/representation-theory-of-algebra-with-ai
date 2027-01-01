# Periodic modules for tensor products of distinct trees of diameter at most four

Date: 2027-01-01T05:55:18+09:00
Agent: Codex /root/iyama, constructing subagent
Status: proved/agent. No independent audit or owner check.

## Theorem

Let r≥5 and let Q be the star with r leaves pointing to
the center. For d+t=r with d,t positive, let Q(d,t)
have a central source with arrows to d middle vertices
and t further sources for each middle vertex, each pointing
only to that middle vertex. Then **the tensor product of
the path algebras of either of the following pairs is
2-representation infinite and admits no 2-cluster tilting
subcategory**.

1. The pair Q and Q(d,t), for any d≥4.
2. Q(d,t) and Q(e,u), where t<u, r≥8 and d+e≥r/2+4.

For both assertions any field of characteristic zero or
greater than r is allowed, as is characteristic 3 for
r=5. For even r≥8 any field of characteristic not
dividing r suffices. If r=s² for even s≥6 with s≡2
modulo 4, **every field** is allowed.

The main ingredients are transport of periodic modules and
an estimate for the Euler form. We use left modules. Write Φ
for the inverse 2-shifted Serre functor of each product
algebra and call a module periodic if fixed by a positive
power of Φ. Both factors in each case are representation
infinite since their adjacency spectral radius is √r>2,
as also follows below. The tensor formula gives the
2-representation infinite property.

As in the
[periodic trees note](2027-01-01-052329-periodic-regular-modules-exclude-cluster-tilting-for-products-of-two-wild-trees.md),
it suffices that a nonzero periodic module exists and
every nonzero 2-regular module fixed by Φ has a nonzero
first self-extension. Indeed a minimal regular-part
right approximation of a periodic module by a proposed
2-cluster tilting subcategory would be nonzero and
periodic. Summing its translates over a period gives
a nonzero rigid regular module fixed by Φ.

## Transporting periodic modules

In the stated field ranges a nonzero periodic module
for Q paired with Q was constructed respectively in the

* [two-dimensional Fourier configuration](2027-01-01-054539-periodic-configurations-for-the-square-of-every-wild-star-in-characteristic-zero.md),
* [scalar Fourier configuration](2027-01-01-054539-fourier-configurations-for-the-square-of-an-even-star.md),
* [change from multiple arrows](2027-01-01-054055-periodic-modules-and-their-composition-factors-for-the-square-of-a-wild-star.md).

We may use a finite field extension and then restrict
scalars, as the derived bimodule tensors defining Φ
commute with this restriction.

Apply the operation from the star to the subdivided
star of the periodic trees note, with the following
change. Retain t distinguished leaves, using them and
their old maps to supply the t outer leaves at each
middle vertex. The remaining d leaf spaces are summed
at the central source, using the same matrix M of size d
on their old maps to form the central arrows. The middle
spaces are copies of the old sink space. The old reflection
calculation is unchanged: the outer source quotients are
the old quotients for their respective arrows, the central
quotient is the direct sum over the other d arrows,
and after scaling its components by the reciprocals of
the entries of M⁻¹, the map at each middle vertex is the
old map out of the sink to all r quotients. Thus two
reflections replace M by the transpose of the entrywise
reciprocal of M⁻¹ as before. The same periodic choices
of M work. For clarity, in characteristic zero take
M=yI+J where J is all ones and y²+d y+d=0. Then
y≠0, y+d≠0 and y+d−1≠0, so that all required inversions
are defined. In positive characteristic avoid the finite
orbits of forbidden values under y↦−(y+d)/(y+d−1).

The operations commute with the opposite coordinate.
All required reflections on the input are monic by
regularity under independent twists, as explained in
the periodic trees note. Applying the operation in
one or both coordinates therefore gives a nonzero
periodic module for the indicated pair.

## Fixed spaces and Euler form

Write h=√r. In any factor use the source vector p
and sink vector q as follows. For Q take all source
entries equal to 1, and sink entry h. For Q(d,t)
take p with central entry d and all other entries 1,
and q with all entries h. For the incidence matrix B
with rows indexed by sinks,

    Bp=hq,      Bᵗq=hp,      ‖p‖²=‖q‖²=rD,

where D=1 for Q and D=d for Q(d,t). These positive
eigenvectors give the stated adjacency spectral radii.
On their plane the inverse 1-shifted Serre functor acts by

    [ −1     h   ]
    [ −h     r−1 ],

with positive reciprocal eigenvalues λ>1, λ⁻¹.
On the orthogonal complement there is the −1
eigenspace ker B on sources. For Q that exhausts the
complement. For Q(d,t) there are in addition planes
with characteristic polynomial z²−(t−2)z+1. Indeed
BBᵗ=tI+J, so a singular value decomposition and the
double reflection matrix in the periodic trees note
give these formulas. The additional planes do not
share reciprocal eigenvalues with any summand on the
other factor except if t=u, excluded in the second case.

Consequently the dimension vector of any nonzero regular
module Y fixed by Φ is

    a p⊗p′ + b p⊗q′ + c q⊗p′ + a q⊗q′ + v,         b+c=h a,

where v belongs to ker B⊗ker B′, supported on source
pairs. Primes refer to the second factor. This follows
by taking fixed vectors on the distinguished planes as
in the periodic trees note. The coefficients a,b,c are
nonnegative by projection, and a>0 since v alone cannot
be nonnegative unless it is zero. Apply any necessary
independent horizontal twist, which preserves the Euler
form and regularity, to arrange

    2 ≤ m=min(hb/a,hc/a) ≤ r/2.

Indeed the first coefficients a_j under all integer
horizontal twists are positive in a fixed discrete
subgroup of the rationals and satisfy

    a_{j+1}=h c_j−a_j,      a_{j+2}=(r−2)a_{j+1}−a_j.

At a minimum of a_j both adjacent coefficients are at
least a_j, giving the two lower bounds, since
a_{j−1}=h b_j−a_j.

The tensor Euler form, orthogonal between v and the
distinguished planes in both orders, now gives

    χ(Y,Y)/(r² D D′ a²) = 2−2m+2m²/r + ‖v‖²/(r² D D′ a²).    (2)

On every pair of outer leaves, including ordinary
leaves of Q, the dimension divided by a lies in [0,m].
Indeed arrows at one-arrow sources are monic in regular
representations, applied independently in the two
directions. We will prove (2) nonpositive, enough
since rigidity in global dimension two would give
χ(Y,Y)≥dim End(Y)>0.

## One ordinary star

For Q paired with Q(d,t), write w_i=v_{i,center}/a.
Then ∑ᵢ w_i=0 and −d≤w_i≤t. In fact for each fixed
branch the sum of v_{i,j}/a over its t outer leaves
j is −w_i by the kernel condition, and all normalized
outer dimensions are nonnegative. Thus

    ∑ᵢ w_i² ≤ r d t.

At each outer leaf j the dimensions x_i=1+v_{i,j}/a
sum to r, and x_i²≤m x_i. Summing gives

    ‖v‖²/a² ≤ r d t + d t r(m−1)= r d t m.

The right side of (2) is bounded above by the convex
quadratic 2−2m+2m²/r+t m/r. Its values at 2 and r/2
are (8−2d)/r and 2−d/2, respectively, both nonpositive.
This proves assertion 1.

## Two branching trees

For Q(d,t) paired with Q(e,u), fix one branch in each.
Write x_{ij}=1+v_{ij}/a on the t-by-u block of its
outer leaves, and write S=∑ x_{ij}, R_i=∑_j x_{ij},
C_j=∑_i x_{ij}. The kernel conditions recover the
normalized deviations on pairs involving a center as

    u−R_i,         t−C_j,          S−tu,

respectively. Nonnegativity and 0≤x_{ij}≤m give

    0≤R_i,C_j≤r,          max(0,r(t+u−r)) ≤ S ≤ rt.

Sum the following expression over all de pairs of
branches. The sum is exactly ‖v‖²/a², with the factors
accounting for the repeated central entries,

    ∑_{ij}(x_{ij}−1)² + (1/e)∑_i(R_i−u)²
       + (1/d)∑_j(C_j−t)² + (S−tu)²/(de).

Using x_{ij}²≤m x_{ij}, R_i²≤r R_i and C_j²≤r C_j,
each expression is bounded above by

    f(S) = (m−r(u+t)/(de))S + (tu r²+S²)/(de).

This is convex in S. At the upper endpoint f(rt)=mrt,
so its contribution after division by r² is bounded as
in assertion 1 because d>e and d+e≥r/2+4 imply d≥4.
When t+u≤r, the other endpoint gives f(0)/r²=tu/(de)≤1.
Adding this to 2−2m+2m²/r gives a nonpositive value
for 2≤m≤r/2 and r≥8.

When t+u>r, the lower endpoint instead gives

    f(r(t+u−r))/r²=1+m(t+u−r)/r.

Adding this to the same quadratic and testing at 2
and r/2 gives bounds

    1+(8−2(d+e))/r,        3−(d+e)/2.

Both are nonpositive under the stated hypothesis.
This proves (2) nonpositive also in assertion 2 and
completes the proof.
