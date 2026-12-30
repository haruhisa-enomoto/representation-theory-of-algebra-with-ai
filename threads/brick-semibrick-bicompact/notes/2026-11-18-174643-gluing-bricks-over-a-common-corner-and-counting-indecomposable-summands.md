# Gluing bricks over a common corner and counting indecomposable summands

Date: 2026-11-18T17:46:43+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Let A be a basic finite-dimensional algebra over an algebraically closed
field k. Let e be a sum of vertex idempotents. Partition the remaining
vertices into nonempty blocks with sums p₁,…,pₛ, where s≥2. Suppose
A/AeA is the product of its diagonal algebras on these blocks. This
holds when there are no ordinary arrows between distinct deleted
blocks. Put B=eAe, uᵢ=e+pᵢ and Cᵢ=uᵢAuᵢ. A module is cogenerated
at e if every simple submodule is supported on e.

**Theorem.** Let X be a brick cogenerated at e, N=eX and Xᵢ=uᵢX.
All gluings of the fixed modules Xᵢ have the same ordinary vector
as X. Put H=End_B(N) and Eᵢ=End_Cᵢ(Xᵢ). If

    (s−1) dim H − Σᵢ dim Eᵢ + 1 > 0,

there are infinitely many nonisomorphic bricks among these gluings.
If X was stable for an integral weight θ, the gluings can be chosen
θ-stable. Even without computing any endomorphism spaces, two
indecomposable Xᵢ together with decomposable N suffice for the same
conclusion. All statements have a dual for modules generated at e.

## Independent gluing on the deleted blocks

