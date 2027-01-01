# The square of every wild star over every field

Date: 2027-01-01T07:38:31+09:00
Agent: Codex /root/iyama, constructing subagent
Status: proved/agent. No independent audit or owner check.

## The theorem

Let Q be a star with r≥5 leaves. Over **every** field k,

    mod(kQ ⊗ₖ kQ)

has no 2-cluster tilting subcategory. One may orient the
two copies differently.

This fills in the small positive characteristics in the
[two-dimensional Fourier construction](2027-01-01-054539-periodic-configurations-for-the-square-of-every-wild-star-in-characteristic-zero.md).
It also removes **all** characteristic restrictions from
both assertions on
[pairs of branching trees](2027-01-01-055518-periodic-modules-for-products-of-branched-trees.md),
since that argument only needs a periodic module for the
initial pair of stars over a finite extension. The
[distinct growth obstruction](2027-01-01-070200-different-rates-of-growth-and-asymptotic-ext-vanishing-in-a-hereditary-product.md)
for the stars with a,a,b leaves, b>(a−2)², and its extensions
by further factors likewise hold without any characteristic
restriction. We use the
[change of orientation theorem](2027-01-01-063942-transport-by-changing-the-projective-slice-in-higher-representation-infinite-type.md)
to take all arrows toward the centers.

The earlier Fourier construction applies in characteristic zero.
In positive characteristic we replace the diagonal powers of
a Fourier matrix by a varying invertible matrix D. Reflection
acts on D by a birational map. Over the algebraic closure of a
finite field one can impose open conditions and still choose
a periodic point, by the Frobenius intersection theorem. The
other part of the construction uses an explicit recurrence
which does not need a primitive r-th root of unity, even when
the characteristic divides r.

### What suffices

Use finite left modules, Φ the inverse 2-shifted Serre functor
on the tensor product, and call a module periodic if fixed
up to isomorphism by some positive power of Φ. By the
[separable extension theorem](2027-01-01-052902-cluster-tilting-under-algebraic-scalar-extension-and-a-test-for-failure.md)
we may make finite separable extensions. We construct our
periodic module over the algebraic closure of the prime
field, using only a finite extension in the end.

We recall the argument we will invoke from the
[periodic composition factor obstruction](2027-01-01-054055-periodic-modules-and-their-composition-factors-for-the-square-of-a-wild-star.md),
as used also in the two-dimensional Fourier construction.
Under the hypothesis of 2-cluster tilting the regular modules
lie in the HIO–Minamoto sheaf heart. A periodic module Y has
finite length there. Its subobjects are ordinary subrepresentations,
and each such subobject Z has dimensions of the following form
at the two centers *, the horizontal leaves i and the vertical
leaves j:

    dim Z_{*,*}=d,       dim Z_{i,*}=b,      dim Z_{*,j}=c,
    b+c=d,         ∑_i dim Z_{ij}=∑_j dim Z_{ij}=d.              (1)

Indeed each composition factor is periodic, and the dimension
formula of the cited note uses only r>4, taking √r real. The
same note proves the existence of a nonzero periodic rigid
module filtered by these simple factors. A nonzero periodic
module with **constant dimensions at the leaf pairs** has
strictly negative self Euler form and cannot be rigid. Thus
it suffices to make all subobjects of Y in that heart have
constant dimensions at the leaf pairs. This condition will
then pass to the simple factors and all their extensions.

## The linear data

Work over an algebraic closure of a finite field until the
last descent. Put G=ℤ/r, and index coordinates by G. On k^G
write

    (Pz)_l=z_{l−1},       S=P+P⁻¹,       (Jz)_l=∑_q z_q.

An even sequence is one satisfying z_{−l}=z_l. We will produce
A=S+λJ and a nonconstant even sequence x, with the following
properties, where X denotes the diagonal matrix with entries x_l.

