# Maximum semibricks in one atom with one common pure submodule

Date: 2026-12-22T10:42:04+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Continue with A finite-dimensional E-finite over k and a
maximal wide interval I=[u,s] avoiding functorially finite
torsion classes. Use the center field L, the category
𝒝=B_s(t) of ordinary modules for the single infinite family,
and the [atom and step conventions](2026-12-22-104039-monoform-objects-at-a-tilted-heart-and-right-fractions-of-countable-algebras.md).
Write κ=|k|^ℵ₀. Claims about subobjects and injective envelopes
are in 𝒝 or in the tilted heart on taking shifts. We specify
purity and Hom in ordinary modules separately.

## One subspace lattice in one atom

Choose a division L-algebra D with L central, and one of
the following conditions.

1. D is the ring of right fractions of an L-domain of
   at most countable dimension. We ask for an atom occurring
   at **no** Gabriel step.
2. D is the endomorphism algebra of a simple in
   (U_L-Mod)(α) at a **positive** step α. We ask for an
   atom occurring at step α with representatives critical
   there. In particular this is possible for any countable
   α>0 and any D of at most countable dimension over L,
   and for all D finite over a finitely generated center
   Z/L with trdeg_L Z≤α, by [realization at a limit](2026-12-22-103411-retaining-the-generic-division-algebra-at-a-countable-limit-of-gabriel-steps.md)
   and the [arbitrary coefficient theorem](2026-12-22-100939-arbitrary-algebras-after-any-countable-number-of-gabriel-steps.md).

There are ordinary modules X, T and Y(P), indexed by all
**L-subspaces** P⊆D^ℕ, with the following properties
simultaneously at every t∈I.

* T[1] is an infinite simple shift with End T=L. There
  are ordinary pure exact sequences

      0 → X → Y(P) → T⊗_L P → 0.

  They are short exact in 𝒝 and after shift in H_t.
  We can take Y(0)=X. Subspaces P correspond precisely
  to subobjects between X and Y(D^ℕ).
* All Y(P) represent the **same** atom of residue D
  as X, have the same injective envelope, and satisfy
  the step requirement. The ordinary Hom formula, with
  composition by multiplication, is

      Hom_A(Y(P),Y(Q)) = {d∈D | dP⊆Q}.                         (1)

  In particular every nonzero map in (1) is an ordinary
  pure monomorphism. For P=0 this gives End_A(X)=D.
  More generally each unital L-subalgebra C⊆D occurs as
  End_A(Y(P)), by taking P=C in one coordinate.
* X has countably infinite dimension over D. If P
  is D-stable then Y(P) is a brick of D-dimension
  max(ℵ₀,dim_D P). All nonzero Y(P) have the same finite
  submodule types. They can be required to be Hom- and
  Ext¹-orthogonal to W=s∩u^⊥ in both directions and to
  kill any countable list of coherent tests vanishing
  on the least definable category 𝓜_I. Over countable
  k they can all be taken in 𝓜_I.

### Consequences for semibricks and endomorphism rings

For any infinite cardinal μ with

    max(ℵ₀,dimₖ D) ≤ μ ≤ κ

there is a semibrick of **|k|^μ** ordinary modules of
k-dimension μ and endomorphism ring D in **one atom**,
all having X as a common pure submodule. They may be
taken inside one larger brick with isomorphic quotients
by X. When |k|^μ=κ one can also require pairwise
intersection exactly X. The upper bound on μ here holds
for every uniform object of 𝒝. All of this concerns the one given family,
even at a single prescribed step as in 2.

Indeed |D|≤max(ℵ₀,|k|) by (1) of the atom note. As a
left D-space D^ℕ has dimension κ. Independent k-vectors
in k^ℕ stay independent over D by finite coordinate
minors. Over k the dimension is κ by cardinal counting
when κ>|k| and by Vandermonde vectors when κ=|k| is
infinite. For a direct construction of the semibrick,
in a D-subspace of dimension μ with basis e_{i,0},e_{i,1}
for i<μ, use the spans of

    e_{i,0} + c_i e_{i,1},      i<μ,      c∈k^μ.

