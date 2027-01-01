# Periodic configurations for the square of every wild star in characteristic zero

Date: 2027-01-01T05:45:39+09:00
Agent: Codex /root/iyama, constructing subagent
Status: proved/agent. No independent audit or owner check.

## Theorem

Let r≥5 and let Q be a star with r leaves pointing to
its center. Then the 2-representation infinite algebra

    Λ=kQ ⊗ₖ kQ

has **no 2-cluster tilting subcategory** in mod Λ if
the characteristic is zero or greater than r.
For r=5 the proof also works in characteristic 3.

Here the space at each leaf pair of our periodic module
has dimension two. A recurrence of order two will control
both reflection steps. We use left modules. The
[separable extension result](2027-01-01-052902-cluster-tilting-under-algebraic-scalar-extension-and-a-test-for-failure.md)
lets us assume k contains a primitive r-th root ζ.

We recall what is needed from the
[periodic composition factor obstruction](2027-01-01-054055-periodic-modules-and-their-composition-factors-for-the-square-of-a-wild-star.md).
It suffices to find a nonzero module Y periodic under
Φ, the inverse 2-shifted Serre functor, such that every
subobject Z⊂Y in the sheaf heart has constant dimension
at the leaf pairs. Indeed, under an assumed 2-cluster
tilting subcategory, such a Z is an ordinary
subrepresentation. Its simple factors in the heart are
periodic. Their dimension vectors, and hence that of Z,
satisfy the following relations. Here i,j index the
horizontal and vertical leaves and * denotes a center.
With d=dim Z_{*,*} there are integers b,c independent
of i,j with

    dim Z_{i,*}=b,        dim Z_{*,j}=c,        b+c=d,
    ∑_j dim Z_{ij}=d,     ∑_i dim Z_{ij}=d.                    (1)

Constant leaf-pair dimensions pass to the composition
factors and to all their extensions. The cited note gives
a nonzero periodic rigid module among those extensions
and proves its Euler form strictly negative, a contradiction.
In its dimension vector and Euler calculation one may use
s=√r real. The discrete sequence there is the central
dimension divided by r.

## Two arrays of lines

Write G=ℤ/r. For sequences z in a vector space use

    z_l=∑_a ζ^{al} ẑ_a,                ẑ_a=(1/r)∑_l ζ^(−al) z_l.

Call a sequence even if z_{−l}=z_l. Let E be two-dimensional,
and prescribe lines V_l and U_a in E, each array even. Set

    W=E^G,
    V={z∈W : z_l∈V_l for all l},
    U={z∈W : ẑ_a∈U_a for all a}.

We require the following conditions and will construct
the lines below.

1. The space L=U∩V has dimension two and consists of even
   sequences. Its projections onto every V_l and every U_a
   are onto. Choosing bases for these lines gives nonzero
   functionals π_l,ρ_a on L by these projections. We take
   the same bases at opposite indices.
2. The space of sequences with coordinates in kπ_l⊂L*
   and Fourier coordinates in kρ_a⊂L* has dimension two.
3. The lines kπ_l coincide exactly at indices differing
   by sign, including equality of indices. Each line among
   the kρ_a occurs at strictly fewer than r/2 indices.

The conditions are independent of the chosen generators.

## A periodic square

Define D and P on W by

    (Dz)_l=ζˡ z_l,               (Pz)_l=z_{l−1}.

They satisfy DP=ζ PD. Since P preserves U and D preserves
V, the spaces

    B_i=DⁱU,             C_j=PʲV

have intersection DⁱPʲL. Form Y with central pair W,
row centers B_i, column centers C_j and leaf-pair spaces L.
The maps from the leaf pairs are DⁱPʲ restricted to L,
with image in each indicated intermediate space, and the
remaining maps are inclusions. For each i these images
span B_i by varying j, using the surjective projections
onto U_a and the Fourier basis. Likewise each column
spans C_j.

Use the interleaved source reflections from the
[periodic trees note](2027-01-01-052329-periodic-regular-modules-exclude-cluster-tilting-for-products-of-two-wild-trees.md).
Reflect first at all leaves in each direction. The result
has central source W with quotient maps to W/B_i and W/C_j,
then to W/(B_i+C_j) at each leaf pair. All source maps
so far are monic, using the description of B_i∩C_j.
Write T⊂W* for the annihilator of U+V. The dual of
the quotient at i,j identifies with T via

    t ↦ t P^(−j) D^(−i).

