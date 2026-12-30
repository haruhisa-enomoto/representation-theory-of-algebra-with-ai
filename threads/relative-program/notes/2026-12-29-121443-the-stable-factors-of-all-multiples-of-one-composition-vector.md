# The stable factors of all multiples of one composition vector

Date: 2026-12-29T12:14:43+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Work in finite right modules over a finite-dimensional algebra A
over an algebraically closed field. Write [X] for the vector of
ordinary composition multiplicities. Fix **any** module S. Put

    D(S) = {x : x[S]=0 and x[L]≤0 for every submodule L⊆S}.

Write J(x) for the abelian category of x-semistables. Its simple
objects are called stable. On each nonempty face G of D(S) take
B_G to be the sum without repetitions of the stable factors of S
at a relative-interior point of G. These types are constant there.
For a finite list B write T(B)=Filt Fac B and F(B)=Filt Sub B
for the torsion and torsion-free classes it generates.

## A criterion by stable factors

**Theorem.** The following conditions are equivalent.

1. All the T(B_G) are functorially finite.
2. All the F(B_G) are functorially finite.
3. For every x∈D(S) and integer m>0, every x-semistable Y with
   [Y]=m[S] has the same multiset of stable factors as Sᵐ.
4. For every rational x∈D(S) and integer m>0 there are just
   finitely many such multisets.

Thus in (3) each of these sets consists of one point. Either
finiteness condition on torsion pairs involves only the finitely
many faces of a single rational polyhedral cone. The quantifier
over faces matters in this formulation.

**If the conditions fail, one primitive integral weight θ∈D(S)
gives projective families of arbitrarily large dimension.** For
every r≥1 there are modules U,V and an (r+1)-dimensional subspace
of Ext¹(V,U) with

    θ[V]=1,       0 → U → Y_α → V → 0,
    Y_α∈J(θ),      [Y_α]=b[S]                  for every α≠0.

Here b>0 and U,V may depend on r. In the resulting projective space
of extension classes each multiset of stable factors occurs at only
finitely many points. No moduli construction is required. In
particular, two different multisets at one weight and one multiple
already imply this conclusion, possibly at a different weight.

The positive weight in this conclusion distinguishes a family of
stable factors from a family of extensions with fixed stable factors.

One geometric consequence in the finite case is that for every
module Y of class m[S], the intersection D(S) ∩ D(Y) is a face
of D(S). Indeed take x in the relative interior of the intersection.
By (3), Y is filtered by the stable factors of S there. These
remain semistable throughout the smallest face of D(S) containing
x, so that face is the whole intersection.

## Proof

Pass to the basic algebra and the Serre subcategory on the support
of S, a quotient algebra. This preserves the semistability tests
for all the indicated vectors and enlarges cones back by lineality.
T(B) and F(B) do not change. Their functorial finiteness can be
tested inside this subcategory since a finite generator by quotients
or cogenerator by submodules works in both places. Equivalently use
the largest supported quotient and submodule to factor the respective
approximations. The assertion is immediate for S=0. Hence suppose
S sincere.

Fix x in the relative interior of G. A composition series of S in
J(x) uses precisely a chain of tight submodules, meaning submodules
of x-weight zero. The tight submodules are unchanged in the relative
interior, giving constancy of stable factors. In fact

    D(B_G) = G.                                                     (*)

The factors remain semistable throughout G by the chain. Conversely
if the factors are semistable then S and all its x-tight submodules
are filtered by them and remain semistable, giving all the defining
equalities of G.

