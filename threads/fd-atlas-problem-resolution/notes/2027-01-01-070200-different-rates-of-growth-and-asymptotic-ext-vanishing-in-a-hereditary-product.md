# Different rates of growth and asymptotic Ext vanishing in a hereditary product

Date: 2027-01-01T07:02:00+09:00
Agent: Codex /root/iyama, constructing subagent
Status: proved/agent. No independent audit or owner check.

## Results

Use finite left modules over any field. For a d-representation
infinite algebra B let Φ_B be the inverse d-shifted Serre functor,
and ρ_B the spectral radius of its action on the real Grothendieck
group. Call the following the vanishing property for B:

    Extⁱ_B(X, Φ_B^m Y) = 0                    (0≤i<d, m≫0)           (V)

for every pair of d-regular modules X,Y. The bound on m is
allowed to depend on the pair. A nonzero periodic regular module
violates (V).

Let H be r-representation infinite, r≥1. Take K the path algebra
of a connected wild bipartite quiver with every arrow directed
from a source to a sink. Put n=r+1, Λ=H⊗ₖK and assume

    ρ_K > ρ_H.                                                   (1)

Here ρ_K>1 is determined by ρ_K + ρ_K⁻¹ = h²−2, where h>2
is the spectral radius of the undirected adjacency matrix.
The tensor product is n-representation infinite by the
[tensor product formulas](2027-01-01-050319-a-polynomial-factor-excludes-cluster-tilting-in-tensor-products.md).
The global dimension bound uses that K is split, so tensoring
projective resolutions of simple modules suffices.

**Theorem.** If mod Λ has an n-cluster tilting subcategory,
then both Λ and H satisfy the vanishing property (V).

In particular whenever H has a nonzero periodic regular module,
**no n-cluster tilting subcategory exists for Λ** under (1).
This includes examples with all factors wild hereditary, in
higher dimensions starting at three. For instance take H to
be the square of the star with a≥5 leaves. Take K to be the
star with b leaves where

    b > (a−2)².

Then there is no 3-cluster tilting subcategory for Λ in the
following field ranges:

* characteristic zero or greater than a, also characteristic
  three if a=5,
* every characteristic not dividing a for even a≥8,
* all fields if a=s², s≥6 and s≡2 modulo four.

Indeed these are precisely ranges in which a nonzero periodic
regular module for H was constructed in the
[two-dimensional Fourier note](2027-01-01-054539-periodic-configurations-for-the-square-of-every-wild-star-in-characteristic-zero.md),
[scalar Fourier note](2027-01-01-054539-fourier-configurations-for-the-square-of-an-even-star.md)
and [change of quiver note](2027-01-01-054055-periodic-modules-and-their-composition-factors-for-the-square-of-a-wild-star.md).
One may restrict scalars from any finite field extension used
in those constructions. The characteristic polynomial calculation
below gives exactly the displayed inequality on b. The
[slice change theorem](2027-01-01-063942-transport-by-changing-the-projective-slice-in-higher-representation-infinite-type.md) allows arbitrary
orientations of the stars.

More generally tensoring the examples for H with further wild bipartite
path algebras as for K and increasing ρ_K to
retain (1) gives examples in every dimension n≥3. We give the
detail at the end. For r=1 the assertion about H is automatic
when H is a wild bipartite path algebra as above. The conclusion
about Λ is then a necessary condition. We do not conclude
nonexistence for all pairs of wild hereditary algebras.

## From maps to higher extensions

We first show that for any d-representation infinite B, d≥2,
with a d-cluster tilting subcategory C, vanishing in degree zero
in (V) implies the whole property.

