# Periodic regular modules exclude cluster tilting for products of two wild trees

Date: 2027-01-01T05:23:29+09:00
Agent: Codex /root/iyama, constructing subagent
Status: proved/agent. No independent audit or owner check.

## Theorem

Take r=36 and d=r−1=35. Let Q be a star with r leaves,
all arrows pointing to the center. Let Q′ have a central
vertex, d middle vertices and d outer vertices, with arrows

    center → middle j ← outer j                 (1≤j≤d).

Thus Q′ is a star with each edge subdivided once. Over
**any field k**, the 2-representation infinite algebra

    Λ=kQ ⊗ₖ kQ′

admits **no 2-cluster tilting subcategory** in mod Λ.
Both factors are wild hereditary tree algebras. The method
also gives this assertion with r=s² for every even s≥6
with s≡2 modulo 4, and with d=r−1 as before.

We use two facts specific to these products, proved below.
Let Φ be the inverse 2-shifted Serre functor. An object
is periodic here if ΦᵏX≅X for some k>0.

* There is a nonzero periodic 2-regular module.
* Every nonzero 2-regular module fixed by Φ has a
  nonzero self-extension in degree one.

The construction first makes a periodic square of
representations of two multiple-arrow Kronecker quivers.
Then two explicit changes of quiver give periodic modules
on the desired trees. They work even in characteristics
dividing the number of arrows or the number of branches.
The Euler form calculation excludes rigidity independently
of the construction.

## Why these facts give the conclusion

Use finite left modules. Write H=kQ and K=kQ′. The
[formula for independent twists](2027-01-01-050319-a-polynomial-factor-excludes-cluster-tilting-in-tensor-products.md)
gives the commuting functors F,G acting by the inverse
1-shifted Serre functor on the two respective factors,
with Φ=FG. In particular every 2-regular module remains
a module under all independent integer powers of F,G,
and restricts to regular modules on the two factors.

Suppose C is 2-cluster tilting. By the
[coherence note](2027-01-01-025245-representation-dimension-from-one-sided-graded-coherence.md)
the regular part Cᵣ is closed under Φ and Φ⁻¹, and
the other indecomposables in C are the preprojectives
and preinjectives. For any regular module X a right
C-approximation projects to a right Cᵣ-approximation,
since maps from regulars to preprojectives and from
preinjectives to regulars vanish. For nonzero X the
projected map is nonzero. Indeed for every m≥0 there
are nonzero maps ΦᵐΛ→X since Φ^(−m)X is a nonzero
module. For m large these cannot factor through the
fixed finite preprojective part of the approximation.

Take a minimal such Cᵣ-approximation R→X with X periodic
and nonzero. Applying a period of X preserves the
approximation and minimality, as Φ is an equivalence
on regulars and preserves Cᵣ. Uniqueness up to isomorphism
makes R periodic. Sum all its translates over one
period. This is a nonzero module fixed by Φ and is rigid
since all terms belong to C, contradicting the second fact.

## The reflection convention

For a bipartite quiver with arrows from sources to sinks,
one positive reflection replaces each source space by
the cokernel of its map into the sum of its neighboring
sink spaces, one copy for each incident arrow. The new
arrows from the old sinks are the inclusion-projection
maps. We use this on representations for which those
source maps into sums are monic.

Two successive such reflections, assuming monicity
at both steps, compute the inverse 1-shifted Serre
functor, functorially. Here is a verification that also
applies when the spaces carry a second commuting action.
For a representation X use the injective resolution

    0 → X → ⊕_v I_v ⊗ X_v → ⊕_{a:i→j} I_i ⊗ X_j → 0,

with I_v the vertex injective. Its differential on an
arrow a is the difference between using the arrow of X
and using the corresponding map I_j→I_i. Exactness is
checked at vertices. Apply inverse Nakayama to the two
injective terms, replacing each I_v by its projective
P_v, and shift by [1]. At a source i the resulting map
is X_i→⊕_{a:i→j}X_j. At a sink j first quotient by the
images of the copies of X_i from incoming arrows. This
leaves precisely the map from X_j to the sum of the new
neighbor spaces, up to a common sign. The two monicity
conditions and the induced arrows prove the formula.
Conversely if the full twist is a module then both
monicity conditions hold, by checking the same complex
at sources first and then at sinks.

