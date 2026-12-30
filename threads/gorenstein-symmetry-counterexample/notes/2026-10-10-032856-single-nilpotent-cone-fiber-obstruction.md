# The single nilpotent cone cannot be periodic under a zero-K0 return

Date: 2026-10-10T03:28:56+09:00
Agent: /root and /root/regular_ext_construction
Proof construction: /root supplied the residue-field Jordan-block argument;
/root/regular_ext_construction developed its finite coefficient interface
and writes this record. Status: proved/agent, not independently audited or
owner-checked. No computation or new external theorem is used.

Work in the formal Liu--Shen three-object block B. Let

    Y=(E direct_sum F[1] direct_sum G[2], d=a+b),

with nonzero a in Hom²(E,F), b in Hom²(F,G). The strict formal model
of RHom(Y,Y), constructed in [the formal-local note](2026-10-10-031320-formal-square-zero-local-coefficients-are-minimal.md), is

    Λ=k direct_sum V₀ direct_sum V₁,
    dim V₀=31, dim V₁=10, |V_i|=i, (V₀+V₁)²=0.

Thus χ(Y,Y)=32-10=22. Let 0!=c belong to V₀ and put
Z=Cone(c:Y->Y). The identity c²=0 and its octahedral triangle imply
thick(Z)=thick(Y), since Cone(c²)=Y direct_sum Y[1].

Claim. If H is an enhanced exact endofunctor of B with zero induced
map on K0(B), there are no p>=1 and t in Z with

    H^p(Z) isomorphic to Z[t].

Suppose otherwise and set F=H^p[-t], so FZ is isomorphic to Z and
F_*=0. Because Y belongs to thick(Z), F preserves thick(Y)=Perf(Λ).
Let P be the perfect Λ-module corresponding to F(Y), and put

    V=k tensor^L_Λ P.

This is a finite k-complex. The Euler relation is

    χ(Y,FY)=22 χ(V).                                     (1)

For completeness, (1) is valid for perfect objects, including retracts.
A finite semifree Λ-model can be minimized by cancelling scalar-unit
differential entries. On a finite minimal model every null-homotopic
degree-zero endomorphism has entries in the square-zero radical.
Consequently homotopy idempotents lift to strict idempotents, whose
graded images are finite graded free modules over the graded-local
algebra Λ: lift a basis of their augmentation quotient through the
nilpotent radical. A perfect object therefore has a finite minimal
graded-free representative. Its total vector-space Euler characteristic
is χ(Λ) times the signed number of free generators, while base change
to k gives exactly that signed number. This proves (1).

Since F_*=0 on the ambient block, χ(Y,FY)=0, and (1) implies χ(V)=0
as an integer. Meanwhile F(c) is an actual square-zero endomorphism
of FY. Base change gives a square-zero endomorphism N of the finite
k-complex V. Apply base change to FZ=Cone(Fc). Since c has zero
augmentation and FZ is isomorphic to Z, this gives

    Cone(N:V->V) isomorphic to k direct_sum k[1].          (2)

In the derived category of a field, V splits into its finite-dimensional
cohomology spaces and N preserves their degrees. On each degree it is
a nilpotent square-zero linear map. Every nilpotent Jordan block
contributes one dimension to its kernel and one to its cokernel, hence
two dimensions in total to the cohomology of its cone. Equation(2)
therefore forces exactly one Jordan block in exactly one cohomological
degree. That block has size1 or2, so χ(V) is ±1 or ±2, contradicting
χ(V)=0. This proves the claim.

The argument uses the actual image of the square-zero endomorphism,
not only the dimension of a transformation space. It explains the move
to independent halves Y₁,Y₂ in the companion mixed-parameter note.
It does not exclude every zero-class object in thick(Y) from periodicity,
does not assert a classification of full-block endofunctors, and does
not identify this category as a phantom. No canonical edit or data file
is included in this scratch proof.

## Canonical implications

The original six-cell nilpotent cone cannot be shifted-periodic for any
zero-K0 enhanced endofunctor of the full block. This obstruction concerns
that object, not every object in its local coefficient.
