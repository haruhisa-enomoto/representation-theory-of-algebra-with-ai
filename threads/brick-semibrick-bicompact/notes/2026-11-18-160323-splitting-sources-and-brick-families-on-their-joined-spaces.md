# Splitting sources and brick families on their joined spaces

Date: 2026-11-18T16:03:23+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Let A be obtained from a finite-dimensional algebra B over an
algebraically closed field by adjoining independent sources s. Write
M_s for the old module in the radical of the new projective and
choose a direct-sum decomposition M_s=⊕ₐ Mₛₐ. Replace s by separate
sources (s,a) with radicals Mₛₐ. Denote the resulting algebra by C.
The summands may overlap in support and need not be indecomposable.
An isolated source can be kept as a single source with zero radical.
The dual statements apply to sinks.

## Morphisms after joining the sources

Use covariant quiver representations. An A-module consists of an
old B-module Y, source spaces T_s, and maps

    T_s → Hom_B(M_s,Y) = ⊕ₐ Hom_B(Mₛₐ,Y).

The joint kernel at a source splits off as copies of its simple
module, since no arrow enters it. Omit these simple summands.
Write Uₛₐ for the image in the a-th factor. An A-module now gives
a C-module V with old module Y and source inclusions
Uₛₐ→Hom_B(Mₛₐ,Y), together with one subspace

    L_s ⊆ ⊕ₐ Uₛₐ

projecting onto every individual Uₛₐ. Conversely these data give
an A-module with T_s=L_s. A map to (V′,L′) is exactly a C-map
h:V→V′ with (⊕ₐ hₛₐ)L_s ⊆ L′_s. Indeed the old map Y→Y′ determines
the maps on the images, and its restriction to the indicated
subspace determines the map at the joined source. This identifies
Hom spaces, including their compositions.

Taking L_s to be the whole sum gives a fully faithful functor on the
C-modules with no split-source simple summand. It adds the source
dimensions within each group and preserves each old dimension.
Thus every infinite family of C-bricks of one dimension vector
gives such a family of A-bricks. Source simples can be discarded
from an infinite family.

There is a second way to get a family. Suppose even one C-brick V
has nonzero spaces at two different copies (s,a),(s,b) of the same
source. Choose nonzero functionals f on the first and g on the
second. At s take L_s(λ)=ker(f+λg), extending both functionals by
zero on the other summands. Take the full space elsewhere. For every
λ in kˣ all individual projections are surjective. Since V is a
brick, a morphism from the module for λ to the one for μ must be a
scalar carrying the first hyperplane into the second. These are
distinct hyperplanes of the same dimension for λ≠μ. This gives an
explicit infinite semibrick of one ordinary dimension vector.

