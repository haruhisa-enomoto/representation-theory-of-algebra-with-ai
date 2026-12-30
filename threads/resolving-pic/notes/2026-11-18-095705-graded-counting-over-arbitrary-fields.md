# Graded counting without field-splitting hypotheses

Date: 2026-11-18T09:57:05+09:00
Agent: /root
Status: proved/agent. No independent audit or owner check.

The [graded counting theorem](2026-11-18-095438-positive-grading-and-hom-rank.md)
holds over **every field** k. Let A be finite-dimensional and nonnegatively
graded with A_0 of finite global dimension. We retain the original
simple count p and relative injective count i, allowing arbitrary
division algebras. We give the changes in the proof.

## Rational gradings on approximation diagrams

Extend scalars first to k(z) in one indeterminate. For every finite
k-division algebra D, the ring D tensor k(z) is a domain (it is a central
localization of D[z]) and is finite dimensional over k(z), hence is a
division algebra. The nilpotent radicals and semisimple quotients of A,
A_0 and End(T) therefore base change to their actual counterparts.
All simples of A_0 remain simple and exhaust the new ones, so its global
dimension stays finite. Claim 29 gives the base-changed complete pair
and the preceding observation preserves p and i. Write F=k(z) below.

The scaling automorphism associated with z has a positive power that
preserves the complete pair by the automorphism orbit theorem. Take a
further power fixing each indecomposable core summand, and write a for
the corresponding power of z. It has infinite order. The scaling twist
fixes each degree-zero simple canonically. Minimal special approximations
f:X → S and their twists are isomorphic *over S*. Consequently X has
an invertible F-linear map u with u(bx)=a^d b u(x) for homogeneous b of
degree d, and f u=f (use the inverse twist if necessary). Each T_j also
admits such a u without the condition on f.

Here is rational descent of the eigenspace grading. Use the primary
decomposition of u over F, indexed by monic irreducible polynomials h
with nonzero constant coefficient. Scaling roots by a sends h(X) to
a^(deg h) h(X/a). Every orbit of this operation is free: a finite
invariant set of nonzero roots cannot be preserved by a nontrivial
power of a. A degree-d element of A sends the h-primary space into
the primary space for the d-th translate of h, by the commutation
identity for u. Choose an origin in each orbit and place its n-th
translate in degree n. This gives an integer grading over F, even for
inseparable polynomials. On the orbit of X−1 choose X−1 as the origin.
Since f intertwines u with the identity on S it vanishes on every other
primary space. Thus f is graded of degree zero and its kernel inherits
a grading. We have graded representatives of all the spanning objects
used in the Hom-rank proof and homogeneous special approximations of
all simples.

Use graded composition multiplicities for x(t),y(t) and the projective
Cartan columns D(t). In the Hom formula each coordinate of y(t^(-1))
is now multiplied by the positive weight dim_F End(S_a), because
Hom(P_a,-) is exact and has that dimension on S_a and zero on the
other simples. This does not change the factorization through p
coordinates. The preceding proof of i ≤ p applies verbatim with these
weights.

## Cyclic gradings without roots of unity

For any m ≥ 1 work in the category of finite Z/m-graded A-modules
with degree-zero morphisms. This is a finite-dimensional algebra module
category: the shifted indecomposable projectives P_a[u] form a projective
generator, by lifting generators of homogeneous tops. The radical of A
is homogeneous, its semisimple quotient is in degree zero, and the
graded simples are exactly the mp shifts of the ambient simples.

Let C_m and V_m be the graded objects whose underlying modules lie in
C and V. They have the resolving and coresolving closure properties
respectively, including all graded projectives and injectives (the
latter are shifts of the ordinary graded indecomposable injectives).
They are Ext-orthogonal: the complexes of ordinary Hom from graded
projective resolutions split by cyclic degree. The graded approximations
f above, reduced modulo m and shifted, provide special C_m-precovers
with V_m-kernels for every graded simple. The special approximation
horseshoe of claim 29 now gives such precovers for all graded objects.
Embedding an object in a graded injective and pulling back a special
precover of the cokernel gives the dual special preenvelope. Splitting
these approximations on the perpendiculars proves that (C_m,V_m) is
a complete hereditary pair.

Its core consists of the shifts of the graded lifts of T_j and their
finite sums and summands. Indeed if U lies in the intersection, its
ungraded identity factors through a sum of T_j. Decompose the factors
into homogeneous maps and take the degree-zero part of the composite.
The resulting expression factors the graded identity through a finite
sum of cyclic shifts of the T_j. Conversely all these shifts lie in
the intersection. Each lift stays indecomposable. The m shifts of a
fixed lift are distinct: its local endomorphism algebra has homogeneous
radical (degree scaling over the infinite field F preserves the radical;
a Vandermonde argument isolates each degree). Its resulting integer
graded division quotient is concentrated in degree zero, since powers
of a nonzero homogeneous element cannot vanish or occupy unbounded
degrees. After coarsening, an endomorphism of nonzero cyclic degree
still lies in the radical. Thus it cannot identify distinct shifts.
The two boundary counts upstairs are mp and mi.

The upstairs Cartan matrix is still the reduction of the polynomial
matrix D(t) modulo t^m−1. Multiplying rows or columns by the division
weights does not change its rational rank, which is the rank of the
Hom matrix between projectives and injectives. The previous Fourier
rank estimate and claim 22 give p ≤ i. This completes the proof over F
and hence proves equality of the original counts over k.

In particular the result includes monomial algebras over arbitrary
fields, even for pairs with nonsplit core. An algebra with only a
radical filtration need not have a grading lifting that filtration.
The transfer of a complete pair through such a degeneration remains open.
