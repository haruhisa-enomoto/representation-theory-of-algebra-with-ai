# Which finite complexes occur at the derived boundary?

Date: 2026-12-20T17:04:36+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let A be a finite-dimensional algebra over a field k. Use the
[derived profiles](./2026-12-20-165942-the-face-of-module-profiles-in-derived-rank-space.md) on D=Dᵇ(mod A), with T=per A
as tests and total cohomology as mass. Say Z is perfect if it
has a bounded projective representative and dually call it
of finite injective dimension if it has a bounded injective
representative. For modules these are the usual finite dimension
conditions.

**Theorem.** For any nonzero indecomposable Z∈D,

    r_Z ∈ ∂ᵈ(A)   ⇔   Z is not perfect or has infinite injective dimension.

In every positive instance one can use indecomposables whose
cohomological amplitudes go to infinity. Otherwise a single
coherent test detects the multiplicity of all shifts of Z.
The finite indecomposable profiles up to shift are distinct
extreme points. Thus isolation among indecomposable profiles
is exactly simultaneous finiteness of the two dimensions.
In particular finite global dimension is equivalent to the
derived boundary missing all finite indecomposable module points.

## 1. The isolated case

Suppose both dimensions are finite. Write Z=νP with P perfect
using termwise Nakayama equivalence on a bounded injective
representative. For every X∈D we have the natural pairing

    Hom_D(X,Z) ≅ D_k Hom_D(P,X)

by projective-injective duality of complexes. Choose a nonzero
linear form on the residue division ring Δ of End_D(Z).
Let u:P→Z correspond to its pullback on End_D(Z). This is a
map of perfects. The resulting map B_Z→B_P on representables
has image on X given by the pairing of f:Z→X with g:X→Z
through that linear form applied to gf. It vanishes on every
indecomposable different from Z, and has rank dim_k Δ at Z:
multiplication paired with a nonzero functional is nondegenerate
on a division algebra. This is the usual almost-vanishing map
calculation in a form directly seen by perfect tests.

Thus the size of this image on r_X is dim_k Δ times the total
multiplicity of shifts of Z in X divided by |X|. It vanishes
on ∂ᵈ(A) and isolates r_Z among indecomposable profiles.

## 2. The nonperfect case

Suppose Z is not perfect. If Hom_D(Z,Z[n])≠0 for arbitrarily
large n, use nonzero such maps as the connecting maps of triangles

    Z → X_n → Z[1−n] → Z[1].

For n large the two end objects have disjoint cohomological
ranges, with a gap. This is the ordinary truncation triangle
of X_n at a cut in that gap. An idempotent on X_n induces
idempotents on the ends, each zero or one, and they must
agree by the nonzero connecting map. An idempotent zero on all
cohomology is zero by splitting it in D. Thus X_n is
indecomposable. Its mass is 2|Z|, and on any fixed perfect
test the two shifted contributions eventually add exactly by
the finite range of Hom from that test. Hence r_{X_n}→r_Z.

It remains to treat the case Hom_D(Z,Z[n])=0 for all sufficiently
large n. There is a simple module S with Hom_D(Z,S[n])≠0 for
arbitrarily large n, using the infinite minimal projective
resolution and the finite list of simples. Take positive
integers n_i from this set, all large and sufficiently far
apart that the Z[1−n_i] are pairwise Hom-orthogonal in degree
zero. This uses the assumed vanishing and boundedness in the
other direction. Put them all in cohomological degrees at least
two. Form triangles

    S → X_m → ⊕_{i=1}^m Z[1−n_i] → S[1]

with every component of the connecting map nonzero. These
again are truncation triangles. An idempotent is diagonal on
the right by orthogonality, and its scalar idempotent choice on
each summand must agree with the one on S. This proves
indecomposability. The mass is |S|+m|Z|. By the triangle
inequalities the difference between the unnormalized value
on X_m and m times that on Z is bounded on each perfect test
by the unnormalized value on S. The single extra summand
therefore suffices regardless of the sizes of the available
extension spaces.

## 3. Infinite injective dimension

If Z has infinite injective dimension and arbitrarily distant
self-maps, use the first construction of §2. Otherwise choose a
simple S with Hom_D(S,Z[n]) nonzero for arbitrarily large n
by a minimal injective resolution. Use widely separated shifts
and a triangle

    ⊕_{i=1}^m Z[n_i−1] → X_m → S → ⊕_{i=1}^m Z[n_i]