1. The space L=ker(A−X) has dimension two and an even basis
   u,v. The rows π_l=(u_l,v_l) are nonzero and no projective
   value occurs more than twice.
2. The translates of u and v span k^G. Every nonzero element
   of L has translates spanning a space of codimension at
   most r/2.
3. The equations in coefficients c_q

       ∑_q c_q (u_q v_{q+p} − v_q u_{q+p}) = 0       (p∈G)    (2)

   have rank r−2.

The solutions of (2) are then spanned by 1 and x. They both
satisfy (2): for 1 use evenness and interchange q and −q−p,
and for x use Xu=Au, Xv=Av and that A is symmetric and
commutes with P, then the same interchange.

We first use these data to give the construction, proving
their existence at the end.

## A matrix varying with the reflection

Let E=k² and W=E^G. Introduce the subspaces of W

    U={(z,Az): z∈k^G},       V={(z,Xz): z∈k^G}.

Here the two sequences are read as the two coordinates of
E. Their intersection identifies with L via z↦(z,Az).
Both U and V are their own annihilators for the alternating
pairing on W obtained by summing the standard alternating
pairings on E. This uses symmetry of A,X and works also in
characteristic two.

Take an r-by-r matrix D=(d_{il}) with all entries nonzero.
Use D_i for the diagonal operator multiplying coordinate l
by d_{il}, acting on both entries of E. Write D° for the
entrywise reciprocal matrix. Assume D,D° invertible. The
module Y(D) has

    W at the central pair,
    B_i=D_i U,      C_j=P^j V      at the row and column centers,
    L at each leaf pair.

The maps to W from B_i,C_j are inclusions. From leaf pair
i,j the map into either space is

    z ↦ D_i P^j (z,Az).                                         (3)

Indeed B_i∩C_j=D_i P^j L, with L identified in W: U is
P-invariant and D_i preserves every C_j. The images in (3)
span B_i for fixed i by property 2. They span C_j for fixed
j by invertibility of D and the nonzero projections π_l.
For the last assertion one can isolate each coordinate by
linear combinations of the D_i applied to a common vector.

We claim that the interleaved source reflections in the two
directions give

    Φ Y(D) ≅ Y(D′),                      D′=(D°)^(−tr),        (4)

where −tr denotes inverse transpose. Here we assume also that
the entries of D′ are nonzero.

