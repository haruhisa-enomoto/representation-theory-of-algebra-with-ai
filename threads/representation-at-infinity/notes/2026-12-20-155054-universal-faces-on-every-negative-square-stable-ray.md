# Universal faces on every negative-square stable ray

Date: 2026-12-20T15:50:54+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let Q be a finite acyclic quiver over algebraically closed k of
arbitrary characteristic. Fix an integral weight θ and a dimension
vector d with ⟨d,d⟩<0 admitting a θ-stable representation.
Use the [stable limit criterion](./2026-12-20-154338-a-criterion-for-stable-limits-on-negative-square-rays.md) and the
[rank and test conventions](./2026-12-20-154933-ring-epimorphisms-and-faces-of-matrix-ranks.md).
In particular R_m=k(t) *_k k⟨x₁,…,x_m⟩. The extra operators may
fail to commute with t.

**Theorem.** For every m≥0 there is a ring epimorphism

    kQ → Mat_l(R_m)

such that the corresponding closed face of C(kQ) is affinely
homeomorphic to M_k(R_m) and consists entirely of limits of
θ-stable representations of vector nd with n tending to infinity.
Every neighborhood of each point has such a representative for
every sufficiently large n. The test categories modulo zero size
are preserved, with all original sizes recovered by finite linear
formulas. The same conclusions hold for every nonempty rank space
of an epimorphic image of R_m, allowing ring epimorphisms that
are not surjective.

The parameter t has two roles. It supplies families of stable
modules which avoid each given finite list. It also forces the
diagonal maps between these families to respect the k(t)-actions.
The off-diagonal extensions retain arbitrary k-linear operators.
Compare the [diagonal of a family of bricks](../../brick-semibrick-bicompact/notes/2026-11-28-115309-recovering-coherent-sheaves-from-a-projective-family-of-bricks.md)
and the [ordinary finite extension construction](../../brick-semibrick-bicompact/notes/2026-11-28-030624-a-single-brick-extension-detects-strict-wildness.md).
Here we work at two generic points and need control on *all*
modules over the coefficient ring.

## 1. Two lines of stable objects

Choose e=r d with b=−⟨e,e⟩≥max(3,m+1). Stable objects of
this vector exist by §1 of the stable limit criterion. There are
affine lines of representations

    U(z)=U₀+zU₁,                  V(z)=V₀+zV₁

with the following properties on cofinite open sets of parameters.
All fibers are stable, no two distinct fibers within either line
are isomorphic, no fiber on one line is isomorphic to one on the
other, and both tangent vectors are nonzero modulo the tangent
space to the orbit.

To see this write W=Rep(Q,e) and G=∏ GL(e_i). Isomorphic stable
pairs in W² have codimension 1+b, since every stable orbit has
dimension dim G−1. At any two different parameters on one line,
evaluating the coefficients of that line onto W² is surjective
linear. For two lines this holds without the difference condition.
Allowing the pair of parameters costs only two dimensions.
Since 1+b>2, general coefficients therefore avoid all coincidences
among stable fibers. Require also stable constant terms and slopes
outside their orbit tangent spaces. These are nonempty open
conditions, since the differential of the base changes has kernel
the scalar endomorphisms. Stability and the tangent condition
persist on nonempty opens of the lines.

## 2. Hom and extensions over k at the generic points

Put K=k(t). For any K-space M, of any cardinal dimension, let
U(M) denote the kQ-module built from the matrices U(t) acting
on copies of M. Use the same convention for V. Then naturally

    Hom_{kQ}(U(M),U(N)) = Hom_K(M,N),
    Hom_{kQ}(V(M),V(N)) = Hom_K(M,N),
    Hom_{kQ}(U(M),V(N)) = Hom_{kQ}(V(M),U(N)) = 0,
    Ext¹_{kQ}(U(M),V(N)) ≅ Hom_k(M,N)^b.                              (1)

The last line is over k, not subject to K-linearity of the b maps.

Here is the calculation. Put

    P=K⊗_k K = k[u,v] localized at the nonzero polynomials
               in either variable separately.

It is a PID, a localization of k(u)[v]. Give H=Hom_k(M,N)
a P-action by u acting through precomposition with t on M and v
through postcomposition with t on N. For lines L,L' from our list,
consider the matrix over P

    δ(f)_a = f_j L_a(u) − L'_a(v) f_i,             a:i→j.