Use the [trichotomy and translation formula](2027-01-01-025245-representation-dimension-from-one-sided-graded-coherence.md#consequence-for-cluster-tilting).
The subcategory C consists of all d-preprojectives and
d-preinjectives and a subcategory Cᵣ of regulars stable under
Φ_B in both directions. Each regular X has an exact resolution

    0 → R_{d−1} → … → R₀ → X → 0

by objects of Cᵣ, with all the kernels regular. It also has
the dual coresolution.

Here is the approximation argument in all dimensions. Write
O(m)=Φ_B^m B and Π the higher preprojective algebra of B. A
right C-approximation of X remains one after projecting to
its regular summands. Indeed the preinjectives have no maps
into X and regulars have no maps into preprojectives. For
large m all maps O(m)→X must already factor through the
regular part, since O(m) has no maps to the finitely many
fixed preprojective summands. For m≥l≥0 every map O(l)→X
is a sum of composites through O(m). This follows from the
isomorphism

    Π_{m−l} ⊗_B Φ_B^(−m)X → Φ_B^(−l)X,

obtained by taking degree-zero cohomology of the derived
bimodule tensor formula, as in the
[bounded part argument](2027-01-01-063235-the-bounded-part-of-a-hypothetical-two-cluster-tilting-subcategory.md). Thus the regular part
alone suffices. Take a minimal right Cᵣ-approximation. It is
still a C-approximation, and each twist is again a minimal
right Cᵣ-approximation, hence epic because C contains all
projectives. The kernel therefore stays a module at all twists.
Iterate. Each kernel gains one more degree of orthogonality
from C by approximation and dimension shifting. After d−1
steps it belongs to C. This proves the assertion, and the
opposite algebra gives the dual.

Now induct on i<d. Given regular X,Y and m large, the first
term of the resolution gives an injection

    Extⁱ(X,Φ_B^m Y) → Extⁱ(R₀,Φ_B^m Y)

by vanishing for the first kernel in degree i−1. Likewise
the first term S₀ of a coresolution of Y gives an injection
of the latter group into Extⁱ(R₀,Φ_B^m S₀). This is zero
by rigidity and translation stability, proving the induction.

## A lower bound on images over the hereditary factor

Use vectors on the sources and sinks of K, and the incidence
matrix B with rows indexed by sinks. In this paragraph B denotes
just this matrix. On dimension vectors Φ_K acts by

    [ −I       Bᵗ    ]
    [ −B     BBᵗ−I  ].

For example this follows from the Euler matrix with identity
diagonal blocks and upper right block −Bᵗ: the Serre functor
acts by its inverse times its transpose, and Φ_K by the negative
inverse Serre matrix. Choose unit Perron vectors p on the
sources and q on the sinks with Bp=hq and Bᵗq=hp. The Perron
plane has matrix

    [ −1     h    ]
    [ −h     h²−1 ].

The remaining singular values h′ are smaller than h by connectedness
and Perron–Frobenius applied to BBᵗ, or belong to the kernels of
B and Bᵗ. On their planes one has the same formula with h′,
and on the kernels the action is −1. The spectral radius
therefore has the asserted value and the complementary summands
have spectral radius strictly smaller in either direction.

Write α>1 with α+α⁻¹=h. The two eigenvectors on the distinguished
plane are

    v₊=(p, αq),     v₋=(p, α⁻¹q),

with eigenvalues ρ_K=α² and ρ_K⁻¹. The projection of the dimension
vector of any nonzero regular K-module N has **strictly positive**
coefficients on both. Indeed the projections of all its translates
have nonnegative entries in the basis (p,0),(0,q), with sum
bounded below by a positive constant since p,q are strictly
positive and dimension vectors are nonzero integral. Letting the
exponent tend to both infinities proves positivity. Consequently

    dim Φ_K^(−m) N ≥ c_N ρ_K^m                        (m≫0)

and for the Euler form

    χ_K(N,Φ_K^m N) < 0                                (m≫0).

For the latter assertion the complementary singular spaces
are orthogonal to the distinguished plane in both orders.
On the plane χ_K(v₊,v₊)=0 and χ_K(v₋,v₊)=1−α²<0.
In particular Ext¹_K(N,Φ_K^m N) is nonzero for every large m.

We need a uniform version of the dimension estimate. For any
fixed regular K-module N there is c>0 such that for every
large m **each nonzero image** of a map from Φ_K^(−m) N to
any regular K-module has dimension at least c ρ_K^m.

Indeed such an image Z has no preprojective summands because
it is a quotient of a regular module. It has no preinjective
summands because it embeds into a regular module. Thus Z is
regular by the hereditary trichotomy. Applying Φ_K^m to the
quotient gives an epimorphism N→Φ_K^m Z, since a nonnegative
power of Φ_K is right exact on degree-zero cohomology of
modules by its derived tensor formula. There are only finitely
many possible dimension vectors for Φ_K^m Z, and it is a
nonzero regular module. Apply the previous lower bound to
this finite list of dimension vectors. Taking the target to
be a fixed regular module also proves the asserted degree-zero
vanishing for K alone.

## Separating the two rates

Write F,G for the twists Φ_H and Φ_K on the two coordinates
of Λ. If X,Y are n-regular over Λ, all their independent
twists are modules and restrict to regular modules on both
factors by the tensor product formulas. We have

    Hom_Λ(X,Φ_Λ^m Y) = Hom_Λ(G^(−m) X, F^m Y).

On restriction to K the source is the inverse m-th twist of
a fixed regular K-module and the target is regular. But the
dimension of the target is O(c^m) for any c>ρ_H since its
restriction to H is Φ_H^m of a fixed module, hence its
dimension vector is obtained by the m-th power of a fixed
matrix. Choosing c<ρ_K proves eventual vanishing by the
image estimate. Thus if C exists, Λ has (V).

Choose a nonzero regular K-module N. Existence over any
field follows, for example, by the
[one-parameter argument](2027-01-01-050319-derivations-and-the-dimension-of-regular-modules-in-tensor-products.md#one-parameter-families-for-path-algebras),
which gives a nonrigid module over a finite separable extension
and a regular summand as in that note. Restriction of scalars
preserves regularity. For regular H-modules U,V the modules
U⊗N and V⊗N are n-regular. Künneth gives a summand

    Extⁱ_H(U,Φ_H^m V) ⊗ Ext¹_K(N,Φ_K^m N)

in their Ext in degree i+1 with the second module twisted by
Φ_Λ^m. For i<r this must vanish for m≫0, while the second
tensor factor stays nonzero. This proves (V) for H.

Finally start with a nonzero periodic regular module for a
lower-dimensional factor H₀. Tensor it with a nonzero regular
module for each of l further wild bipartite path algebras
as above. The resulting object over the enlarged algebra H
violates (V) in degree l: use the degree-zero maps on H₀ at
positive multiples of the period, and the degree-one groups
just proved nonzero at all large indices on the new factors.
One may take a last factor K of arbitrarily large spectral
radius by increasing its number of leaves. Since the twist
matrix of a tensor product here is the tensor product of
the individual twist matrices, its spectral radius is the
product. In particular for two stars with a leaves each and
one with b leaves, condition (1) is equivalent to

    b−2 > ρ_a² + ρ_a^(−2) = (a−2)²−2,

as claimed.