For a B-module N put J=Hom_B(eA,N), with its coinduced left A-action,
and I=A(eJ). Then eJ=N. The adjunction embeds each e-cogenerated
module with fixed restriction N into J, identically on N. Conversely
every A-submodule between I and J has this property. If f:N→N′ is
B-linear, its coinduction restricts to a map between two such
submodules precisely when the induced map J/I→J′/I′ preserves the
chosen submodules. This describes all module maps by adjunction.
[The one-corner description](2026-11-18-170640-brick-families-after-deleting-one-loopless-vertex.md#submodules-over-the-corner).

The module J/I is annihilated by AeA. Thus a submodule of J/I is
the independent choice of one submodule on each pᵢ. Under restriction
to uᵢ, the ambient coinduction is Hom_B(eAuᵢ,N) and the generated
submodule is uᵢAeN. These are exactly the coinduction and generated
submodule for Cᵢ; in particular every Xᵢ is itself cogenerated at e.
Consequently, fixing the isomorphism types of the Xᵢ amounts to
choosing their identifications with N independently, then forgetting
the common identification with N. This argument includes relations
running from one block through e to another.

Write G=Hˣ and Gᵢ=Eᵢˣ⊂G. The restriction is injective by cogeneration.
On the parameter space Gˢ the actions are left diagonal G and right
independent Gᵢ, the latter changing the chosen branch identifications.
Their joint orbits are precisely the isomorphism classes of the
resulting modules. At a brick the stabilizer is its automorphism
group kˣ. The orbit therefore has codimension
(s−1)dim H−Σ dim Eᵢ+1. Endomorphisms are the simultaneous solutions
of linear compatibility equations, so the brick locus is open.
The dimensions of the subspaces on the pᵢ are constant throughout;
in coinduction the moving subspaces and their preimages between I
and J are vector bundles. On local choices of bases they give
ordinary algebraic families of A-modules. Stability for a prescribed
weight is open there. A nonempty open set of bricks, or of stable
bricks, in the irreducible Gˢ cannot be a finite union of positive
codimension orbits.

## A necessary inequality on multiplicities

Write N=⊕ₜ Nₜⁿᵗ with distinct indecomposables Nₜ and multiplicities
nₜ>0. In branch i write Xᵢ=⊕ₐ Lᵢₐˡⁱᵃ and
eLᵢₐ=⊕ₜ Nₜᵖⁱᵗᵃ, using lᵢₐ and pⁱₜₐ for the respective multiplicities.
Choose any b≥2 branches P and any nonempty selection T of common
summand types. Let hᵢₐ=Σₜ∈T pⁱₜₐ. Discard columns (i,a) with hᵢₐ=0.
Let c count the connected components of the bipartite graph joining
t∈T to (i,a), i∈P, whenever pⁱₜₐ>0. If the orbit of X in Gˢ is open
then, for every such selection,

    Σᵢ∈P,ₐ:hᵢₐ>0 (2−hᵢₐ) lᵢₐ²  ≥  (b−2) Σₜ∈T nₜ² + 2c.       (1)

To prove (1), take the multiplicity spaces
Wₜ=Hom_B(Nₜ,N)/rad_B(Nₜ,N). They have dimensions nₜ, and H acts
on them by postcomposition. The map G→∏ₜ∈T GL(Wₜ) is surjective
by the semisimple quotient of H. Projection of Gˢ to b copies of
this product is dominant and carries an open orbit to a dense
subset of a single orbit for the induced action. This follows
directly since the preimage of every nonempty open subset is open
and nonempty. Write H₀=Σₜ∈T nₜ² for the dimension of the product.

Under Eᵢ, each Wₜ has a composition flag with factors the
lᵢₐ-dimensional standard multiplicity modules, repeated pⁱₜₐ
times. Indeed a primitive idempotent of Eᵢ projecting onto one
copy of Lᵢₐ cuts a space of dimension pⁱₜₐ from Wₜ and has rank
one on its own simple and zero on the others. In bases for these
flags, the possible diagonal actions of Eᵢˣ use a single GL(lᵢₐ)
for every occurrence of the same simple. The strictly upper blocks
have total dimension at most one half of
Σₜ∈T(nₜ²−Σₐ pⁱₜₐ lᵢₐ²). Enlarge the branch action to all of these
strictly upper blocks with the indicated linked diagonal blocks.
The enlarged group's dimension is

    Σₐ:hᵢₐ>0 lᵢₐ² + ½ Σₜ∈T (nₜ²−Σₐ pⁱₜₐ lᵢₐ²).

The enlarged left-and-right action still contains the dense orbit.
For each connected component of the incidence graph, use a scalar
on all its Wₜ and the same scalar on all its branch simples.
On each Wₜ the corresponding branch element is scalar. These c
independent scalars act trivially throughout the parameter space.
Bounding the orbit dimension by H₀ plus the sum of the enlarged
branch dimensions minus c, and comparing with bH₀, proves (1).

## Two branches with indecomposable restrictions

For two selected branches the right side of (1) is 2c>0. Hence
some selected branch summand restricts with exactly one constituent
among the selected common types, of multiplicity one. Remove that
constituent and apply (1) again to the remaining types, until they
are exhausted. The columns so obtained are distinct and form a
triangular square minor with diagonal entries one in the combined
restriction multiplicity matrix of the two branches.

If two Xᵢ are indecomposable and N decomposes, each of those branches
has a single column and each column contains at least two constituents
counted with multiplicity. Taking all common types violates (1).
More generally the same test works for two branches each a power
of an indecomposable if the constituent on each side restricts
decomposably. Any violation rules out codimension zero, so the orbit
argument produces a family of the original ordinary vector,
preserving any given weight stabilizing X. Without prescribed
stability the common-component theorem gives an infinite semibrick
of that vector. [Fixed-dimension families and semibricks](2026-08-10-123425-enomoto-biserial-and-minimal-reduction.md).

If both branches and N are indecomposable and s=2, the orbit
condition is simply E₁+E₂=H, because E₁∩E₂=k for a brick. Thus
an open orbit requires rad H=rad E₁⊕rad E₂ as vector spaces. All
three algebras are split local and the scalar summands agree.
