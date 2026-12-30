# Periodic extension filtrations over the algebraic closure of a finite field

Date: 2026-11-18T16:33:37+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Let k be the algebraic closure of a finite field, A a finite-dimensional
k-algebra and S a finite semibrick. Write W=Filt_A(S). Two sufficient
conditions give infinitely many ordinary A-bricks of a common vector.

1. There are arbitrarily long intervals of the intrinsic radical
   filtrations of W-objects such that every layer on each interval has
   at most m simple constituents. In splittings of these intervals the
   ordinary A-generators have all their blocks within b layers of the
   diagonal. Here m and b are fixed, and an interval means the actual
   subquotient obtained from its consecutive layers.
2. W has a complete basic algebra model presented by a finite quiver
   and finitely many homogeneous relations in the arrow grading. There
   are arbitrarily long intervals of its radical layers of uniformly
   bounded total multiplicity. No choice of banded matrices in mod A is
   required in this case.

If all members of S are stable for a single integral weight θ, either
condition gives infinitely many θ-stable A-modules of one vector. The
original weight works even if the classes of S are dependent.

## Closing arbitrarily long paths in a constructible relation

Let E be a finite-type k-variety and R⊆E×E constructible. If R has
directed paths of arbitrarily large finite length on k-points, R has
a nonempty closed directed walk on k-points.

Decompose E into irreducible components Eᵢ and R into finitely many
irreducible locally closed pieces. Form a directed graph of components
by choosing an edge i→j for a piece with both projections dominant
onto Eᵢ and Eⱼ. If this graph has a directed cycle, take the fiber
product of the corresponding pieces along the intermediate components,
leaving its initial and terminal endpoints free. Some irreducible
component C of the product dominates the initial component on both
ends. Indeed at each fiber product one may join the two generic
points over the generic point of the common component: the tensor
product of their function fields over its function field is nonzero,
and a prime of it retains both field embeddings. The resulting
chain specializes to the indicated component of the product.