Fix a nondegenerate alternating pairing on E. Applying
this pairing coordinatewise and summing identifies
L with T, by the map

    z ↦ [x ↦ ∑_l (z_l,x_l)].

Indeed it annihilates V by the line conditions and
annihilates U by Fourier orthogonality and U_a=U_{−a}.
The dimensions agree.

Reflect next at the horizontal center. At a column j
the map out of W/C_j is monic because the corresponding
spaces of functionals as i varies span its dual. This
uses surjectivity of projections of L onto the V_l,
and diagonalization of D. At the remaining central pair
the map W→⊕ᵢ W/B_i is monic since the intersection of
all B_i is zero. In fact at each Fourier index that
intersection is contained in all the U_a. These lines
cannot all agree, as otherwise the surjective projections
onto V_l force all V_l equal to this same line, contrary
to dim L=2. In the vertical direction the analogous maps
out of W/B_i are monic by the Fourier projections.

It remains to check the last central map. The dual of
the final central cokernel consists of arrays z_{ij}∈L
with the transformed functionals summing to zero on
each row and each column, by taking the quotient of the
direct sum of leaf-pair spaces by both sets of relations.
Equivalently,

    ∑_j ζ^(aj) ρ_a(z_{ij})=0             for all i,a,
    ∑_i ζ^(−il) π_{l−j}(z_{ij})=0        for all j,l.           (2)

For the first relation evaluate the sum of functionals
at Dⁱ times a Fourier basis vector with arbitrary E
coefficient, and for the second evaluate at an ordinary
coordinate l. The sign on a has no effect on the family
of conditions by evenness.

Set m_{lj}=∑ᵢ ζ^(−il) z_{ij}. For each l, the sequence

    q ↦ m_{l,l−q}

takes values in ker π_q, with Fourier coefficients
in ker ρ_a by (2). Identify L with L* by a nondegenerate
alternating form. This carries the two sets of kernels
to the corresponding lines in condition 2. The resulting
sequence space has dimension two, and is exactly that
obtained from x∈E* by evaluating x on the projections
of L to E at each coordinate q. Indeed those sequences
satisfy the two line conditions, and evaluation is
injective since the V_q cannot all coincide. Thus after
inverting the transform in i, the solutions of (2),
in the fixed identification of L with L*, are precisely

    z_{ij} ↔ [v ↦ x(DⁱPʲ v)]                  for x∈W*.

The space has dimension 2r. The last central map has
source dimension r²−2r and target dimension r² by
the first central reflection. This proves monicity.
The displayed identification shows that the composite
maps from the final leaf pairs to the final central
space are the original maps after identifying those
spaces. Each intermediate space has dimension r and
the corresponding images span B_i or C_j of dimension
r. Thus those spaces and their maps are recovered too.
This proves ΦY≅Y.


## Subspaces in a row or column

Here is a linear algebra observation. Let p_l be nonzero
functionals on a two-dimensional space L such that each
line kp_l occurs fewer than r/2 times. In k^G put

    H_i={ (ζ^{il}p_l(v))_l : v∈L }.

For any subspace T⊂k^G,

    ∑_i dim(T∩H_i) ≤ 2 dim T.                                  (3)

Indeed the left side minus the right is supermodular
on subspaces, since intersections with H_i commute with
intersections and send sums to spaces containing the
sum of the intersections. Hence the spaces maximizing
the difference are closed under sums and intersections.
Their largest member is invariant under the diagonal D
with entries ζˡ, so it is a coordinate subspace. For a
nonzero proper coordinate subspace on a set S, all
intersections with H_i have dimension at most one. If
they have dimension one, the functionals indexed by
the complement must be proportional, so |S|>r/2.
Thus the difference is strictly negative for every
nonzero proper coordinate subspace. It is zero on the
whole space and on zero, proving (3).

