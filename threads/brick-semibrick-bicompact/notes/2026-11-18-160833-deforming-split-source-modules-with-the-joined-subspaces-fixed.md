# Deforming split-source modules with the joined subspaces fixed

Date: 2026-11-18T16:08:33+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Use the [description of source splitting](2026-11-18-160323-splitting-sources-and-brick-families-on-their-joined-spaces.md#morphisms-after-joining-the-sources).
A brick X other than a simple at an adjoined source recovers a module
V over the split algebra C and subspaces L_s⊆⊕ₐ V(s,a) projecting
onto each V(s,a). Work over an algebraically closed field.

## Deforming V

If the orbit of V is not open in its ordinary representation
variety, A has infinitely many bricks of the dimension vector of X.
If X is θ-stable, infinitely many can be chosen θ-stable for that
same θ.

Fix all vertex spaces of V and the indicated L_s with bases. The
C-modules on these spaces with no split-source simple summands
form an open set. This asks that the arrow matrices leaving each
split source have zero joint kernel. Keep all the old matrices and
precompose the matrices leaving each split source with the projection
from L_s to its source space. This defines a regular map from the
open set to the ordinary representation variety of A of vector
dim X. For arbitrary decompositions of the source radicals, choose
once the arrow generators adapted to the direct summands. Relations
are respected by the module description. Each image recovers its
original C-module, since the projections from L_s are surjective.

In a fixed dimension vector the brick locus is open. If it contains
only finitely many orbits, each orbit is open in that locus. Indeed
every brick orbit has the same dimension and every orbit in the
boundary of an orbit has strictly smaller dimension. With finitely
many orbits each is then both closed and open in the brick locus.
The same argument works in the θ-stable locus, which is open and
consists of bricks. If the claimed family did not exist, the
preimage of the orbit of X would be an open neighborhood of V.
Recovery puts this neighborhood in the orbit of V. Translating it
by changes of bases makes the entire orbit open.

In particular, if two distinct summand positions of V carry
indecomposables U,W with Ext¹_C(U,W)≠0, there is such a fixed-vector
family. Take a nonsplit extension and scale its off-diagonal arrow
matrices by a parameter. At zero this gives U⊕W. Away from zero it
gives the fixed nonsplit middle term E. This term cannot be
isomorphic to U⊕W, since equality of the dimensions of Hom(U,−)
would force the identity of U to lift along E→U. Add the other
summands unchanged. By Krull–Schmidt the orbit of V misses the
punctured parameter line and cannot be open. This also treats two
copies of the same indecomposable with a nonzero self-extension.

In a brick-discrete source extension over simply connected components,
separating the radicals into indecomposables gives a representation-
directed C by Claim 116. Every indecomposable of C has zero first
self-extension. Indeed a nonzero self-extension would give a
nonzero map to its Auslander–Reiten translate and hence a cycle
through its almost split sequence. Thus the entire recovered V of
every A-brick is rigid, including cross extensions. For a θ-stable
brick the cross-extension test itself only requires finiteness at
this particular vector and this weight.

## Quotients of a brick and three split summands at one source

Suppose V=⊕ᵢ Vᵢ^{mᵢ}, each Vᵢ a brick, and each Vᵢ supported on at
most one copy of each original source. These hypotheses hold in
the brick-discrete simply connected base case above. Write F for
the full-space assembly functor, dᵢₛ=Σₐ dim Vᵢ(s,a), and set
W_s=(⊕ₐ V(s,a))/L_s with w_s=dim W_s. There is an exact sequence
of ordinary A-modules

    0 → X → F(V) → ⊕ₛ S_s^{w_s} → 0,

where S_s is the simple at the joined source. Projection from X
onto any individual F(Vᵢ) is surjective. On old vertices this is
the ordinary summand projection. At a source with Vᵢ nonzero it
factors through the surjection from L_s onto the single occupied
piece, followed by the projection onto one copy of Vᵢ(s,a).

If this quotient is proper, Hom_A(F(Vᵢ),X)=0 since composing with
the surjection would give a noninvertible endomorphism of a brick.
Apply Hom_A(F(Vᵢ),−) to the exact sequence, using full faithfulness
for its middle term. It gives the necessary linear inequality

    Σⱼ dim Hom_C(Vᵢ,Vⱼ) mⱼ ≤ Σₛ dᵢₛ w_s.                         (1)

For a nonzero f:Vᵢ→Vⱼ with i≠j, let A(f) consist of the sources
s where f acts nontrivially. At each such s its two endpoints
occupy the same single copy a(s). Restrict the injection underlying
(1) to the mⱼ copies of kf. At s its ordinary component factors
through f(s,a(s)) followed by the source quotient to W_s. This
gives the sharper test

    mⱼ ≤ Σ_{s in A(f)} rank f(s,a(s)) w_s,
    w_s ≤ Σ_{ℓ,b≠a(s)} mℓ dim Vℓ(s,b).                          (2)

The second inequality follows from the surjection L_s→V(s,a(s)).
Thus some s where f acts must have a third type Vℓ at another
copy of s. In particular a brick assembled from just two distinct
split types must have Hom-orthogonal types. This argument uses the
maps of f at the actual split sources, even when they have ranks
greater than one.

For a brick-infinite, brick-discrete extension over simply connected
components, take an unbounded sequence of bricks and normalize their
tuples (m,t) to norm one, with t_s=dim L_s. The split algebra has a
finite list, so a subsequence converges. The quadratic radical
estimate of Claim 116 gives distinct types Vᵢ,Vⱼ of positive
limiting multiplicity with Hom_C(Vᵢ,Vⱼ)≠0, using End_C(Vᵢ)=k.
Fix a nonzero f in this space. Inequality (2) forces some source
where f acts and a third type Vℓ at another copy with positive
limiting multiplicity. All three types are mutually Ext¹-orthogonal
by the deformation result. Consequently ordinary brick Brauer–Thrall
II holds if the representation-finite split algebra has no such
triple in any rigid list. When that split algebra is representation-
infinite it already gives the fixed-vector family by Claim 116.

## Hereditary models with nonzero maps between summands

Fix a finite list V₁,…,Vₙ of pairwise nonisomorphic indecomposables
with no split-source simple summands. Suppose their additive category
embeds fully faithfully and additively into representations of a
finite acyclic quiver Q₀. Write Hᵢ for their images. Assume

- the direct sum of the Hᵢ is rigid, and
- on this additive category, each functor V↦V(s,a) is naturally
  isomorphic to a direct sum of vertex evaluations of the images.

Then the A-bricks recovered from this list are finite altogether
or there is an infinite family of one ordinary dimension vector.
Nonzero morphisms between list members are allowed. Each outcome
is decided by the quadratic form

    q(m,t) = dim End_C(⊕ᵢ Vᵢ^{mᵢ}) + Σₛ t_s²
             − Σᵢₛₐ mᵢ t_s dim Vᵢ(s,a)

on the closed rational cone K of Claim 116. Specifically the
family occurs precisely when q is nonpositive at a nonzero integral
tuple of K. There is a dual version in which the dual source
evaluations are modeled on the opposite additive category.

To prove this, add a new source s to Q₀ and draw one arrow from s
to the old vertex j for each copy of its evaluation in the functors
at (s,a), retaining the grouping by a. Do this for every s. The
larger quiver Q is still acyclic. On the old vertices require the
restriction to be ⊕Hᵢ^{mᵢ}. This condition is open in the old
dimension vector because all its first self-extensions vanish
and the hereditary variety is an irreducible affine space.
On the new arrows impose the joint injectivity and the individual
group surjectivities for the frames of L_s. They are open and
nonempty precisely at the tuples of K. The old changes of bases
in this open orbit induce exactly Aut_C(⊕Vᵢ^{mᵢ}), by full
faithfulness and naturality of the chosen evaluations. Thus the
objects and Hom spaces of this open subcategory of Q are precisely
the assemblies on the list. The conditions pass to direct summands,
including the requirement that the old module be in add(⊕Hᵢ).

The Euler form of Q on this tuple is exactly q because the old
module is rigid. The rational-cone and canonical-decomposition
argument of [Claim 116](2026-11-18-160323-splitting-sources-and-brick-families-on-their-joined-spaces.md#a-finite-semibrick-of-split-modules)
now applies. In the positive case each feasible brick tuple has
q=1, bounded norm and a unique brick orbit. In the nonpositive
case a generic summand in the open locus is an imaginary Schur
root whose open frame locus supplies the infinite family.

A concrete sufficient hypothesis is that End_C(⊕Vᵢ)ᵒᵖ is
hereditary and each source evaluation on the list is a direct
sum of the representables Hom_C(Vⱼ,−). Use the projectives over
that hereditary algebra for Hᵢ. Dually one can use direct sums
of Hom_C(−,Vⱼ) for the dual evaluations. In particular, take two
C-bricks U,W with Hom(W,U)=0 and Hom(U,W)=kf. If the maps f(s,a)
are all injective, each evaluation is a sum of the representables
Hom(U,−), with values k→k, and Hom(W,−), with values 0→k.
If the maps are all surjective, the dual condition holds. Either
case gives the stated dichotomy, regardless of the number of
joined sources. In particular any monomorphism or epimorphism f
of the split modules meets one of these two tests.