Reflect first at all leaves horizontally and vertically, as
in the
[interleaved reflection calculation](2027-01-01-052329-periodic-regular-modules-exclude-cluster-tilting-for-products-of-two-wild-trees.md#the-reflection-convention).
The first two steps are monic because the chosen leaf spaces
are exactly the intersections. The new module has W mapping
to the quotients W/B_i and W/C_j and then to W/(B_i+C_j).
Identify the dual of the last quotient with L by the
alternating pairing on W applied to

    D_i⁻¹ P^j (z,Az),                    z∈L.                   (5)

This is the annihilator by the two self-annihilator
identities above.

Reflect now at the horizontal center. For a fixed column j
the maps from W/C_j are jointly monic because the spaces
in (5) span its dual by invertibility of D° and property 1.
At the central pair the map from W to the sum of W/B_i is
monic. Indeed the annihilators D_i⁻¹U span W by invertibility
of D° and surjectivity of U onto each E coordinate. The
latter follows at once from the formula for A, whose rows
each have a nonzero off-diagonal entry. For the remaining
vertical reflection, at each row the required monicity
follows in the same way from the span of P^jL in U.

To check the last central map, the dual of its cokernel
consists of arrays z_{ij}∈L for which the elements of (5)
sum to zero in each row and in each column. Indeed this
cokernel is the sum of the leaf-pair quotients modulo the
images of all row and column quotients. Put

    m_{lj}=∑_i d_{il}⁻¹ z_{ij}.

The row and column equations become

    ∑_j P^j m_{lj}=0        (each l),
    π_{l−j}(m_{lj})=0       (each l,j).                         (6)

For the row equations first cancel D_i⁻¹ and keep the first
coordinate, which suffices since A commutes with P. Then
apply the invertible change in i. In the second equation
use that at each coordinate the elements of (5) lie on a
single line for fixed j. Here π_l evaluates the coefficients
in the basis u,v.

For fixed l write m_{l,l−q} in this basis as c_q(−v_q,u_q).
The first equation in (6) evaluated at coordinate l+p is
exactly (2). Hence the solutions, identifying L with L*
by an alternating form with the appropriate sign, are

    m_{l,l−q} ↔ (a_l+b_l x_q) π_q

for arbitrary a_l,b_l. Undoing the change in i identifies
the solutions with W*, via the maps

    z_{ij} ↔ [ z ↦ f(D′_i P^j(z,Az)) ],               f∈W*.

In particular the last central cokernel has dimension 2r.
The last central map has source dimension r²−2r and target
dimension r², by the preceding steps. Thus it is monic.
The displayed dual description identifies the new composite
maps with (3) for D′. The new intermediate spaces each
have dimension r, and the composites span the corresponding
B′_i,C_j as before. Hence all spaces and maps are recovered,
proving (4).


## Two inequalities on subspaces

In a row B_i use the identification with k^G given by U
and D_i. For every subspace T of k^G we have

    ∑_j dim(T∩P^j L) ≤ 2 dim T.                               (7)

Indeed the left side minus the right is supermodular on
subspaces. For a fixed H the dimensions of intersections
with H are supermodular by comparing the two intersections
and their sum with the intersection of H with the sum.
The dimension term is modular. Hence maximizers are
closed under sums and intersections and the largest is
invariant under P. For P-invariant T all intersection
dimensions are equal. If they are two, then T is the
whole space by property 2. If they are one, T has
codimension at most r/2 by the same property. This proves
(7).

In a column C_j use the first coordinate identification
with k^G. The spaces in (3) become

    H_i = { (d_{il} π_{l−j}(z))_l : z∈L }.

For a nonempty open set of matrices D we claim that
simultaneously in all columns,

    ∑_i dim(T∩H_i) < 2 dim T                                (8)

for every nonzero proper subspace T⊂k^G. The property is
open where the planes have dimension two, by the closed
incidence conditions on Grassmannians and properness of
the projections. There are only finitely many dimensions
and intersection dimension lists. Thus we may treat one
column at a time and omit j, denoting the corresponding
nonzero forms by π_l.

Order the coordinate indices cyclically so that neighboring
forms are not proportional. This is possible since each
class has size at most two. For instance list a representative
of each repeated class, then their partners in the same order,
then all singleton classes, inserting a singleton between
the first two entries if there is just one repeated class.
Use positions l in this order also as row labels. Start
with row i of D supported on i,i+1 with both entries one,
and perturb each other entry to t d⁎_{il} with the d⁎
independent indeterminates. Then H_i specializes to the
coordinate plane spanned by e_i,e_{i+1}.

For the coordinate planes, the weak inequality holds
for every T, with equality only for coordinate subspaces.
Indeed project T isomorphically to a coordinate set S
of size dim T. Each intersection dimension is bounded by
the number of the plane's two indices in S. If the sum
is maximal then every bound is attained. For l∈S the
unique lift of e_l belongs to both planes containing
that coordinate, so is e_l itself.

Suppose (8) fails over the algebraic closure of the
generic parameter field. Take a valuation above the
t-adic one in a finite extension of k(d⁎)((t)) containing
the data and specialize T on the Grassmannian. This
is possible by properness, since a geometric solution
to the incidence conditions also exists after extending
the base to an algebraic closure of k(d⁎)((t)). The
special T is a coordinate subspace on some S by the
preceding paragraph and upper semicontinuity. Moreover
no intersection dimension has changed, since the sum
is maximal already. Write the generic T as the graph
of a matrix F from S to its complement, with entries
in the maximal ideal of the valuation ring.

Choose l∈S and m∉S that are not neighbors. Otherwise
each part would have size at most two, contradicting r≥5.
For each of the two rows i whose coordinate pair contains
l, denote the other index by n. There is a vector of
T∩H_i with coordinate l equal to 1 and reducing to e_l.
When n∈S take its coordinate at n to be zero. These
choices follow by specializing the intersections, which
retain their dimensions, or directly by row reduction
on the plane at its two coordinate positions. Its parameter
in L therefore reduces to z_i with

    π_l(z_i)=1,       π_n(z_i)=0.

All its other S-coordinates besides l belong to the
ideal generated by t. The graph equation in position m
now implies, writing 𝔪 for the maximal ideal,

    F_{ml} ≡ t d⁎_{im} π_m(z_i)                  modulo t𝔪.

For the two different i this is impossible by independence
of the parameters. At least one π_m(z_i) is nonzero since
π_m cannot be proportional to both neighbors' forms by the
multiplicity bound. This proves (8).

## Periodicity and subobjects

The map D↦D′ of (4) is birational, being a composition
of entrywise inversion and inverse transpose. Take a
nonempty open set of definition on which all the
invertibilities and nonzero entries used above hold,
as well as (8), defined over a sufficiently large finite
field. There is a periodic point of this birational map
whose entire orbit stays in that open set. Indeed apply
the Frobenius intersection theorem of
[Varshavsky, arXiv:1405.6381v3](https://arxiv.org/abs/1405.6381v3)
(arxiv-source.tex lines 254–270) with the open set as
X⁰ and the two projections on the graph, restricted to
that open on both sides. Both projections are dominant
and the restricted graph and X⁰ are irreducible of
finite type. The theorem gives D with D′ a sufficiently
high Frobenius power of D. The map and open set being
defined over the finite field, the subsequent steps are
the corresponding Frobenius conjugates and return to D.
For another use of this method in the repository see the
[finite-field periodic lift argument](../../gorenstein-symmetry-counterexample/notes/2026-12-16-193021-independent-pencil-ranks-force-periodic-lifts-over-finite-fields.md#1-an-elementary-bounded-dynamical-system).

Consequently Y(D) is periodic. All our data and the orbit
are defined over some finite extension of the prime field.
We can work over the compositum with the original field.
The inequalities (7) and (8) persist: the first proof works
after extension, and (8) is exclusion of geometric points
on a finite list of projective incidence varieties.

For a subobject Z as in (1), the leaf-pair spaces inject
into the intersections in (7) and (8), with the subspaces
there taken from the corresponding row or column of Z.
This gives

    d ≤ 2b,                 d ≤ 2c.

As b+c=d, both must be equalities. By (8), c=0 or c=r.
Thus Z is zero or the whole object, the latter since
d=2r and in each column the sum of r numbers at most
two is then 2r. In particular the required constant
leaf-pair dimension condition holds. This completes the
proof subject to constructing A,x.


## Construction of the even sequences

We work with a formal parameter z. All entries will be
rational functions of z, to be specialized in the algebraic
closure of the prime field avoiding finitely many zeros
and poles. A limit refers to the constant term when the
function is regular at zero. Write m=⌊r/2⌋. Even sequences
are specified by positions 0,…,m.

### Odd characteristic

Take

    u₁=1,       u_l=z^l        (2≤l≤m),

and choose u₀ to make the sum of all entries zero, so it
has limit −2. Put x_l=(Su)_l/u_l and B=S−X. The kernel of
B is exactly the span of u. In fact for any solution w
the expression u_l w_{l+1}−w_l u_{l+1} is constant by
the order two recurrence. Summing successive differences
of w_l/u_l shows that this constant times

    ∑_{l∈G} 1/(u_l u_{l+1})

vanishes. The sum is nonzero: the largest pole comes from
the one edge joining the two positions of distance m
from zero for r odd, or the two edges at the unique
opposite position for r even. For even r their coefficients
add and we are in odd characteristic.

Choose the even solution v of Bv=1 with v₀=0. It exists
since B is symmetric and the sum of u is zero. Uniqueness
after fixing the value at zero gives evenness. Put
R_l=v_l/u_l. Taking

    w_l=u_l v_{l+1}−v_l u_{l+1}

we have

    w_l−w_{l−1}=u_l,          w₀=u₀/2.

In particular R₁=1/2. For 2≤l≤m,

    R_l−R_{l−1}=w_{l−1}/(u_{l−1}u_l),
    w_{l−1}=−∑_{j=l}^m u_j         (r odd),

where for r even the last term of this sum has weight
one half. Thus R₂ has limit −1/2 and the R_l for l≥3
have strictly increasing pole orders, namely l−1.
This proves that the projective values at 0,…,m are
distinct. Also v_l tends to zero at l≥2, so the sum
of v has limit 1. Choose

    A=S−J/(∑_l v_l).

Then (A−X)u=(A−X)v=0 and its kernel is exactly their
span, since the change to B has rank one. The sequence
x is nonconstant, for example x₂ has a pole while x₀
does not.

### Characteristic two, r odd

Take u₀=0 and the same u₁,…,u_m as before. Set

    v₀=∑_{j=1}^m u_j,       v₁=0,       x₀=1/v₀,

and x_l=(Su)_l/u_l at nonzero l. Again Bu=0 for
B=S−X since the two terms of (Su)₀ cancel. Determine
v₂,…,v_m by Bv=1 at positions 1,…,m−1 and extend by
evenness. This is a solution everywhere: at zero use
the formula for x₀, and the recurrence for w_l above
gives w_{m−1}=u_m, while w_m=0 by evenness. These are
exactly the needed last equation, since u_m≠0.

For a homogeneous solution h of Bh=0, the constant
u_l h_{l+1}−h_l u_{l+1} is h₀. Summing the differences
of h_l/u_l from 1 to r−1 gives

    h_{r−1}−h₁ = h₀/u_m²,

since all other edge terms cancel in pairs. But the
equation at zero gives the left side equal to x₀h₀.
Since x₀ is regular at z=0 and 1/u_m² is not, we get
h₀=0. Constancy now shows that h is a multiple of u.
The sum of v is v₀, so the same choice A=S−J/(∑_l v_l)
again gives the required two-dimensional kernel.

Here the projective value at zero is infinite and R₁=0.
The formula for the differences of R_l from l=2 onward
is the same as for odd r above. Thus R₂ tends to 1, and
from l=3 on the poles have strictly increasing orders l−1.
The projective values have the required multiplicity, x
is again nonconstant, and v_l tends to zero for l≥2.

### The remaining checks in these two cases

Write e_l for coordinate vectors. The limits u⁰,v⁰ just
computed are

    e₁+e_{−1}−2e₀,       (e₁+e_{−1})/2      in odd characteristic,
    e₁+e_{−1},             e₀                 in characteristic two.

The spans of the translates together fill k^G, since their
span contains e₀. Every nonzero linear combination has
translates spanning a subspace of codimension at most two:
the support lies in three consecutive positions, so after
a shift its representing polynomial modulo t^r−1 has degree
at most two. Its translates generate the ideal of that
polynomial, of codimension the degree of its gcd with t^r−1.
These are open conditions on the pair u,v. For the second
use the closed rank-drop incidence with a projective line
of coefficients and project to the space of pairs. This
proves property 2 also for the generic sequences.

For (2) normalize column q of its coefficient matrix by
dividing by u_q or v_q as convenient. In the limit the
columns q=1,−1 give e_{−1},e₁ since the normalized
sequences are shifts of v−R₁u. Columns 3≤q≤r−3 give
up to sign the corresponding shifts of u⁰, centered
at positions −q, because R_q has a pole. These r−5
columns are supported in positions 2,…,r−2 and are
independent by their successive initial positions.
Finally column 2 gives the shift by −2 of the sequence

    e₁+e_{−1}−e₀,

using v⁰−(lim R₂)u⁰. It is independent of the preceding
columns. Indeed pair against the sequence zero at
0,1,r−1 and equal to r−2−p at positions 2≤p≤r−2.
This kills all preceding columns by the second difference
identity for u⁰ and takes value 1 on the new column.
This also works at r=5, when there are no columns of
the middle group. The lower bound r−2 on rank is now
proved, and 1,x supply the opposite bound.


### Characteristic two, r even

Here r=2m with m≥3. Use A=S. Choose integers

    g₁=0,      g_l=2^l        (2≤l≤m−1),        D₀>2g_{m−1}.

Take the even sequence

    u₀=u_m=z^{D₀},      u_l=z^{g_l}       (1≤l≤m−1),

and again x_l=(Su)_l/u_l. It is nonconstant, since
x₀=0 and x₁≠0. Write g=g_{m−1}. Choose R₁=0 and define
the other ratios by

    R_{l+1}−R_l = z^g/(u_l u_{l+1}).

This is consistent around the cycle as the reciprocal
edge products occur in pairs and the characteristic
is two. The resulting sequence is even: the recurrence
is invariant under index reversal in characteristic two
and the value at zero determines the sequence. Take
v_l=R_l u_l. The constant value of the determinant
u_l v_{l+1}−v_l u_{l+1} implies (S−X)v=0. Since S−X
has a recurrence of order two the kernel has dimension
exactly two.

For 2≤l≤m−1 the z-adic orders of R_l are

    g−g_{l−1}−g_l,

since the last increment has strictly lowest order.
They are distinct, positive up to m−2, and at m−1
equal to −g_{m−2}, possibly zero for m=3. The orders
of R₀ and R_m are g−D₀ and −D₀ respectively, strictly
smaller. Together with R₁=0 this proves the required
multiplicity assertion.

The limits are now u⁰=e₁+e_{−1}, v⁰=e_m. Indeed v₀
has order g, v_m has limit one, and v_l for 2≤l≤m−1
has positive order g−g_{l−1}. Translates together
span k^G. For checking the codimension bound, represent
a combination by the polynomial

    a(t+t⁻¹) + b t^m                  modulo t^{2m}−1.

If a=0 the nonzero combination is a unit. Otherwise the
ideal it generates contains, by squaring and multiplying
by t², a nonzero polynomial of degree four, since t^{2m}=1
and we are in characteristic two. Thus the codimension
is at most four and openness proves property 2 for m≥4.

When m=3 work directly with the generic u,v. Write
h=z^g, b₀=z^{D₀}. Their polynomials are

    U=b₀(1+t³)+t+t⁻¹+h(t²+t⁻²),
    V=h+h(t²+t⁻²)+(1+b₀)t³.

At 1 the values are 0 and h+1+b₀, and at either primitive
cube root the values are 1+h and 1+b₀. A nonzero combination
vanishing at the primitive roots is thus a multiple of
(1+b₀)U+(1+h)V. Its derivative at either such root t is
(1+b₀)(b₀+h)t², nonzero. Hence every nonzero combination
has gcd of degree at most two with t⁶−1=(t³−1)². This
proves property 2 in this case as well.

For (2) the limiting normalized columns at
q=±1,…,±(m−2) are shifts of e_m and give exactly the
coordinate vectors at positions 2,…,r−2 except m.
Column zero, by its ratio of negative order, gives
e₁+e_{−1}. At q=m−1 for m≥4 the normalized column
gives e_m+e_{m+2}, so contributes one further rank.
For m=3, R_{m−1} has limit one and the corresponding
column instead gives e₁+e_{−1}+e_m, also sufficient.
This proves the rank r−2 in the remaining case.

All assertions used in the construction are nonempty
open conditions on specialization of the rational
functions of z. This completes the construction.