One may interleave individual reflections in two
coordinates. Indeed use the cone of the source map
for each single reflection, on complexes as well as on
modules. Two steps give the same two-term complex as
the inverse shifted Serre functor by the vertex
description, without imposing monicity. At an old sink
the second cone uses the old sink space together with
the old source spaces in degree −1, exactly as in the
injective calculation. The cones in different coordinates
commute by totalization of the resulting double complexes,
with the usual interchange sign. At monic steps the
ordinary cokernel represents the cone. This justifies
computing one reflection in each coordinate, then
repeating.


## A periodic square

Let J be the quiver 0→1 with s arrows. In this paragraph
we use a finite extension of k if necessary. Choose an
s-by-s matrix (q_{ij}) of roots of unity, of rank s−1,
with all row and column sums zero.

In positive characteristic take a generic matrix with
zero row and column sums over the algebraic closure of
the prime field. This is an affine space parametrized
by the leading (s−1)-square. Nonzero entries and
invertibility of that square are simultaneously possible
since each condition is a nonempty open. All entries
then lie in a finite field. In characteristic zero take
s=2h with h odd and at least 3. Use the circulant matrix
with first row the coefficients of

    2(1+z+…+z^{h−2}+zʰ) − (1+z+…+z^{2h−1}).

Its entries are signs. At a nontrivial s-th root z with
zʰ=1 the first parenthesis is 1−z⁻¹. At one with zʰ=−1
it is (z+z⁻¹)/(1−z), nonzero since h is odd. This gives
rank s−1 and the required sums.

On a nonzero finite-dimensional space E choose invertible
maps D_i,A_j with

    D_i A_j = q_{ij} A_j D_i.

Indeed if L is a common multiple of the orders of the
entries, index a basis by (ℤ/L)^s, take D_i to shift by
the i-th standard vector and A_j to have diagonal values
∏_i q_{ij}^{−x_i} at x. Use primes for individual inverses
D′_i and A′_j. Define

    W = coker(E → E^s),                x ↦ (D′_i x)_i,

and write B_i:E→W for the coordinate projections into
this quotient. There are maps C_j:W→E with

    C_j B_i = D_i A_j.

Indeed ∑_i D_i A_j D′_i=0. Moreover

    0 → W → E^s → E → 0,          w ↦ (C_j w)_j,
                                  (y_j) ↦ ∑_j A′_j y_j          (1)

is exact. Before factoring through W the block matrix
has blocks D_i A_j=q_{ij}A_j D_i in row j, column i.
Its rank is (s−1) dim E by invertible row and column
factors. The displayed maps compose to zero by the
row sums of (q_{ij}).

We now have a representation of J×J, with commutative
squares, of the form

    E   →   W                horizontal arrows B_i above,
    ↓       ↓                D_i below,
    E   →   E                vertical arrows A_j and C_j.

After one positive reflection in each coordinate the
representation is the same construction with D,A
replaced by D′,A′. This proves periodicity since the
inverse pairs have the same commutation scalars.

Here are the details. Reflect horizontally first. Write

    U = coker(E → W^s),       x ↦ (B_i x)_i,
    W′ = coker(E → E^s),      x ↦ (D_i x)_i,

with coordinate maps H_i:W→U and B′_i:E→W′. Both maps
being quotiented out are monic, the first since C_j B_i
is invertible. The new vertical maps are C_j and
L_j:U→W′, where L_j H_i=B′_i C_j. Reflecting vertically
on the left gives precisely the A′_j by (1).
On the right we claim that the needed sequence is

    0 → U → (W′)^s → E → 0,       u ↦ (L_j u)_j,
                                  (w_j) ↦ ∑_j C′_j w_j,

where C′_j B′_i = D′_i A′_j as in the inverse construction.
The composite is zero on each H_i by (1), and the last
map is onto. To check injectivity, write a representative
of a kernel element as (x_i)∈W^s. Then C_j x_i=D_i y_j
for some y_j∈E. By (1),

    0 = ∑_j A′_j D_i y_j = D_i ∑_j q_{ij} A′_j y_j.

The rank and row sums force A′_j y_j=v independent of j.
Thus C_j x_i=D_i A_j v=C_j B_i v, so x_i=B_i v by (1).
This is zero in U, proving injectivity. Dimensions now give
exactness. The resulting lower horizontal arrows are
D′_i by C′_j B′_i=D′_i A′_j. This proves the claimed
reflection rule.

Thus two reflections in each coordinate recover the
initial nonzero module. At these stages every required
source map is monic. By the reflection formula this
gives a module fixed by Φ, and in particular regular.


## Changing the quivers