It has Σ_i e_i² columns and Σ_{a:i→j} e_i e_j rows. After acting
on H, its kernel and cokernel compute Hom and Ext¹ of L(M),L'(N)
by the vertexwise splitting of extensions. This includes infinite
spaces since vector-space sequences split.

For distinct lines δ has full column rank over every residue field
of P. Otherwise on the corresponding irreducible curve with both
coordinates nonconstant, or on the whole plane, all maximal
column minors would vanish. Taking closed k-points on the open
where both fibers are stable contradicts §1 by orthogonality.
Thus the matrix is split injective over P with free cokernel
of rank b. Fix columns representing a basis of that cokernel.
Multiplying each by a unit of P we may take all their entries
in k[u,v]. Together with the columns of δ they form a basis.
This proves the cross statements and gives polynomial formulas
for representatives of the extensions.

On the same line the only possible rank drop is at u=v, where
the kernel over K is the scalar identity. There is a single
nonunit Smith factor, and it is associated to u−v. Indeed if
its order were at least two, a kernel generator reducing to the
identity would lift modulo (u−v)². Putting v=u+ε would then
give a first-order intertwiner 1+εf between L(u) and L(u+ε),
contradicting the nonzero tangent class. Thus the kernel on H
is the diagonal identity times the annihilator of u−v in H,
as follows by Smith reduction and reduction of that last column
modulo u−v. This is exactly Hom_K(M,N). All statements in (1)
are natural for K-linear maps, by the chosen matrices over P.

## 3. A ring epimorphism

Given a left R_m-module M take the extension

    0 → V(M) → Y(M) → U(M) → 0

corresponding under (1) to the b entries

    (1_M, x₁,…,x_m,0,…,0).

Use our chosen polynomial representatives for the off-diagonal
arrow blocks. Thus each entry of the representation matrix is
a polynomial in t,x₁,…,x_m, with a monomial u^i v^j acting on
an off-diagonal entry f by t^j f t^i. This gives a homomorphism

    kQ → Mat_l(R_m),                 l=2 Σ_i e_i,

using block vertex projections.

A map Y(M)→Y(N) must preserve V by cross orthogonality. Its two
diagonal maps are K-linear by (1). They lift precisely when
pushforward and pullback of the extensions agree, and the lift
is then unique by cross orthogonality. In the first component
of the extension this forces equality of the diagonal maps.
The next m components force commutation with each x_i. Conversely
an R_m-linear map acts on all copies and respects the polynomial
blocks. Thus the functor on *all* R_m-modules is fully faithful.
This is the ring epimorphism assertion by matrix Morita equivalence.

## 4. Stable approximation

A point of M_k(R_m) is represented by finite tuples (T,X₁,…,X_m)
of varying size n₀, with dim ker(T−a)=o(n₀) for each fixed a,
along an ultrafilter. The limiting profiles of Y on the tuples
give exactly the face map, since the representation matrices are
polynomial. We may avoid any prescribed finite list of eigenvalues
of T at negligible rank cost. Each Jordan block at a forbidden
eigenvalue needs a change of rank at most one to replace its
characteristic polynomial by one with allowed roots, using a cyclic
basis. The number of such blocks is the sum of the corresponding
kernel dimensions. Every fixed polynomial matrix changes rank
by o(n₀) by telescoping products.

First exclude the finitely many parameters outside the good opens
of §1. The representations obtained are semistable of vector
2n₀ e. Indeed the off-diagonal extension always has the two
specified diagonal factors. Triangularizing T filters each of
these by the stable fibers at its eigenvalues. This argument
uses no invariant flags for the x_i.

For any fixed stable S further exclude the finitely many parameters
at which either family is isomorphic to S. Now all the finite
representations constructed have zero Hom to and from S, and this
further exclusion leaves the limiting profile unchanged. This
proves the two-sided vanishing of the stable limit criterion.
It yields stable approximation in every sufficiently large multiple
of d in each neighborhood, including multiples outside 2rℕ.

By the ring epimorphism theorem the image is a closed face of
C(kQ) with the asserted equivalences. Postcomposition with any
ring epimorphism R_m→R gives another ring epimorphism after taking
matrices. Every point arising from R already occurs in the first
face by restriction, so remains a stable limit.