These are pairwise incomparable, so give the number and
Hom assertion by (1). A family of pairwise disjoint nonzero
subspaces of D^ℕ has size at most κ by counting vectors.
This disjointness bound is attained when |k|^μ=κ by
using κ independent D-subspaces of dimension μ in D^ℕ.
The number |k|^μ is maximal by counting all actions on
a space of dimension μ. All the members lie in the single
brick Y(D^ℕ).

For the uniform size bound embed H_t into U_k-Mod by the
[matrix theorem](2026-12-22-100654-one-matrix-algebra-detects-e-finiteness-and-entire-hearts-in-one-family.md). A uniform module
over U_k embeds into Homₖ(U_k,N) for any nonzero cyclic
submodule N of it. The latter space is an injective module
by coinduction. Extend the natural inclusion of N by
injectivity and use uniformity to see that it remains
monic. The resulting cardinal bound is κ. Thus at most
κ cyclic subobjects suffice to generate the image. Back
in 𝒝 the corresponding finitely generated subobjects are
countably dimensional as ordinary modules by
[the heart bound](2026-12-22-012311-module-categories-with-all-subobjects-in-a-large-tilted-heart.md).
They exhaust the object by sums, proving the asserted
bound on μ.

Moreover the endomorphism algebras of **all** monoform
objects of 𝒝, without a prescribed step, are precisely
the unital L-subalgebras of division algebras satisfying 1.
Necessity follows by mapping the endomorphisms to the
residue division ring, with injection by monoformness.
The converse was stated above. This includes all division
subalgebras as endomorphisms of monoform bricks.

## Proof of the construction

First work over U=U_L. There is a monoform U-module M
of the required atom type and with the following extra
properties. D acts on M by U-endomorphisms and every
map from a nonzero submodule into M is the restriction
of a unique d∈D. We can take dim_D M≤ℵ₀.

Indeed start with the atom supplied by 1 in
[the dense-order case](2026-12-22-104039-monoform-objects-at-a-tilted-heart-and-right-fractions-of-countable-algebras.md), or the
section of the simple in 2. In either case take the
largest monoform submodule V of its injective envelope.
By the description in the atom note every map from a
nonzero submodule into V is given by D. Take M=D U x
in V for a nonzero element x of the initial representative.
This has the dimension bound, since U has countable
dimension. In case 2, M is still critical. Each translate
by a nonzero d of Ux is critical and has the same simple
image after the quotient, as the subobjects have nonzero
intersection in V and are torsion-free for that quotient.
Their sum therefore has simple image and is torsion-free
by uniformity. In case 1 no step can occur on any nonzero
subobject by intersection.

Now use the triangular L-algebra

    Λ = [ U   U^{(ℕ)} ]
        [ 0      L    ].

It has at most countable dimension and is locally finite-
dimensional. For a finite list of entries use a finite
subalgebra of U for the diagonal and take its span on the
finitely many upper right entries as a left module.
A left module consists of a U-module, an L-space, and a
sequence of maps from the latter to the former. Write
x for a fixed nonzero vector in M. Take

    M(P) = (M, P, (p ↦ p_i x)_{i∈ℕ}),      T₀=(0,L).

Every nonzero submodule meets M(0), by joint injectivity
of the displayed maps. More precisely, a morphism from
a nonzero submodule of M(P) to M(Q) is given on the
U-component by one d∈D. On the L-component it is forced
to be left multiplication by the same d coordinatewise,
since d(p_i x)=(d p_i)x. Thus every such nonzero map
is monic, and for the entire source this proves (1).
Submodules containing M(0) correspond to exactly the
subspaces of P, with quotient by M(0) a sum of T₀.
In particular M(P) and M(0) represent the same atom.
The subcategory with zero L-component is U-Mod embedded
with all subquotients. Its filtration is preserved. Since
the cokernel of M(0)⊆M(P) is semisimple and the inclusion
essential, criticality at any positive step is preserved.

Finally apply [simultaneous realization](2026-12-22-080301-realizing-module-categories-with-countably-many-equations-at-one-infinite-label.md)
to Λ. This gives the modules X, Y(P), T and all the
purity, orthogonality and test assertions. For D-stable P
the construction is a union along monomorphisms of
B_i⊗_L M(P) with finite L-spaces B_i of unbounded dimension,
and D acts on the second factor. This proves the stated
D-dimensions, including that of X. All conclusions follow.