We give two operations on representations. They are
exact, being direct sums at each vertex, and can be
used in one coordinate of a product. Under one full
inverse shifted Serre twist in that coordinate, the
output is obtained by applying the same operation to the
twisted input with changed scalar parameters. We choose
the scalars periodic under these changes. No semisimplicity
assumption on a group algebra is needed.

### From s arrows to r leaves

Given X→Y with arrows a_j, write a:X→Y^s for the
stacked map. For each of the r=s² leaves choose an
invertible s-by-s matrix P_i with the P_i⁻¹ forming
a basis of the matrix algebra. Use X at each leaf, Y^s
at the center and P_i a on the arrow from leaf i.

Suppose the original representation admits the two
monic reflection steps. Write Z=coker a, and b_j:Y→Z
for the coordinate maps, so the stack b:Y→Z^s is
monic. Put V=coker b with coordinate maps d_j:Z→V.
After the two reflections the star has Z at each leaf,
V^s at the center, and arrows P′_i times the stack
of the d_j, where

    tr(P_h⁻¹ P′_i)=δ_{hi}.                                    (2)

Indeed after reflecting the leaves one identifies their
quotients with Z using P_i⁻¹. The next map from Y^s
to Z^r has h-th component

    (y_l) ↦ ∑_{j,l} (P_h⁻¹)_{jl} b_j y_l.

Using the inverse of the coefficient matrix with rows
h and columns (j,l) turns this into the sum of s copies
of the monomorphism b. Its cokernel is V^s. Reading off
the induced arrows gives (2), since entry (l,j) of P′_i
is entry ((j,l),i) of the inverse coefficient matrix.

Use indices in ℤ/s and take P_{h,t} to send the basis
vector e_l to u_{tl} e_{l+h}, with h,t∈ℤ/s.
If U=(u_{tl}), the entries must be nonzero and the
entrywise reciprocal matrix U^{∘−1} must be invertible.
The supports of different shifts are disjoint, and for
each shift (2) gives the replacement

    U ↦ ((U^{∘−1})⁻¹)ᵗ.                                       (3)

### From the star to the subdivided star

Distinguish one leaf of Q, numbered 0. Write the maps
of a representation of Q as a_i:X_i→Y, 0≤i≤d.
Choose an invertible d-by-d matrix M=(m_{ji}) with
every entry of M⁻¹ nonzero. On Q′ put

* ⊕_{i=1}^d X_i at the central source,
* X₀ at each outer source,
* Y at each middle sink.

Use a₀ at each outer arrow and the rows (m_{ji}a_i)_i
at the central arrows. Under two positive reflections
the parameter changes by

    M ↦ (M⁻¹)^{∘−1,ᵗ},                                        (4)

where the right side denotes entrywise inversion followed
by transpose.

Indeed the first reflections use X₀→Y and the direct
sum of the other a_i followed by the matrix M on the
target copies of Y. Write Z_i=coker a_i with map b_i:Y→Z_i.
The central quotient is ⊕_{i=1}^d Z_i, the other quotients
are Z₀. At middle j the next map out of Y has components
b₀ and (M⁻¹)_{ij} b_i for i≥1. Scaling the corresponding
targets by reciprocal coefficients gives the original
second reflection map from Y to ⊕_{i=0}^d Z_i. Thus
monicity is preserved and the resulting arrows have
exactly the coefficients in (4).

### Periodic parameter choices

In (3) take U equal to the all-ones matrix plus x times
the identity. In (4) take the analogous M, with separate
parameter y. Overall scaling of the matrices gives
isomorphic representations by changes of bases at vertices.
Using

    (z I+J)⁻¹ = z⁻¹(I−J/(z+l))

for the all-ones matrix J of size l gives the changes

    x ↦ x/(1+x)−s,         y ↦ −(y+d)/(y+d−1).

They are fractional linear transformations of determinant
one. In positive characteristic each has finite order
over the prime field. Choose parameters in a finite
extension avoiding the finite union of the orbits of
all forbidden values, namely poles, zeros of the required
entries or determinants, and the point at infinity.
In characteristic zero use a fixed point in each case,
a root of z²+l z+l=0 with l=s or l=d respectively.
These avoid the forbidden values by the displayed inverse
formula and the fixed point equations.

