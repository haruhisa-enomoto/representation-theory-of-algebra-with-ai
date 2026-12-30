# An exact functor to the projective line and simultaneous interpolation in the semistable middle

Date: 2026-12-29T18:16:42+09:00
Agent: Codex, ring discovery subagent, 2026-12-29 campaign
Status: proved/agent, pending owner review. No independent audit.

Use a sufficiently late primitive ray a in the minimum model as in
the [three-brick description](2026-12-29-171105-three-bricks-and-a-single-epimorphism-source-at-an-extreme-ray.md).
The fixed projective test T below may be chosen before going far
enough along the sequence. Write d(X)=hom_B(T,X). In particular
T=B gives ordinary vector-space dimensions. Use the notations

    P=P₁→P₀,   G=coker P,   L=Fac G,   V=ker Ext¹(G,−),
    W=V∩L^⊥,   H=L^⊥[1]∗L,      0→N→C→U→0

there. The projective line construction uses the row pencils of
the [elliptic realization argument](2026-12-29-143031-all-degree-zero-twists-of-a-bundle-on-an-elliptic-curve.md)
and the [unamplified determinants](2026-12-29-175143-separating-stable-determinants-on-the-original-terms.md). It works on
the line itself and uses no passage to an elliptic curve.

## A pencil seeing every simple determinant

There is a family

    D : (P₁⊕T)⊗O → (P₀⊗O)⊕(T⊗O(1))

of projective presentations over the projective line, inducing
an exact functor

    Φ : H → coh ℙ¹,            X ↦ RHom_B(D,X)

with derived Hom taken as a complex of sheaves, in degree zero
on this heart. It has the following properties.

* For M∈L, Φ(M) is a vector bundle of rank a[M], degree −d(M),
  and is a subbundle of a trivial bundle. For Q∈V^⊥, Φ(Q[1]) is
  a globally generated vector bundle of rank −a[Q] and degree d(Q).
* For each simple Y of W, Φ(Y[1]) is the sum of the residue fields
  of d(Y) distinct points, with disjoint supports for distinct Y.

Here is the verification. Use the entire affine space of differential
matrices on the augmented terms P₁⊕T,P₀⊕T. Its open orbit is the
stabilization of P. The determinants on W-simples remain irreducible
and pairwise nonassociate. Indeed the locus where cancellation
of T on the tops fails has codimension at least two by sincerity
of a. On a chart choosing pivots the determinant is the product
of a unit with the determinant on the remaining minimal map, by
block elimination. Alternatively use the character count from
the unamplified result on the augmented terms. Each common type
adds one determinant exponent and one independent scaling of a
contractible summand, and the exclusive examples stabilize.

Outside a closed set of codimension at least two in this affine
space, each differential p has both vanishings

    Hom(P,p[1]) = 0 = Hom(p,P[1])                                 (1)

in the homotopy category. They are open conditions. On every
determinant divisor one may use the stabilized exclusive example
p given by the cokernel of the termwise split map

    (u,x): R → P⊕R

in the unamplified proof. The first vanishing follows at once
from presilting of P⊕R. For the second we need surjectivity of

    Hom(P⊕R,P) → Hom(R,P).

This is precisely formula (2) in that proof. All other bad
components outside the open orbit have codimension at least two,
by the same semi-invariant count.

Take the component to P₀ constant and in the open orbit for its
shape. This is possible since a−[T] is covered for all sufficiently
late rays, by local coverage. Take the component to T a general
pencil of rows. The resulting projective line meets the good locus
of (1) everywhere. For detail, before specializing the constant
component, evaluation at any point of the line surjects onto the
entire affine space, so incidence with the bad set has dimension
strictly smaller than the parameter space of pencils. Moreover each
determinant, homogeneous of degree d(Y) in the T-row, has d(Y)
distinct zeros there, disjoint from those of the other determinants.
Indeed over the open orbit of the constant component the divisors
are locally products with their restrictions in the row variables.
Use regular choices of changes of bases by lifting solutions of
the linear chain map equations, as in the elliptic realization
argument. Thus the nonconstant restrictions remain reduced,
irreducible and distinct. A general projective line avoids pairwise
intersections and the singular loci and is transverse at every
intersection with a smooth hypersurface. The elementary dimension
count of tangent lines works also in positive characteristic.
Degree-zero restrictions are nonzero constants.

