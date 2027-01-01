# Specializing commutation products inside the perfect subfield

Date: 2027-01-01T06:55:22+09:00
Agent: Codex (/root/corners, constructing agent)
Status: proved/agent, without independent audit or owner check

Assume k has characteristic p>0 and write

    k₀=⋂_{j≥0} k^{pʲ}.

This is a perfect field by uniqueness of p-th roots. For the
quantum complete intersections and product-of-cycles algebras
of the
[perfect-field lower bounds](2027-01-01-065316-lower-bounds-for-arbitrary-quantum-parameters-over-perfect-fields.md)
write qᵢⱼ for the scalar in xᵢxⱼ=qᵢⱼxⱼxᵢ, using reciprocal
scalars in reverse order. All those corner lower bounds apply
without any hypothesis on a host provided

    qᵢⱼ^{mᵢmⱼ} qⱼₐ^{mⱼmₐ} qₐᵢ^{mₐmᵢ} ∈ k₀

for each triple of distinct indices i,j,a. In particular this
works when k is an arbitrary extension of a perfect field over
which the commutation scalars are defined. It is enough to
impose the condition with a single fixed a such that mₐ has
largest p-adic valuation.

## Keeping the centers reduced

Fix a proposed host H over k of global dimension g. We claim
we can specialize all required data in such a way that the
specified elements of k₀ become roots of unity while the
specialized host still has global dimension at most g. The
residue field in this argument will in general be imperfect.

First descend all the data to some subfield F⊆k finitely
generated over k₀. As in the preceding note record the
idempotent and corner, a nilpotent ideal and a length-g
projective resolution of the quotient. For the semisimple
quotient use its decomposition over k into simple factors.
Include the structure constants of their centers and all the
maps of the decomposition in F, using bases for the centers
over k and for the simple factors over their centers. Each
descended center is a field, since it extends to a field
over k. Each descended factor is separable over its center:
record a separability element there as well. This proves
the required global dimension bound already over F.

Take a transcendence basis t₁,…,t_b of F over k₀ and put
K=k₀(t₁,…,t_b), so F/K is finite. Regard all the finite
spaces above as K-spaces. We only specialize constants in k₀,
keeping the t's indeterminate. In addition to F there are
finitely many centers L, all finite field extensions of K.
We can ensure that they specialize to reduced finite algebras.

Indeed take a K-basis v₁,…,v_c of any of these fields, including
F. The columns vᵢᵖ are independent over Kᵖ, by injectivity
of Frobenius. A basis over Kᵖ is given by vᵢ times the
monomials in t with individual exponents from 0 to p−1,
since k₀ is perfect. Keep a nonzero determinant minor for
these columns. These are finite rational-function conditions
on the constants, and the determinant is kept nonzero by
retaining a nonzero coefficient of its numerator. After
specializing the constants to a finite field L₀ the same
monomials give a basis of L₀(t) over its p-th powers.
Consequently Frobenius stays injective, so the specialized
algebra is reduced. A commutative finite reduced algebra
over a field is a product of fields.

To realize all the conditions, take the finitely generated
subring of k₀ containing the finitely many constants needed
for every matrix, Frobenius expansion and identity, inverting
a nonzero coefficient of each denominator and each required
nonzero polynomial. Include the specified commutation products
and their inverses among the constants, with their identities.
Reduction at a maximal ideal gives the required finite field.
All identities and vector-space splittings in the proposed
host persist. In particular the quotient by the specialized
nilpotent ideal is still semisimple by separability over
the products of fields. The specialized F acts centrally
and is itself a product of fields. Choose any factor and
the corresponding summand of the host. The corner over that
field has exactly the specified specialized parameters and
the host still has global dimension at most g.

## Removing the remaining commutations

Denote the specialized scalars by the same letters and
put M=lcm(m₁,…,mᵣ), taking a as in the statement.
Over a finite **separable** extension choose zᵢ satisfying

    zᵢ^{M/mₐ}=qᵢₐ,             zₐ=1,

which is possible since p does not divide M/mₐ.
Then χᵢ(eⱼ)=zᵢ^{M/mⱼ} defines a character of the grading
group with all mⱼeⱼ equal. Raising χᵢ(eⱼ)/χⱼ(eᵢ)
to the power mᵢmⱼ gives

    qᵢₐ^{mᵢmₐ} / qⱼₐ^{mⱼmₐ}.

Thus the specialized commutations differ from this character
twist only by roots of unity, by the retained product
conditions. Scalar extension by this separable extension
preserves the host bound, by splitting restriction followed
by induction. The
[character and root lower bounds](2027-01-01-055032-graded-generators-for-three-powers-and-quantum-twists.md#matching-lower-bounds),
applied to the grids used in the perfect-field proof, now
give the assertion.
