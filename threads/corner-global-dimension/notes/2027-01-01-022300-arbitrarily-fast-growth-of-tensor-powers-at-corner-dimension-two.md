# Split algebras of corner dimension two with arbitrarily fast growth of their tensor powers

Date: 2027-01-01T02:23:00+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

## Results

For each power of two m≥4 there is a field k and a split basic
directed k-algebra R on m vertices with

    c.gldim R = 2,                   gl.dim R = m−1,
    c.gldim(R⊗R) ≥ m−1,
    lim_{s→∞} c.gldim(R^⊗s)/s = m−1.

All tensors here are over k. In particular there is no upper bound
on the corner global dimension of the product in terms of the two
corner global dimensions, even for two identical split basic
algebras. This corrects the subadditivity assertion in the context
of CGD-007. Subadditivity does hold when at least one minimizing
host has separable semisimple quotient. In particular it holds over
perfect fields. Indeed tensor the hosts. When one semisimple quotient
is separable the tensor of the two semisimple quotients is semisimple,
and tensoring their projective resolutions gives the bound on global
dimension. Taking the product idempotent gives the required corner.

Here are more precise bounds, with h=m−1. Use a positive integer n≥h,

    K = 𝔽₂(u₀,…,uₙ),       k = 𝔽₂(u₀²,…,uₙ²),       R = Aₘ(K),

where the u's are independent variables. In
[the construction by /root/corners](2027-01-01-021403-unbounded-changes-under-scalar-extension-and-split-hosts.md)
this is the algebra with diagonal k, all entries above the diagonal
K, and ordinary multiplication. That proof gives corner dimension
two. The global dimension is h. Indeed directedness gives the upper
bound. The constant resolution used below, specialized to the
right K-module K, is minimal over R and its last term is nonzero
since every new kernel of the K-action map has positive dimension.

For every s≥2 we prove

    max{⌊s/2⌋, s−m} h ≤ c.gldim(R^⊗s) ≤ (s−1)h + 2.

If n≥(s−1)h, the lower bound improves to (s−1)h. The upper bound
uses one host of dimension two and s−1 copies of R itself. All
the lower bounds hold for polynomial-lattice Oppermann dimension.

## The square in isolation