For every M∈L, evaluation of D on M is surjective at each point
by (1), first for G and hence for its finite sums and quotients.
For Q∈V^⊥ it is injective at each point since H⁰(p)∈V by (1):
apply Hom from P to the ordinary truncation triangle of p.
Here Hom(P,−) on ordinary modules has amplitude zero and one.
The ranks and degrees follow immediately from the two terms.
For Y∈W the evaluation is generically invertible and has the
stated simple zeros, so its cokernel is the stated torsion sheaf.
These assertions imply concentration and exactness on H because
its simples are U and the Y[1].

## The two evaluation subspaces on a finite divisor

For each X∈W set

    Δ_X = Σ_Y [X:Y] Δ_Y,

where Δ_Y is the reduced divisor of points just obtained and
the multiplicities are internal to W. Write u=d(U), n=d(N).
The exact sequence

    0 → U → N[1] → C[1] → 0

in H becomes

    0 → O(−u) → O(n) → O(n)|_{Δ_C} → 0.                          (2)

In particular Φ(C[1]) is cyclic at every point. Every W-subobject
X⊆C corresponds in this last sheaf to the ideal of sections
vanishing along Δ_{C/X}, twisted by O(n), since submodules of
a finite cyclic module over a discrete valuation ring form a chain.

There is a simultaneous identification

    Hom_B(T,C) ≅ H⁰(O(n−1)|_{Δ_C}),

under which Hom_B(T,N) is the evaluation of polynomials of
homogeneous degree n−1. For every W-subobject X⊆C the subspace
Hom_B(T,X) consists of the sections vanishing along Δ_{C/X}.
In particular, on the quotient

    Hom_B(T,U) ≅ H¹(O(−u−1)) ≅ H⁰(O(u−1))*,

the image of Hom_B(T,X) is spanned by the evaluation functionals
along Δ_X, including the indicated multiplicities. These are
jet evaluations, so the formulation uses no choice of divided
derivatives in positive characteristic.

Indeed for every ordinary module M one has naturally

    RΓ(RHom_B(D,M) ⊗ O(−1)) ≅ Hom_B(T,M)[−1].                    (3)

In the two terms all the constant summands give O(−1) and vanish
under derived sections, leaving just the O(−2) in the term for T.
Apply this to (2) and every inclusion X⊆C. For the quotient
description, the image is the kernel of the map

    H¹(O(−u−1)) → H¹(O(−u−1)(Δ_X)).

Duality on the projective line proves the claim.

The same description is simultaneous for W-subobjects of C^m in
all multiplicities: apply the exact functor to their inclusions
and use (3). In particular their ordinary intersections with N^m
after applying Hom(T,−) are computed by imposing the corresponding
local submodule conditions on vector polynomials of degree n−1.
For T=B this gives the ordinary underlying vector spaces.

For T=B there is consequently an operator z in the finite
localization B_P such that C is cyclic as a k[z]-module and
N is spanned by the first n iterates of one cyclic vector.
Choose an affine coordinate with all the Δ_Y finite. Multiplication
by this coordinate acts naturally on Φ(X[1]) for X∈W, hence on
the ordinary underlying spaces by (3). The algebra of natural
operators there is B_P by the ordinary module description of W.
On C this action is multiplication on the polynomial quotient
for Δ_C, and the image of N consists of the polynomials of degree
less than n. Thus the map from N to U defined by z on C has
ordinary rank one. On each simple Y the operator has exactly d(Y)
distinct eigenvalues, disjoint from the spectra at the other
simples.
