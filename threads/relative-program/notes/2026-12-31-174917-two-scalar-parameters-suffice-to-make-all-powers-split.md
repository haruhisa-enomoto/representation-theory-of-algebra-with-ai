# Two scalar parameters suffice to make all powers split

Date: 2026-12-31T17:49:17+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let k be algebraically closed of arbitrary characteristic. We give
an alternative to the general presentation in the
[proof using one simple object](2026-12-31-121313-how-one-simple-object-supplies-the-closed-families-in-a-one-sided-hull.md).
The construction works for any finite-dimensional algebra. Only
the two commuting variables s,t occur, irrespective of the size of
the projectives and the number of independent choices wanted.
We use the function field k(s,t). No algebra of generic matrices or
calculation at a matrix of independent indeterminates is needed.

## 1. Moving one map in two parameters

Fix a prime p ≡ 3 modulo 4 different from the characteristic.
Use a finite-dimensional k-linear space of arrows P → Q in an
additive k-linear category. Consider any nonempty open subset of
the space of maps Pᵖ → Qᵖ stable under simultaneous changes of
basis among the p copies. Suppose on this subset we have

* a rank-p vector bundle E with linear identifications under these
  changes of basis, respecting composition, with a scalar c acting
  by c on the fiber,
* a regular endomorphism z of E respecting the identifications.

For example E may be a cokernel of fixed size, with identifications
induced by changing the copies of the presentation. Direct sums of
bundles are not needed.

**Lemma.** Through any point d₀ at which z is nonscalar there is
a Laurent polynomial family d(s,t), with d(1,1)=d₀, on which
the characteristic polynomial of z is irreducible and separable
over k(s,t). Finitely many such families may use the same s,t.

Fix a primitive p-th root ζ. On a basis eⱼ indexed by ℤ/p take

    U eⱼ = eⱼ₊₁,      V eⱼ = ζʲ eⱼ,       F eⱼ = Σᵢ ζⁱʲ eᵢ.

We have VU=ζUV, FUF⁻¹=V and FVF⁻¹=U⁻¹.
Indeed F² sends eⱼ to p e₋ⱼ. Act on the two-dimensional
torus by

    a(s,t)=(ζs,t),       b(s,t)=(s,ζt),      c(s,t)=(t⁻¹,s).

These transformations generate G=(ℤ/p)² ⋊ ℤ/4 with the last
factor acting by a quarter-turn. They act on arrows by simultaneous
changes of basis U,V,F, respectively. The scalar discrepancy
disappears on arrows. On E it acts by the indicated scalar.

Choose a torus point with free G-orbit, possible by avoiding
the finitely many proper fixed point sets. Interpolate d₀ there
equivariantly. Indeed choose a Laurent polynomial h equal to one
there and zero elsewhere on the orbit, and use

    d(x) = Σ_{g∈G} h(g⁻¹x) g d₀.

This works even if char k = 2. We can translate the base to
place the specified point at (1,1) after the argument.

Over K=k(s,t) there is no nonzero proper subspace of the fiber
invariant under the semilinear lifts of a,b. Otherwise its top
exterior power would have a basis vector v transformed into
r v and u v for r,u∈K*. The commutator on this line is ζ to
the power ±dim of the subspace. This is impossible. Indeed the
ratio of the two products of coefficients has leading coefficient
one. To see this take the lowest Laurent term, first in t then in
s, writing

    r ~ r₀ sⁱ tʲ,       u ~ u₀ sˡ tᵐ.

Each lift has p-th power one, so the product of the p translates
of each coefficient equals one. Translation by a,b preserves
both exponents, forcing i=j=l=m=0. Thus it also preserves the
leading coefficients of r,u, proving the assertion.

Consider the distinct monic irreducible factors over K of the
characteristic polynomial. G acts on these factors since it
preserves z. The sum of their kernels evaluated on z is nonzero
and invariant, hence the whole space. These kernels form a direct
sum by coprimality. The translation subgroup must act transitively
on the factors by the same argument applied to one orbit.
If the number of factors exceeds one it must be p. The kernel
of the translation action on them is then a line in (ℤ/p)²,
since this transitive group is abelian. This line is invariant
under c, impossible since −1 has no square root modulo p.

Thus one irreducible polynomial annihilates z. Its degree divides
p, and cannot be one by the nonscalar value at the given point.
This proves irreducibility and also separability since p differs
from the characteristic.

## 2. Ordinary module quotients

Let A be any finite-dimensional k-algebra. For a fixed finite
right module H allow left modules M admitting a projective
presentation f with H ⊗ f invertible. Allow arbitrary direct
sums of finite projectives for the two terms. Fix a finite
right module U and assume that on these allowed modules

    E = U ⊗ −    detects isomorphisms and has a natural operator z.

Assume this also after scalar extension, with the data respecting
scalar extension and sums. Suppose P,Q are finite left projectives,
and for the prime p of §1 on a nonempty open of maps d:Pᵖ→Qᵖ,