Enlarge the finite field of definition to some F_q over which all the
pieces and C are defined. Hrushovski's correspondence theorem gives a
point of C with terminal point Frob_qⁿ(x) and initial point x, for
some n>0. All coordinates of this chain are algebraic over F_q.
Concatenating its successive Frob_qⁿ translates closes the walk.
The theorem applies to arbitrary dominant projections of irreducible
finite-type schemes in this formulation.
[Varshavsky, Intersection of a correspondence with a graph of Frobenius, Theorem 0.1](https://arxiv.org/abs/1405.6381v3)
(versioned source lines 251–271).

If the component graph has no cycle, let D be the union of all pairwise
component intersections and the closures of the projections of the R-pieces
which are proper subsets of their containing components. For a projection
contained in several components it is already in their intersection.
This finite union cuts out a proper subset of each component and has
strictly smaller dimension than E. Consecutive vertices of an R-path
outside D follow the acyclic component graph, so a run has at most h
vertices, where h is the number of components. Arbitrarily long paths
therefore yield arbitrarily long paths on D in the relation recording
returns after 1,…,h+1 steps. This relation is constructible by Chevalley's
theorem. Induction on dimension gives a closed walk in D for the return
relation. Replace its finitely many edges by actual R-paths to close an
R-walk. In dimension zero the assertion is the finite graph statement.

In particular take a finite union of finite-type parameter spaces for
letters, with constructible constraints on at most l consecutive letters.
Treat admissible blocks of l−1 letters as vertices, joined when they
overlap and their concatenation satisfies the constraints. One may
increase l to at least two. Arbitrarily long valid words give a periodic
valid word by the closed-walk assertion. Every finite window of its
bi-infinite repetition satisfies the original constraints.

## Actual module matrices of finite bandwidth

Take A basic up to Morita equivalence and choose a finite bound-quiver
presentation, with relation lengths bounded by L, increasing L to at
least two. Fix matrices for the finitely many possible semisimple
W-layers Dⱼ up to isomorphism. In split vertex spaces an A-arrow has
the diagonal actions on Dⱼ and blocks from Dⱼ to Dⱼ₊ₛ for 1≤s≤b.
These data can be recorded as letters in finitely many affine spaces,
including the types of the next b layers to fix the matrix shapes.
Overlapping type declarations must agree. The equations of each A-relation
at each starting layer and ending offset use only a window of bL+1
layers. This remains true for relations involving paths of different
lengths. Removing a bounded number of terminal letters from a finite
interval provides arbitrarily long such words.

The two-layer module at j is an extension of Dⱼ by Dⱼ₊₁. Impose for
each T∈S the condition that the connecting map

    Hom_A(Dⱼ₊₁,T) → Ext¹_A(Dⱼ,T)

be injective. This holds on intrinsic radical layers: every map of the
two-layer quotient to a simple kills its bottom radical layer. The
condition is constructible in the adjacent arrow blocks. In fixed bases
the pushout first cocycle depends linearly on the given Hom map and
on the extension blocks, modulo the fixed space of coboundaries.
Full column rank is an open condition.

Close the words periodically, with period r and cyclically indexed
layers D₀,…,Dᵣ₋₁. Put M₀=⊕ⱼDⱼ. On the free modules with these vertex
ranks over k[[t]], define each arrow to be its diagonal action plus
the cyclic block from j to j+s multiplied by tˢ, for 1≤s≤b. Every
relation holds coefficientwise. Indeed its coefficient of tᵘ from a
given starting layer is the equation with ending offset u in the
periodic word. Powers of t still distinguish offsets that agree
modulo r. Denote the resulting formal A-module by M.

There is no nonzero map from its generic fiber to any constant T∈S.
Clear denominators and divide out the common power of t from a supposed
map, giving f=f₀+tf₁+⋯ with f₀≠0. Its constant equations say
f₀,ⱼ:Dⱼ→T is an A-map. The equations of order one say that pushing
the extension on j,j+1 along f₀,ⱼ₊₁ gives a coboundary, with f₁,ⱼ
as its change of splitting. Injectivity of the connecting map forces
all the f₀,ⱼ to vanish, a contradiction.

## Homogeneous complete models with bounded layer sizes

For the second condition write Γ for the complete algebra, J for its
arrow ideal, and G for the ordinary graded path algebra modulo its
homogeneous defining relations. Associated graded radical intervals are
actual graded G-modules. At each step their arrow matrices jointly
surject onto the next layer vertex by vertex, by the definition of J.
Bounded layer size gives finitely many dimension vectors. The
one-step arrow matrices are letters in finitely many affine spaces;
joint surjectivity is open and the homogeneous relations are matrix
equations in windows of bounded length. The closed-walk result gives
a periodic sequence of such matrices.

On the direct sum V of its cyclic layers, let Bₐ act from one layer
to the next by the periodic matrix of arrow a. All graded relations
hold and the arrow images jointly span V. In particular the images
of paths of length n span V for every n. Sending a to tBₐ and
preserving the vertex idempotents gives a continuous homomorphism
Γ→Endₖ(V)[[t]] of infinite-dimensional image: in every degree n
some path has nonzero image tⁿB. Its kernel gives an infinite
continuous polynomial-identity quotient.

More directly, reduce this matrix module modulo tⁿ and transport it
through the fully faithful exact equivalence from finite radical-nilpotent
Γ-modules to W. Its arrow radical is exactly t times the module, by
joint surjectivity. As in the [one-parameter construction](2026-11-18-163317-repeated-extensions-at-a-simple-socle-and-the-one-parameter-deformation.md),
the transported modules are vertexwise free over k[t]/(tⁿ), compatible
under reduction, and give an ordinary formal A-module M with special
fiber M₀ in add S. Every map modulo tⁿ to a finite direct sum of the
constant labels kills tM. Clearing denominators again shows that the
generic fiber has no map to any constant label.

## Extracting the ordinary and stable families

In either construction the formal arc passes through M₀∈add S.
Every nonzero W-object surjects onto a member of S. The locus of
modules with a nonzero map to some label is closed, and the generic
fiber lies outside it. Thus W fails open membership at M₀. The
[bounded extraction theorem](../../brick-conjectures/notes/2026-09-29-013801-open-wide-loci-and-bounded-semibrick-extraction.md)
gives infinitely many pairwise Hom-orthogonal bricks of one vector,
with total dimension at most dimₖ M₀. It permits any finite semibrick
containing S to be retained in extending to an infinite semibrick.

For the fixed-weight assertion a more general observation suffices.
Let S consist of θ-stable bricks over any algebraically closed field.
If W fails open membership at a point of ordinary vector d in W,
there are infinitely many θ-stable bricks of some single vector b≤d.
Indeed θ-semistability is open and includes the point. If there were
only finitely many θ-stables of vectors at most d, there would be
only finitely many possible multisets of stable factors at d.
Each multiset gives a closed fiber of the King quotient in the
semistable locus. All fibers would then be open there as well. The
fiber through the given W-member consists of objects with exactly
its stable factors, all of which belong to S. This would give an
open neighborhood contained in W. Apply the observation at M₀.
[King, Moduli of representations of finite dimensional algebras, Propositions 3.2 and 4.2](https://doi.org/10.1093/qmath/45.4.515).

In particular over the algebraic closure of a finite field,
brick-discreteness bounds the lengths of bounded-width radical intervals
in every finitely homogeneously presented semibrick model. Even a
nonhomogeneous model has the first obstruction if the actual ordinary
actions have uniform bandwidth. For a general brick-infinite algebra
the existence of such a semibrick and such intervals remains open.