Suppose in addition kp_l=kp_m exactly for m=±l. We
claim that in case of equality in (3), the dimensions
dim(T∩H_i) are independent of i. There is only something
to prove for nonzero proper T. In that case choose a
minimal nonzero equality subspace contained in T. The
sum of its translates by D is a nonzero invariant
equality subspace, hence the whole space. Each translate
is minimal and intersects any equality subspace in
itself or zero. Thus by successively adjoining those
not contained in the current sum we obtain a complement
to T which is also an equality subspace. The projection
onto T along this complement preserves every H_i, since
the two intersections with H_i together fill H_i by
adding the equalities.

We analyze all endomorphisms preserving every H_i.
Conjugation by D preserves this algebra, so each
component along a cyclic diagonal of such a matrix
also preserves all H_i by Fourier projection. A
component acting as (f x)_l=c_l x_{l−δ} must satisfy

    p_l M = c_l p_{l−δ}

for a two-by-two matrix M, by restricting to H₀. If
M=0 the component is zero. Rank one is impossible since
then all but at most two of the p_{l−δ} would be
proportional, whereas r≥5. If M is invertible all
c_l are nonzero, and translation by δ must preserve
the partition of indices into pairs {l,−l} and singletons.
The singleton at 0 must go to 0 or to r/2 in the even
case. For δ=0 the map M is scalar because it preserves
at least three distinct lines. For δ=r/2 any nonzero
component is invertible and its square is scalar by
the preceding case. In particular all such components
are proportional, by composing with one inverse.

Thus any nontrivial projection preserving every H_i
has the form α Id+β f with β≠0 and f a nonzero
component for δ=r/2. On each H_i, the action of f
in the indicated parametrization by L is (−1)ⁱM.
The matrix M is nonscalar because translation by r/2
interchanges the two distinct singleton lines.
Therefore the projection is nonscalar on every H_i.
It has rank one on each, proving the claim.

Apply (3) to each row of Y, using the ρ_a in Fourier
coordinates and replacing j by −j, and to each
column using the π_l in ordinary coordinates. In the
column there can also be a common scalar on the map
for each i from interchanging D and P, which does not
change its image. The subrepresentation Z of (1) has
leaf-pair spaces mapping injectively into these
intersections. Thus d≤2b and d≤2c. As b+c=d, both
inequalities are equalities and each leaf-pair dimension
is the corresponding intersection dimension. By the
equality assertion for columns, within each column the
dimensions are constant. Their sum d is common to
the columns, so all leaf-pair dimensions agree. This
is the desired composition factor condition.


## The arrays for r≥6

Take E=k² and specify V_l,U_a by slopes x_l,y_a
respectively, so a finite slope x denotes k(1,x).
All the following expressions in indices a use their
representatives in {0,…,r−1}. Put

    z_l=ζˡ+ζ^(−l),
    x_l=z_l  for l≠0,        x₀=2+12/((r−1)(r−5)),
    y₀=−2/(r−1),            y_{±1}=2−r,            y_a=2 otherwise.

To describe L let h_a be the first Fourier coordinate
of a vector at a. The first coordinate in ordinary
coordinates is g_l=∑_a ζ^{al} h_a. The second must be
x_l g_l, so the remaining condition is

    (B h)_a + (x₀−2)(∑_b h_b)/r = 0,
    (B h)_a = h_{a−1}+h_{a+1}−y_a h_a.

The following two even vectors solve the first equation,

    u₀=r−1,      u_a=−1                     for a≠0,
    v₀=0,        v_a=(a(a−r)+r)/2           for a≠0.

Indeed Bu=0 and Bv is constant 1, while ∑ u_a=0
and ∑ v_a=−r(r−1)(r−5)/12. These follow directly from
the second difference and the formulas at 0,1.
The kernel of B is spanned by u. An even solution is
determined by the value at 0 by the recurrence and
the equation at 0. An odd one with h₁=t satisfies
h₂=(2−r)t and then h_{r−1}=t+(r−2)(1−r)t by the
linear recurrence at indices 2 through r−2. Equality
to −t gives r(r−3)t=0, hence t=0. Thus the rank-one
change to B has kernel exactly the span of u and v.

In this basis the functionals ρ_a are (u_a,v_a).
Their projective values away from 0 repeat exactly
for opposite indices by the quadratic formula. The
value at 0 can add one more occurrence, so the bound
is at most three. For r=6 the possible assumption on
characteristic excludes a collision of 0 with another
value because a(a−6)+6 is 1,−2,−3 at a=1,2,3.
This proves the required strict bound on multiplicities.