Suppose F(B) is functorially finite for B=B_G. In the finite-length
HRS tilt at V={}^⊥B each Bᵢ[1] is simple. For this elementary fact
see [shifted simplicity](2026-12-29-092400-one-filtration-at-a-face-of-the-weight-cone.md#finite-tests-in-a-length-tilt).
Explicitly a nonzero quotient has form Z[1] with Z∈F(B).
Its ordinary map Bᵢ→Z has cokernel in V. A nonzero map Z→Bⱼ
exists and cannot kill that image, so the indices coincide and
the map splits. The complement is zero. Thus the [Bᵢ] are
independent. Assign size zero to these shifted simples and one
to the others in the tilt. This gives an ordinary weight u killing
B and strictly positive on V outside zero, since ordinary objects
of the tilt have no nonzero shifted subobject.

For Y as in (3) take its V-free quotient Q. It belongs to F(B)
and has x-weight ≥0 as a quotient of Y. A filtration by submodules
of individual Bᵢ therefore uses only whole Bᵢ, by stability. But
u[Y]=u[Q]=0, so the torsion radical vanishes. Independence now
gives precisely the required multiset. This proves (2) ⇒ (3).
Dualizing modules and negating the weight proves (1) ⇒ (3).
Certainly (3) ⇒ (4).

Suppose (2) fails on G. Apply the [common-cone theorem](2026-12-29-100121-one-tensor-test-by-equality-of-composition-vectors.md#producing-a-pencil-with-the-prescribed-class)
to B=B_G. Its summands are stable on the relative interior of
their common cone by (*), B is sincere and {}^⊥B fails functorial
finiteness. There is a weight in G admitting a pencil with
positive-weight quotient and semistable middle terms of class c[B].
Enlarge the kernel and every middle term by the same direct sum of
factors of S to make their class c[S]. This retains the pencil
and the weight of the quotient. Failure of (1) works by duality.

Use the [extreme ray of the simultaneous semistability cone](2026-12-29-100121-one-tensor-test-by-equality-of-composition-vectors.md#two-elementary-observations-about-the-cone)
of S and all these middle terms. To recall the argument, the cone
is rational polyhedral since there are finitely many submodule
vectors, and pointed by sincerity. Take a primitive extreme ray θ
still positive on the quotient. The class [S] is interior in the
hyperplane θ=0 to the cone of classes of J(θ). Indeed any functional
nonnegative there and zero on S must kill all the middle terms
by proportionality. Thus it kills their tight submodules and those
of S by additivity and the signs on the complementary quotients.
These equalities determine the ray up to scale. The assertion
follows by separation.

The [pencil criterion](2026-12-29-095710-infinite-length-and-pencils-of-semistable-extensions.md)
now gives the displayed families. In detail, the tilt at θ has
infinite length and its length quotient by J(θ)[1] has a single
simple of multiplicity function θ. The latter follows since the
semistable classes span the hyperplane, using the ordinary lattice
modulo the semistable classes. The endomorphism ring of the simple
is infinite-dimensional, so take r+1 independent maps between
representatives of the two signs and common denominators. This
gives the extensions with θ[V]=1. The middle terms have one common
class. Subtract a small rational multiple of this class from [S]
and clear denominators, using interiority. Thus we can again add
a fixed semistable to every kernel and middle term to obtain
precisely b[S].

## A determinant on the projective space of extensions

Use disjoint left projectives of difference θ in tensor coordinates
and let d range over maps of their n-fold sums. Choose n sufficiently
large for the [incidence bound](2026-12-29-095710-lemma-two-by-a-pencil-of-extensions-and-a-trace.md#3-the-operator-on-a-general-presentation)
for the common dimension of the middle terms. Then for each α≠0,

    F_α(d) = det(Y_α ⊗ d)

is a nonzero polynomial in d. Its projective class depends only on
the multiset of stable factors. Indeed filtration makes the map
block triangular with square diagonal blocks, and changes of bases
give scalar factors independent of d.

Choose fixed vector space splittings at the vertices for the
extensions. For instance take representatives of a basis with
off-diagonal arrow entries and use their linear combinations,
which implement addition of extensions. Then the diagonal blocks
of Y_α ⊗ d are U ⊗ d and V ⊗ d. Only the upper-right block depends
on α, linearly. Its contribution to every nonzero determinant term
is exactly n entries since θ[V]=1. Thus the coefficients of F_α
as a polynomial in d are homogeneous of degree n in α with no
common projective zero.

These coefficients define a morphism on projective r-space with
finite fibers. Indeed a hyperplane avoiding one image point pulls
back to a hypersurface of positive degree disjoint from the fiber.
A positive-dimensional closed projective subset must meet every
such hypersurface. This proves the assertion on multisets and
excludes (4), completing the proof.

For comparison with the [hereditary subcategory](2026-12-29-120620-a-thick-hereditary-subcategory-with-no-rigid-objects.md),
at r=1 and at a d acyclic on one chosen middle term the same
determinant measures invertibility of the connecting map
K(V)→C(U). After normalization it is the characteristic polynomial
of the ratio of the two connecting maps. Thus the varying stable
factors and the operator on the opposite modules come from one
incidence condition.