For a base B with simply connected components, choose all the
indecomposable summands of the M_s separately. Each new source in C
has at most one piece, so C has simply connected components by the
[separated extension argument](2026-11-18-160232-source-extensions-of-simply-connected-algebras-and-cycles-in-the-cover.md#a-single-source-over-a-simply-connected-base).
If A has only finitely many bricks of each dimension vector, C is
representation-finite. Otherwise a convex critical subcategory of C
gives a fixed-vector family, which the full-space functor transfers.
Moreover C is representation-directed, and every one of its
indecomposables is supported on at most one copy of each original s,
by the hyperplane construction. All split-source simples also satisfy
this last condition.

## A finite semibrick of split modules

Fix pairwise Hom-orthogonal C-bricks V₁,…,Vₙ, omitting split-source
simple summands. Consider all A-modules for which the C-module
recovered from the projections belongs to add(V₁,…,Vₙ). In this
subcategory either there are finitely many bricks altogether or
there are infinitely many bricks of one ordinary dimension vector.
There is a quadratic test for the two alternatives.

Put dᵢₛₐ=dim Vᵢ(s,a) and dᵢₛ=Σₐ dᵢₛₐ. Use a bipartite quiver Q with
dᵢₛ arrows from s to i. With mᵢ copies of Vᵢ and source dimension
t_s, frames for L_s are precisely the arrow matrices of Q. The
combined map from k^{t_s} must be injective and the projection to
each piece must be surjective. For a fixed tuple these are open
conditions on the affine quiver representation space. They are
simultaneously achievable precisely on the closed rational cone K
given by nonnegativity and

    Σᵢ dᵢₛₐ mᵢ ≤ t_s ≤ Σᵢ dᵢₛ mᵢ        for every s,a.

Indeed each required matrix is generic of the indicated rectangular
size, and nonempty open sets meet in an irreducible affine space.
The Hom formula above identifies all morphisms with Q-morphisms
because the maps between the split modules are exactly arbitrary
multiplicity matrices at each i. The frame conditions pass to each
direct summand of a Q-representation, since its combined and
projected matrices then split as direct sums. Each tuple determines
one ordinary A-dimension vector.

Write

    q(m,t) = Σᵢ mᵢ² + Σₛ t_s² − Σᵢₛ dᵢₛ mᵢ t_s.

If q≤0 at a nonzero integral point of K, take a general representation
at that point in the open frame locus. Its canonical decomposition
has Schur summands with pairwise zero first extensions between
distinct summand positions. If all summands were real Schur roots,
the representation would be rigid and its Euler value would be its
positive endomorphism dimension. Thus some summand is a brick with
q≤0 and satisfies the frame conditions. At its dimension the open
brick locus intersects the frame locus. Every brick orbit there has
positive codimension 1−q. Infinitely many such orbits give infinitely
many nonisomorphic A-bricks of one vector. We used
[Kac's canonical decomposition, as recalled and applied by Derksen–Weyman, Theorem 1](https://doi.org/10.1023/A:1020007100426).

If q is positive on every nonzero integral point of K, then
q(x)≥c‖x‖² on K for some c>0. For completeness, rational points
are dense and q is homogeneous, so q≥0 on K. A nonzero zero z in
the relative interior of its minimal face would be a local minimum
on the rational span of that face. The restricted bilinear form
therefore annihilates z against that entire span. Its kernel is
rational and has rational points arbitrarily close to z in the
same relative interior, a contradiction after clearing denominators.
Compactness on the unit sphere gives c. For every brick the hereditary
Euler formula gives q≤1. Its tuple is now bounded. At any tuple
supporting a brick we have q=1, and the brick orbit is open in the
irreducible affine representation space, hence unique. This proves
the dichotomy, including the finite conclusion.

## Nonzero maps between frequently occurring split summands

The same calculation constrains assemblies from any finite list
of pairwise nonisomorphic indecomposable C-modules Vᵢ with no
split-source simple summands. Let mᵢ,t_s be as above, x=(m,t), and put

    r(m) = Σᵢⱼ mᵢ mⱼ dim Hom_C(Vᵢ,Vⱼ) − Σᵢ mᵢ².

This is the dimension of the radical of the endomorphism algebra
of ⊕ᵢ Vᵢ^{mᵢ}. If A has only finitely many bricks in each dimension
vector, there exist ε>0 and N for this list such that every brick
assembled from it with ‖x‖≥N satisfies r(m)≥ε‖x‖².

Indeed the same affine frame space now has the larger change-of-bases
group Aut_C(⊕ᵢ Vᵢ^{mᵢ}) × ∏ₛ GL(t_s). A brick has scalar stabilizer
by the Hom formula. The brick condition is open since its
endomorphisms solve linear equations with the frames as coefficients.
If any brick occurs, finiteness in this dimension vector makes its
orbit open. Indeed all brick orbits have the same dimension and
finitely many must cover the nonempty open brick locus. Thus

    q(x) + r(m) = 1.

If the stated estimate failed, normalize an unbounded sequence of
brick tuples to have norm one and pass to a limit z in K. We obtain
q(z)=0 and r(z_m)=0. The coefficients of r are nonnegative. Hence
the indices with positive limiting multiplicity form a semibrick
of split modules. Restrict K to these indices, leaving the t_s
coordinates. The same rational-face argument supplies a nonzero
integral point with q≤0 in the restricted cone, and the semibrick
construction gives a fixed-vector infinite family. This proves the
estimate. For representation-finite C one may use its entire list.
Consequently an unbounded sequence in the unresolved case must
involve non-scalar maps among split summands of positive limiting
multiplicity.