with all components nonzero. The left summands lie sufficiently
far in negative degrees. The same idempotent and size arguments
give the result. This direct dual construction still uses
perfect tests on the original side.

An algebra of infinite global dimension has a simple of infinite
projective dimension, proving the global dimension assertion.
For example over the dual numbers the simple already belongs
to the derived boundary, although the ordinary module boundary
is empty.

## 4. The tests at a finite family

Here is the separation and extremality argument, including what
these profiles retain categorically. Take finitely many nonzero
indecomposables Z_i distinct up to shift and a positive combination
r of their profiles. Let ℰ be the k-linear category with objects
Z_i[n] for all i,n, with the actual derived Hom spaces. Then

    Dᵈ_r ≃ finite-dimensional covariant representations of ℰ,          (1)

where finite-dimensional means finite total dimension. For one
Z this says finite-dimensional graded modules over the graded
endomorphism algebra, with the composition convention that
f:Z→Z[p] acts from degree n to n+p by f[n]. In general the
same convention uses the graded endomorphisms of ⊕ Z_i and its
summand idempotents. The equivalence remembers the shift and
the individual evaluations.

To see this, restrict coherent tests from perfects to ℰ by
extended evaluation. It is exact and finite-dimensional since
Hom from a fixed perfect has finite range into each Z_i.
Its kernel is precisely the zero category defining Dᵈ_r.
We first show that every subrepresentation of a restriction
is realized by a subobject of the test.

Let x∈G(Z_i[n]). Lift x to G(P) along a map P→Z_i[n] with P
a sufficiently long brutal truncation from below of a bounded-above
projective resolution. This is possible by a presentation of G,
since Hom from a fixed perfect into P agrees with Hom into the
object once the cone is sufficiently far below. Moreover we may
require

    Hom_D(Z_i[n],Y) → Hom_D(P,Y)

to be an isomorphism simultaneously on the finite support of G
in ℰ, now by vanishing from that low cone and its adjacent shift
into the bounded targets. The image of B_P→G from the lifted
element therefore restricts to precisely the subrepresentation
generated by x. Sums for finitely many generators give the
assertion. Graphs give fullness in the Serre quotient.

For essential surjectivity let J be a finite set of objects
of ℰ. Representations supported on J are modules on J killing
all composites through objects outside J. For each X∈J realize
the corresponding quotient of Hom_D(X,−) by such factorizations
on J, extended by zero elsewhere. Choose P→X as above inducing
isomorphisms into all targets in J and also all Y∈ℰ with a
nonzero map to some object in J. The latter is possible even
if this set is infinite: all such Y have a common lower bound
on their cohomological degrees, by boundedness of the Z_i,
the finite list of types and the absence of maps from complexes
strictly below a target. Take B_P and divide its restriction
by the subrepresentation generated off J, using the subobject
result. The imposed relations on J are precisely the required
composites, since only the additional Y just considered can
contribute. This realizes the quotient representable. Their
finite sums generate all modules supported on J by quotients,
proving (1).

The simple representations are one at each vertex with its
residue division ring. Indeed restrict to the finite support
and use the semisimple quotient of the endomorphism algebra
of a finite sum of pairwise distinct indecomposables. Factoring
through other vertices never kills a diagonal identity.
Every object has finite length. Consequently the normalized
nonnegative shift-invariant sizes vanishing on the kernel of
this restriction form exactly the finite simplex on the r_{Z_i}:
one weight per shift orbit of simples, and the indicated sizes
test those orbits independently. Thus even among all such ranks
the simplex is a face. This proves the asserted separation and
extremality.

## 5. The convex hull at infinity

The closed convex hull of ∂ᵈ(A) is the face of Cᵈ(A) cut out
by all the multiplicity tests of §1. Indeed the closure of the
indecomposable profiles consists of the finite profiles of
indecomposables and the boundary, by compactness and escape.
The only points outside the boundary there are the isolated
ones of §1 by §§2–4. Any continuous linear functional bounded
by b on the boundary is bounded by b+ε away from finitely many
of those isolated points. In approximating convex combinations
their weights go to zero if the multiplicity tests vanish.
Separation proves the assertion, with the empty-boundary case
following from finiteness of the compact discrete space.

Its intersection with the module face therefore corresponds
to the profiles in C(A) with zero finite summand weights at all
indecomposable modules of both finite projective and finite
injective dimension. In finite global dimension this is exactly
the usual closed convex hull of the module boundary. For
self-injective A it allows every nonprojective module.