Apply the first operation to both coordinates of the
periodic square, then the second operation to the second
coordinate. The formulas commute with all maps on the
other coordinate. The result is nonzero and periodic
under Φ by taking a common multiple of the parameter
periods. It is a module, so periodicity makes it regular:
for any integer power use a positive and a negative
representative modulo the period, and use preservation
of D^{≤0} and D^{≥0}, respectively. Restrict scalars
from the finite extension used in the construction.
The derived bimodule tensors commute with this restriction
by base change, so periodicity and nonvanishing persist
over k.


## Excluding rigidity in the fixed subspace

We work over the real numbers on dimension vectors.
In a bipartite quiver write the coordinates as source
and sink vectors. Let B have entry B_{ji} the number
of arrows from source i to sink j. The double reflection
on classes is

    (x,y) ↦ (Bᵗy−x, B(Bᵗy−x)−y).

For Q take the source vector p with every entry 1 and
the sink vector q with its single entry s. For Q′ take

    p′=(d,1,…,1),             q′=(s,…,s)

in center and outer order for the sources, middle order
for the sinks. In each case Bp=sq and Bᵗq=sp, with primes
for Q′. Thus on the two distinguished planes the
transformation in these ordered bases is

    T = [ −1    s   ]
        [ −s   r−1 ],

with distinct positive reciprocal eigenvalues λ>1 and
λ⁻¹. For Q the complement is the source space of sum
zero with action −1. For Q′ the complement consists of
the source line with vector w=(1,−1,…,−1) and action
−1, and pairs of sum-zero vectors on the outer and
middle vertices, with action

    [ −1   1 ]
    [ −1   0 ]

on each copy. This latter matrix has order three and
no eigenvalue −1.

Let Y be a nonzero 2-regular module fixed by Φ. Its
dimension vector is fixed by the tensor product of the
two transformations. Consequently it has the form

    a p⊗p′ + b p⊗q′ + c q⊗p′ + a q⊗q′ + u⊗w,                 (5)

where u is a vector on the r leaves of sum zero, and

    b+c=s a.

Indeed the only contributions are the fixed space on
the two planes, obtained by solving T M Tᵗ=M, and
the product of the two −1 eigenspaces. The coefficients
a,b,c are nonnegative by projection onto the positive
vectors on their respective coordinates. Also a>0,
since otherwise a=b=c=0 and u⊗w cannot be nonnegative
unless it vanishes.

The same holds after every independent horizontal twist
FᵐY, which is again a module fixed by Φ. We can and do
choose m so that in (5)

    2 ≤ t=s c/a ≤ r−2.

In fact the sequence a_m of first coefficients under
horizontal twisting satisfies

    a_{m+1}=s c_m−a_m,       a_{m+2}=(r−2)a_{m+1}−a_m.

It has the form A λᵐ+B λ^(−m) with both coefficients
positive. Positivity on the whole of ℤ gives nonnegative
coefficients, and neither can vanish because a_m takes
values in a fixed discrete subgroup of the rationals by
(5). Thus 1+a_{m+1}/a_m increases from a limit less than
2 to one greater than 2. At its first crossing of 2
the value is at most r−2 by the recurrence: the change
of t is t↦((r−1)t−r)/(t−1), sending 2 to r−2. In particular

    bc/a² = t(r−t)/r ≥ 2−4/r.                                 (6)

An arrow from a one-arrow source in a regular
representation of a hereditary quiver is monic. A
kernel there would give an injective simple summand.
Apply this both horizontally and vertically to the
coordinates (leaf i, outer j) of (5). Their dimensions
are a−u_i, and the two targets have dimensions cs and
bs. Hence

    0 ≤ a−u_i ≤ min(cs,bs) ≤ r a/2.

Using ∑ u_i=0 gives

    ∑ u_i² ≤ r (r/2−1) a²,

by summing the inequality (a−u_i)²≤(ra/2)(a−u_i).

Finally the Euler form is the tensor product of the
two hereditary Euler forms. On the two distinguished
planes these are respectively r and rd times the Euler
form of J. This follows from the vector norms and the
two equations with B above. The complementary spaces
are Euler-orthogonal to these planes in both orders.
Consequently

    χ(Y,Y) = r²d (2a²−2bc) + r ∑ u_i²
           ≤ r²a² [ −2d(1−4/r) + r/2−1 ] < 0

by (6), since d=r−1 and r≥36. Here the first equality
uses the self-pairing of the matrix with rows (a,b)
and (c,a) for J×J. The Euler pairing is unchanged by
the independent twist we used. Global dimension two
now forces Ext¹(Y,Y)≠0. This proves the second fact and
finishes the theorem.