* the cokernel N is allowed by d,
* E(N) has dimension p with z regular in local bases,
* z is nonscalar at some point.

Use the union of the basis translates of the open. The
identifications on E are induced by those on N, so §1 applies.

**Conclusion.** For any q we can choose q such presentations
over k with pairwise disjoint spectra such that every surjection
from any mixed finite sum of their cokernels, with arbitrary
multiplicities, to an allowed module splits. In particular there
are q distinct indecomposable summands with this property.

First from §1 take q points with disjoint spectra, nonscalar
and with no repeated eigenvalues. Indeed any specified scalar is
excluded on a nonempty open by irreducibility. Reapply §1
through these points, using just the same two variables for
all families. The characteristic polynomials over K are pairwise
coprime by specialization at (1,1). Write Nᵢ for the moving
modules and N for their sum.

For clarity we include the [localization argument](2026-12-29-143329-splitting-all-powers-by-localization-at-the-generic-point.md).
Over K, for any surjection N ⊗ₖ D → M with M allowed (use K
in place of k throughout this assertion), the map on E is a
surjection from a sum of simple K[z]-modules. Some coordinate
subsum maps isomorphically onto E(M), by taking a maximal
independent collection of nonzero images. That subsum of modules
therefore maps isomorphically onto M. In particular the
surjection splits. This holds even with infinite multiplicities.

Work on a principal open of the torus with coordinate ring R
where N and E(N) have bases and the spectrum on E(N) is simple.
If nonsplit surjections as above exist at a dense set of points
x, choose one πₓ at each such x. Let Bₓ be a maximal direct
summand in its kernel and Cₓ a complement in the source. Write
eₓ for the projection onto Cₓ. Then

    E(eₓ) ker E(πₓ) ≠ 0,      πₓ h = 0 ⇒ E(eₓ h) = 0                (1)

for all maps h from Nₓ to the source. The first follows from
detection since the restriction to Cₓ is surjective and cannot
be an isomorphism. Each coordinate of eₓ h in End(Nₓ) is
nilpotent. An invertible Fitting part would give a further
summand in Cₓ killed by πₓ. Nilpotents commute after E with
a simple-spectrum operator and thus act as zero.

Apply the exact operation K ⊗_R ∏ₓ to these surjections, their
source projections and presentations of their targets. In the
product R acts by evaluation. The source becomes a sum of copies
of N over K, since a fixed finite basis pulls out of the product.
The target remains allowed since there are only finitely many
projective types, and tensoring with finite right modules commutes
with the operation. The first assertion in (1) survives by choosing
a nonzero witness at every x. No nonzero element of R annihilates
the family. The second survives since maps from the finite N and
their vanishing under π are given by finitely many linear
equations in bases, and the action on E uses a fixed finite
tensor. More explicitly, the product and localization of maps
out of Nₓ give all maps out of N over K by these equations.
All the zero identities therefore persist.

This contradicts splitting over K. Indeed project onto the kernel
of π and compose with the coordinate inclusions of N. Their
images under E span ker E(π), contrary to (1). Thus a nonempty
open gives the conclusion over k. For individual summands, add
complements and map them to zero. Disjoint spectra exclude common
nonzero summands since E detects isomorphisms.

## 3. Application to the one-sided hull

Use the finite tests W,H, the two extensions, and the projective
terms of [§§2–4 of the earlier construction](2026-12-31-121313-how-one-simple-object-supplies-the-closed-families-in-a-one-sided-hull.md).
H is denoted Y there. The [elementary maximum-rank argument](2026-12-31-123619-a-perpendicular-category-in-which-admissible-submodules-split.md#1-a-rank-argument-over-the-ground-field)
applies to tensor evaluation with any finite right module by
projective duality. That argument for linear spaces of maps has
no heredity hypothesis. Hence all fixed injectivity tests are
attainable at every sufficiently large size, with the tests
of equal dimensions then bijective.

Take one passing map at some size and one eigenvalue λ. Append
a passing map avoiding λ at any sufficiently large size. Such
a choice is possible since testing one further middle term makes
z−λ invertible. These sums have nonscalar operator. There are
arbitrarily large primes as in §1, by taking prime divisors of
four times a product of the previously used primes minus one.
One fixed such p now suffices for all q.

Every quotient satisfying the original W-injectivity condition is
allowed in §2 because [H] is the class of a submodule of a power
of W. The same source and target dimensions then give bijectivity
on H from surjectivity on H and injectivity on that submodule.
The bound p dim Q on the lengths is independent of q. Thus
[returning by first terms](2026-12-29-090404-inflation-sources-as-ordinary-module-quotients.md)
gives the required arbitrarily long lists in the hull.

## Canonical implications

For arbitrary finite-dimensional input the splitting step can use
two scalar parameters, including in finite characteristic. This
replacement alone leaves the earlier choice of the initial tests
by stability theory unchanged.