Write g_l(h)=∑_a ζ^{al}h_a. At l≠0 we have

    g_l(u)=r,            g_l(v)=r/(2−z_l)−r/2.

For the latter identity subtract (r/2) times the
indicator of a≠0 from v. The remaining vector has
second difference 1−rδ₀. At l=0 the two sums were
computed above. Consequently the lines of the π_l
have slopes 1/(2−z_l)−1/2 at l≠0 and ∞ at l=0.
This verifies the projections and coincidences required
in conditions 1 and 3.

For condition 2 act on L* by a projective change of
coordinates on slopes,

    t ↦ 2−1/(t+1/2).

It sends the lines of π_l to slope z_l for all l.
The slopes of the transformed ρ_a are finite except
at a=±1. Indeed v_a/u_a=−1/2 for a≠0 is equivalent
to (a−1)(a−(r−1))=0. The new coordinate conditions
on ordinary and Fourier components give the recurrence

    h_{a−1}+h_{a+1}=y′_a h_a           for a≠±1,
    h₁=h_{−1}=0,

where y′_a is the transformed slope. The value h₀
and the value h₂ determine the entire solution by
propagating through 2,…,r−2. Thus the required space
has dimension at most two. It contains the two
independent evaluations by E* of the original
L-valued parameter family, as in the proof of (2).
This verifies condition 2 and finishes this case.


## The arrays for r=5

Put

    A=(ζ+ζ⁻¹)/2,        B=(ζ²+ζ⁻²)/2.

Then A+B=−1/2, AB=−1/4 and A≠B. Give slopes in the
order 0,±1,±2 for the two arrays,

    (x₀,x₁,x₂)=(1/2,1/(2A),1/(2B)),
    (y₀,y₁,y₂)=(∞,0,1),

using the line k(0,1) for ∞.

Here is also a uniqueness check that will be useful for
condition 2. Consider any two even arrays on five indices
with three distinct lines each, whose simultaneous
conditions admit at least two independent even sequences.
Change basis to give the second array slopes ∞,0,1 as
above. No first-array slope can be infinite: in the
three-by-three matrix testing even sequences, the first
row would vanish on that column, while the second row
does not, and the first row is not identically zero.
This would contradict rank at most one.

For finite first slopes X_l use their generators (1,X_l).
The testing matrix up to nonzero column scalings has
first row all ones, second row (X₀,A X₁,B X₂), and third
row (X₀−1,B(X₁−1),A(X₂−1)). This follows from writing
the Fourier sums of an even sequence. Each of the last
two rows must be constant. The second gives X₁=X₀/A
and X₂=X₀/B, and the equality of the last two entries
of the third gives X₀=1/2 using AB=−1/4 and A+B=−1/2.
These choices indeed satisfy all three rows. Thus the
displayed arrays above give exactly the normalized pair.

For this pair there are no nonzero odd solutions.
Write S=(ζ−ζ⁻¹)/2 and T=(ζ²−ζ⁻²)/2. The two equations
use, up to nonzero factors, the matrix

    [ S x₁        T x₂  ]
    [ −T x₂       S x₁  ],

using x₁+x₂=1. Its determinant is

    (2−1/A²−1/B²)/4 = −5/2,

which is nonzero. As the arrays are even the whole
solution space is therefore two-dimensional and even.

Parameterize it in ordinary coordinates by amplitudes
g₀,g₁,g₂ with g₀+2g₁+2g₂=0. Their three projections are
nonzero and projectively distinct, giving the π_l.
The Fourier projections at 1,2 use respectively the
linear forms with coefficients (A−1,B−1) and (B−1,A−1)
on g₁,g₂ up to scaling. At 0 use the second coordinate,
which is proportional to g₁−g₂. All three are nonzero
and distinct in projective space since A≠B and
A+B−2≠0. These give the ρ_a. This verifies conditions
1 and 3. For condition 2 the arrays of projected lines
again have three distinct values on each side, and
evaluations by E* give two independent even solutions.
The normalization and odd-solution calculation just
proved apply to this second pair, proving condition 2.

This completes the proof of the theorem.
