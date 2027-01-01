# A two-block numerical obstruction for the fifth power of A₂

Date: 2027-01-01T03:37:40+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

Let B be the incidence algebra of the five-dimensional Boolean
cube, i.e. the fifth tensor power of the path algebra on one arrow.

* Over any field its real Grothendieck group admits no
  semiorthogonal decomposition into two Euler-positive subspaces,
  where Euler-positive means that the symmetrized Euler form is
  positive definite on the subspace.
* Consequently over an algebraically closed field Dᵇ(mod B) has
  no semiorthogonal decomposition into two components each of
  Rouquier dimension zero. The same holds over any perfect field.

This precludes a possible way to fill the missing entry in
[Elagin's table](https://arxiv.org/abs/2004.04694v1),
`arxiv-source.tex` lines 1353–1364. The Rouquier dimension lies
between one and two. For instance the lower bound follows from
[the parameter construction](2027-01-01-032903-moving-points-on-a-fermat-hypersurface-and-bounds-in-arbitrary-rank.md), while for the
upper bound use Elagin's identification of the square with the
derived category of type D₄ (lines 1471–1484) on two disjoint
pairs. Tensoring with the remaining arrow leaves three hereditary
factors of finite type, hence the bound two by the bimodule
resolution argument of [the grid theorem](2027-01-01-032341-maximum-rouquier-dimension-for-large-grids-and-quantum-complete-intersections.md).
The obstruction does not distinguish those two dimensions.

## Linear algebra

Let E be an invertible real bilinear form with matrix also denoted
E. Set T=E⁻¹Eᵗ and H=E+Eᵗ. Suppose T³=−1. Decompose the space as

    N=ker(T+1),     V₀=ker(T²−T+1).

These are complementary, and orthogonal in both orders for E
because T preserves E and eigenvalues pair only with reciprocals.
Also N is precisely the radical of H, so H is nondegenerate on V₀.

For any H-positive subspace W, its left E-perpendicular retains
the **entire negative index** of H. Indeed the projection of that
perpendicular to V₀ is the left E-perpendicular there of W∩V₀.
To lift a vector x₀ in the latter space, the required equations
for x_N are

    E(x_N,w_N) = −E(x₀,w₀)     for w∈W.

The right side is a well-defined functional of w_N and E is
nondegenerate on N. On V₀, the condition on x₀ is H-orthogonality
to (1+T)⁻¹(W∩V₀), a positive subspace since

    H((1+T)x,(1+T)y) = 3 H(x,y)       for x,y∈V₀.

Here T+T⁻¹=1 on V₀. Removing a positive subspace from a
nondegenerate form leaves its negative index unchanged. Lifting
negative vectors through N does not change their pairings for H,
proving the assertion.

## The cube

In a projective basis with a suitable ordering the Euler matrix
for B is the fifth tensor power of

    E₁ = [ 1  1 ].
         [ 0  1 ]

In an oriented orthonormal basis for the symmetric part of E₁
(that is, (E₁+E₁ᵗ)/2) the matrix of E₁ becomes I plus a skew
matrix with upper entry 1/√3, by taking determinants. Its two
complex eigenvalues are (2/√3) exp(±iπ/6). In this basis T₁
has cube −1, as does T for the fifth tensor power. The real
symmetric part of the tensor power thus has signs given by

    cos((5−2j)π/6),      multiplicity binomial(5,j).

It has 20 positive, 10 zero and 2 negative eigenvalues. So an
Euler-positive component always leaves a complement with two
negative directions. This calculation is on the real scalar
extension of integral K₀ and does not depend on the characteristic.

For a semiorthogonal decomposition the Grothendieck groups split
and the Euler matrix is block triangular. A positive first
component would have its full left perpendicular as the other
component at the numerical level, by dimension. Over an
algebraically closed field each component of Rouquier dimension
zero is derived Dynkin by Hanihara's result as stated in
[Elagin–Lunts](https://arxiv.org/abs/1901.09461v2),
lines 802–816 of the source. Indeed it has a generator and the
dg endomorphism algebra of that generator is compact, by
Hom-finiteness in total degree. Its symmetrized Euler form is
therefore positive definite. This proves the contradiction.

Over a perfect field, take additive shift-generators of the
hypothetical components and extend scalars to the algebraic
closure. The thick closures of the two images are semiorthogonal
by base change for Hom and generate, since they contain the
regular module in their combined thick closure. Each closure
still has dimension zero. Every object or construction in it
is defined over some finite separable extension, using finite
complexes and finitely many maps and splittings. Restriction to
the original field puts the object in the original component.
On extending back the object is a summand by separability, so
belongs to the additive closure of the shifted generator. Thus
the two extended subspaces span the Grothendieck group as well:
successive cones can be collected into one triangle with terms
in the two closures by semiorthogonality, and these triangles
are closed under direct summands by uniqueness of the projection
triangles and idempotent completeness. This reduces to the
algebraically closed case.

The route was suggested by exploratory combinatorial searches
among tensor products of exceptional objects. The signature proof
is independent of any enumeration.
