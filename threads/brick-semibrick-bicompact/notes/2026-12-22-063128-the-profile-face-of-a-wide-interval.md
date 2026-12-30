# The profile face of a wide interval

Date: 2026-12-22T06:31:28+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be E-finite over any field and J=[a,b] any wide interval
of tors A with W=b∩a^⊥. Write C(A) for the compact convex
space of normalized module profiles, h_M(X)=hom(X,M)/|M|
where |M|=dimₖ M, with outgoing coordinates h_Mᵒ(X).
The face

    B(J) = { h∈C(A) : h(a)=0=hᵒ(b^⊥) }

contains the finite profiles h_M of W. Let C(W;A) be the
closure of these. Also write C_t=B([t,t]) and use
[the profile joins](2026-12-22-062053-orthogonal-products-and-convex-joins-of-profiles-at-infinity.md)
C_t=∗_{I∈F(t)} C_I where C_I=⋂_{v∈I} C_v, and F(t)
indexes the maximal intervals through t avoiding functorially
finite torsion classes. The two operations B(I) and C_I
use the endpoints in opposite orders.

## The decomposition

There is a canonical convex join, omitting empty terms,

    B(J) = C(W;A) ∗ C_b = C(W;A) ∗ ( ∗_{I∈F(b)} C_I ).           (1)

The first term is affinely the profile space of W normalized
by ambient dimension. The second is also C_a. In particular
the first term alone suffices exactly when b is functorially
finite. At each h∈B(J) both the definable category 𝒵_h
cut out by the zero coherent tests of h and the category
𝒟_h of coherent tests modulo these tests are the products
of the corresponding categories of its positive-mass terms.
Different terms are orthogonal in both directions for ordinary
Hom and Ext¹, and in all degrees for pure extensions.

The mass of the first term on h is the limiting dimension
fraction of τ_{tors W} M as h_M→h. The other is the fraction
of τ_{{}^⊥W} M, using the torsion classes of finite modules
and extending radicals to arbitrary modules by generation.
The sum of the two inclusions into M has kernel and cokernel of
dimension o(|M|). In particular, to recover the two profiles
one can apply these fixed radicals to any approximating family,
and renormalize the pieces of nonvanishing limiting mass.

For the [numerical intervals](2026-12-22-063043-wide-intervals-and-multiplicities-of-simples-in-the-tilted-heart.md) given by a real
weight θ, (1) describes exactly the limits of families satisfying

    2 max_{N⊆M} θ[N] − θ[M] = o(|M|).

Indeed the [zero-deficit formula](2026-12-21-233452-hom-at-a-weakly-separated-torsion-pair.md#the-zero-set-of-the-support-deficit)
identifies this condition with tending to B(J). The finite
profiles on that face come from the ordinary semistables, but
even their closure can miss a whole complementary face.

## Proof

Use the module M(h) over the ring of matrices modulo negligible
rank, realizing sizes and detecting the vanishing of coherent
tests as in the profile joins above. For any N∈𝒵_h, in
particular M(h), we have

    Hom(a,N)=0=Hom(N,b^⊥)

on finite tests. Let L=τ_b N. Then L∈(Gen b)∩a^⊥=Ind W by
[the wide interval correspondence](2026-12-22-013133-serre-subcategories-at-a-tilt-and-wide-intervals-through-a-torsion-class.md).
It therefore equals τ_{tors W} N. The quotient Q=N/L lies
in the core D(b), since the outgoing vanishing passes to the
quotient and the incoming b-test vanishes by construction.
Both operations on N can be taken coherent, by functorial
finiteness of tors W.

On M(h) the unnormalized profiles of L and Q are obtained
by composing tests with these operations. Each lies in the
closed cone of profiles by taking finite approximations. The
normalized profile g of Q, if of positive mass, lies in C_b
by the tests just checked. On every N∈𝒵_h the quotient Q
then lies in 𝒵_g by composition, and is zero in case of zero
mass. For L the positive-mass profile belongs to C(W;A).
Indeed the right adjoint to inclusion of W followed by inclusion
has coherent underlying functor and its counit is an isomorphism
on Ind W. Thus on the finite approximants to L the counit has
kernel and cokernel of negligible size, so we can replace them
by objects of W. The right adjoint here is realized by Hom from
a finite projective generator of W with its natural action.
The same formula shows that all W-profile coordinates are
recovered from the ambient ones by restriction, and conversely
all ambient coordinates restrict to coherent tests on W by
the finite exact inclusion. This proves the assertion about
normalization. On 𝒵_h we again have L in the category of its
positive-mass profile or L=0.

By [the endpoint assertion for components](2026-12-22-033932-hasse-components-of-all-torsion-classes-and-links-of-infinite-semibricks.md#covers-and-paths),
F(a)=F(b) and W⊆W_I for each I in that family. By the profile
joins and their extension vanishing, Q is orthogonal to Ind W
for Hom and Ext¹ in both directions and for all pure extensions.
Hence N=L⊕Q canonically. The second summand equals τ_{{}^⊥W} N.
In fact that radical kills Ind W by a finite cogenerator, and
on 𝒵_g it takes each component for I because it contains
{}^⊥W_I. These facts give the same projections on profiles
from either side of (1), by applying them to M(h) with its
commuting right action. They prove both uniqueness and the
formula for the masses. Conversely both sides of the join
are contained in B(J) by the tests, so convexity gives (1).

The product assertions follow as for the profile joins.
Explicitly the sum of the radical inclusions is an isomorphism
on 𝒵_h, giving the first product. For the second, precompose
the tests of the factors with the radicals and take their sum.
This inverts the tuple of quotient maps by evaluating on the
rank modules of h and of the positive-mass terms. Evaluating
also the kernel and cokernel tests of the sum map proves the
approximation assertions.