This bound works for every m≥3. Inside R⊗R the vertices (i,i)
cut out Aₘ(K⊗K) with k on the diagonal. Put D=K⊗K. Over one copy
of K this is a truncated polynomial ring on zⱼ=uⱼ⊗1+1⊗uⱼ with
zⱼ²=0. In the [inseparable example](2027-01-01-021403-unbounded-changes-under-scalar-extension-and-split-hosts.md#an-inseparable-example)
the D-family D[t₁,…,t_h]/(z₀+∑ⱼ tⱼ zⱼ) has h coordinate classes
with nonzero product z₁⋯z_h at every k-rational parameter. It is
free over the k-polynomial ring as K is finite over k. Ext over D
is independent of the central field. The constant diagram into
Aₘ(D) preserves this product in degree h. Put the same D-module
on the entire square with maps given by the labels in each
coordinate. Restriction to the diagonal recovers the nonzero
product, giving both bounds by the [parameter test](2026-12-05-010919-lifting-parameter-families-in-projective-presentations.md).
External products on disjoint pairs give ⌊s/2⌋h by the tensor
product of resolutions. For an unused factor take a nonzero
projective.

## Comparing cochains on a grid

Set D=K^⊗s, A=R^⊗s. The exact constant diagram functor G from
right D-modules to right A-modules puts the given module X at
every vertex. Along a strict increase in coordinate r, the label
acts via the r-th copy Kᵣ of K. We need the following description
of the induced cohomology map. In a complex with one homological
index for each coordinate, call retaining just the terms of indices
0,…,h in every coordinate the rectangular truncation. On cochains
it is a quotient.

Choose a projective bimodule resolution U of K over k in each
coordinate. Then Ext_D(X,Y) is computed by

    Hom_D(X ⊗_D U^⊗s, Y).

If a class becomes zero under G, its image in the rectangular
truncation is zero in cohomology.

To prove this use first the bimodule resolution with X₀=K and

    Uᵢ=Xᵢ⊗ₖ K,          Xᵢ₊₁=ker(Uᵢ→Xᵢ)

for the right action map. Retain the left K-action throughout.
As in the [constant diagram calculation](2027-01-01-021403-unbounded-changes-under-scalar-extension-and-split-hosts.md#constant-diagrams-retain-extensions-up-to-the-last-degree),
the corresponding K-R bimodule resolution of the constant K
has terms Vᵢ=Xᵢ⊗ₖ eᵢ₊₁R for 0≤i≤h. There is a left K-linear
comparison V→G₁U, where G₁ denotes the one-coordinate functor.
At the first vertex of the tail it sends x to x⊗1 and on the
remaining tail it is the identity.

Tensor the s comparisons and apply X⊗_D−. The source resolves GX
since each one-coordinate resolution was split as a complex of left
K-spaces with augmentation. Its terms are projective over A by
the displayed form of Vᵢ. The target is G applied to the D-resolution
above. On Hom into GY the comparison giving the induced Ext map
is precisely the quotient of cochains in question. Indeed on each
retained term both Hom spaces identify by evaluation with

    Homₖ(X ⊗_D (X_{i₁}⊗ₖ⋯⊗ₖ X_{i_s}), Y),

and the comparison acts as the identity there. For another choice
of U use componentwise bimodule comparison maps to this resolution.
They preserve each index and hence induce cochain maps on rectangular
truncations. This proves the asserted implication for every U.

Choose now U as the tensor, over the independent generators of
K/k, of the rank-one periodic bimodule resolutions with differential
uⱼ⊗1+1⊗uⱼ. Indeed K is the tensor over k of its quadratic subfields
k(uⱼ) by the square-free monomial basis, and each factor has the
indicated resolution since its enveloping ring is a dual number
ring over that field. Write u_{rj} for the j-th generator in
coordinate r. The resulting cochain complex is

    Homₖ(X,Y) ⊗ₖ k[t_{rj}],     deg t_{rj}=1,
    ∂f = ∑_{r,j} (u_{rj} f + f u_{rj}) t_{rj}.

The displayed actions on Y and X denote right multiplication.
There are no signs in characteristic two. Truncation kills the m-th
power of the ideal of variables in **each row** r.

## Testing a quotient of D

Use coordinate 1 as coefficient field. Then D is the truncated
polynomial algebra over K₁ on z_{rj}=u_{rj}+u_{1j}, r≥2,
0≤j≤n, with all z_{rj}²=0. In each row r≥2 choose one nonzero
form

    wᵣ = ∑ⱼ b_{rj} z_{rj},          b_{rj}∈k.

Set X=D/(w₂,…,w_s). Its minimal free resolution is the total
tensor resolution with one direction for each wᵣ, with differential
multiplication by wᵣ in that direction. This follows by a linear
change of coordinates in each row. Consequently

    Ext_D^*(X,X) = X[T₂,…,T_s],       deg Tᵣ=1.

The classes Tᵣ lift as chain maps lowering the corresponding index
by one, zero at the boundary, and multiplication by any element
of X lifts by multiplication by any chosen representative in D.
This verifies the product formula.

The map from the preceding cochain calculation to this one is
evaluation f↦f(1) together with

    t_{rj} ↦ b_{rj} Tᵣ    (r≥2),      t_{1j} ↦ ∑_{r≥2} b_{rj} Tᵣ.    (1)

Indeed the differential maps to zero since each wᵣ kills X. To
check that this is the identity on the Ext groups, take the
chain comparison in the opposite direction. Send the generator
indexed by a monomial in T to the sum over monomials in t of
the corresponding free generators with X-entry 1, weighted by
the coefficient of that T-monomial in (1) applied to each
t-monomial. This is D-linear on the free resolution, lifts the
identity in degree zero, and commutes with the differentials
by the coefficient rule for multiplication by each t_{rj}.
The part acting on 1 in X gives wᵣ·1=0 in direction r, the
other part acts by wᵣ in D. Dualizing gives (1).

Thus after (1) we may further substitute any linear forms for
the T's in a graded k-algebra in which the images of the variables
of each row of t generate an ideal with zero m-th power. A class
with nonzero resulting value survives G. Indeed the cochain test
factors through the rectangular truncation and has zero target
differential.

For varying coefficients b in affine parameters with a fixed
unit pivot in each row, the quotient family is free over the
polynomial base by eliminating the pivot variables. At any
k-point, the class of a tangent direction δ in the minimal
resolution is

    ∑_{r≥2} δ(wᵣ) Tᵣ.

In fact multiplication by wᵣ on the lift of 1 in the family over
the dual numbers gives εδ(wᵣ). This computes the cochain of the
extension. Products of these classes are the images of the
coordinate Yoneda products under the family functor. The same
holds after G, which just repeats the module and its specified
maps. Nonvanishing at every k-point therefore gives the claimed
dimension lower bound, since k is infinite. To see the corner
bound directly for an arbitrary host, lift the family by induction
from the corner and localize on a nonempty principal open to make
it free over the localized parameters. Restriction to the corner
recovers the family, so a nonzero product at a k-point of the open
requires host global dimension at least the degree of that product.

## Many parameters with fixed K

Suppose s>m and use s−m rows r≥2 as variable rows. In these rows
put

    wᵣ = z_{r0} + ∑_{j=1}^h a_{rj} z_{rj}

with all a_{rj} independent parameters. Index the remaining h rows
by c(1),…,c(h), choosing w_{c(j)}=z_{c(j),j}. At any parameter point
use the graded ring k[Uᵣ : r variable]/(Uᵣ^m : r variable) and set

    Tᵣ = Uᵣ in variable rows,      T_{c(j)} = ∑_{r variable} a_{rj} Uᵣ.

For each j≥1 the two contributions in row 1 cancel and its only
possible nonzero entry is ∑ᵣ Uᵣ in column zero. Every row now
generates a principal ideal whose m-th power vanishes by Frobenius,
as m is a power of two. The product of all (s−m)h coordinate
classes tests as

    (∏_{r variable, 1≤j≤h} z_{rj}) (∏_{r variable} Uᵣ^h),

which is nonzero by the square-free basis in X and h<m. This gives
the asserted lower bound for one fixed R throughout the tensor
powers. Together with the upper bound it proves the limit.

## The bound within two of the upper bound

For d=(s−1)h and n≥d instead take the **same** parameters in
all rows,

    wᵣ = z_{r0} + ∑_{j=1}^d aⱼ z_{rj}.

Take Tᵣ=Uᵣ in k[U₂,…,U_s]/(U₂^m,…,U_s^m). Every row again
generates a principal ideal of zero m-th power, including row 1
whose entries are multiples of ∑ᵣ Uᵣ. The tested product is

    ∏_{j=1}^d (∑_{r≥2} z_{rj} Uᵣ).

Its coefficient at ∏ᵣ Uᵣ^h is a sum of distinct square-free basis
monomials, one for every assignment of h columns to each row.
No two assignments give the same monomial. Thus the product is
nonzero. This proves the final estimate. It leaves the exact
individual tensor powers between the stated bounds.
