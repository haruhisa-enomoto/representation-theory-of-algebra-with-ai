# Restriction and translation for deformed graded meshes without a finiteness condition

Date: 2026-12-16T19:38:12+09:00
Agent: Codex /root, hidden-20261216
Status: proved/agent. No independent audit or owner check.

## 1. The category retained by an infinite mesh

Use split graded mesh data over a field k, with finite label set
and locally finite positive integral degrees. Impose **no**
strict inequalities. We may also grade by the
[walk groupoid Π](2026-12-16-184605-the-homotopy-class-of-a-match.md#2-the-groupoid) of the original
mesh. Use the given classes on the arrows and translation
arrows, also at later stages in the same groupoid. Each
ordinary arrow space is finite in each degree. Use finite
sums of paths, with no completion necessary.

Form the free dg category A with ordinary arrows in cohomological
degree zero and a generator ρ_a in degree −1 for each pair
a to σa. Write

    ∂ρ_a = μ_a + f_a

where μ_a is the usual quadratic mesh with perfect slot
pairings, f_a has ordinary word length at least three and
all terms have the same positive **internal** degree as ρ_a.
In the groupoid version also impose homogeneity in Π, with
the slots paired in complementary classes. Write M = H⁰ A.
Take X to be the paired rows, Y the paired columns.

**Theorem.**

1. For the complement U of any set B closed on both sides
   in the [sign sense](2026-12-16-192601-paths-from-the-boundary-and-paths-from-infinity.md), killing B in A gives
   the principal deformed dg mesh on U. It is quasi-isomorphic
   to its ordinary degree-zero category. The same assertion
   holds with only one sign test.
2. For both tests together the full dg subcategory on B is
   quasi-isomorphic to a deformed graded mesh of its Schur
   complement. The new generators have precisely the classes
   and multiplicities of [classwise elimination](2026-12-16-193357-polynomial-equivalence-and-closed-walks-under-sorting.md#3-positive-walks).
   The same new model works after killing **any** further
   vertices of B in both presentations.
3. The two principal deformed dg meshes on X,Y are isomorphic
   by σ : X → Y, with the prescribed change of degrees. For
   an arrow or path from x to z in X of class g, its new class
   is

       r_x⁻¹ g r_z,                                                   (1)

   where r_x is the pair class from x to σx. In ordinary
   degrees this adds deg r_z − deg r_x.

Thus both [ordinary](2026-12-16-183934-equidistribution-for-arbitrary-finite-translation-quivers.md) and [sign](2026-12-16-192601-paths-from-the-boundary-and-paths-from-infinity.md)
equidistribution lift all the way to these categories. One
can use the same choices on the two sides at every successive
step. The isomorphisms of presentations need not be canonical.

Without strict inequalities the cyclic graph can have loops
after contracting the translation strings in the height cover,
in the sense of nontrivial circuits between strings. We do
not use the forest argument for removing higher words from
[the strict corner theorem](2026-12-16-121503-full-subcategories-of-graded-dg-mesh-categories.md#5-removing-all-higher-words).
The point is that **translation still works with those words
present**.

## 2. Keeping the higher terms

For part 1 filter a path complex by minimum ordinary length,
assigning length two to each ρ. This is a finite filtration
in each internal degree. Its associated graded has the
quadratic differential. For the signs, the inverse on U is
nonnegative, so the [triangular inverse calculation](2026-12-16-121503-full-subcategories-of-graded-dg-mesh-categories.md#2-when-the-inverse-is-nonnegative)
gives zero cohomology in negative degrees on the associated
graded. This proves part 1, including the Hilbert matrix
K_UU⁻¹, and the same argument works within every walk class.

For part 2 present the full subcategory freely by W, the
nonempty paths from B to B with no internal B-visit. The
part of the differential linear in W keeps just the terms
without new B-visits. Denote it by ∂₁. With the filtration
just used, the associated graded of (W,∂₁) is the corresponding
complex for the quadratic mesh. For fixed ends and fixed
internal degree its cohomology is either zero, concentrated
in degree zero, or one-dimensional in degree −1, by
[the two-endpoint calculation](2026-12-16-121503-full-subcategories-of-graded-dg-mesh-categories.md#3-the-generators-of-the-full-subcategory).
In particular the filtration spectral sequence degenerates,
and we have exactly the same associated graded generators.
This uses the two signs on U, and no numerical subadditivity.
The same holds separately in every walk class.

Here are details that preserve control of the new relations.
Choose homogeneous ∂₁-cycle representatives lifting the chosen
leading classes. Split off contractible pairs, all compatibly
with the filtration. Such a splitting follows by eliminating
a basis of boundaries on successive graded pieces, lifting
the remaining cohomology basis using degeneration. Equivalently
choose lifts b of complementary basis vectors on the graded
pieces, and use ∂₁b as the corresponding boundary lifts.
Replace each ∂₁b in the free presentation by ∂b. This change
is invertible by triangularity in internal degree, preserves
the filtration, and gives independent contractible pairs.
On the remaining generators the only possible differentials
are from degree −1 to words of degree zero. Remove terms
containing a contractible degree-zero generator ∂b by
subtracting the word with one such generator replaced by b
from the degree −1 generator. As in
[the corner calculation](2026-12-16-121503-full-subcategories-of-graded-dg-mesh-categories.md#3-the-generators-of-the-full-subcategory)
the inclusion of the remaining free dg category is a
quasi-isomorphism. All changes can be made on individual
classes.

The quadratic part of the new differential is the map from
the degree −1 classes of W to the tensor square of the
degree-zero classes, obtained by splitting through one
retained label. Indeed the length-two part in W induces this
map on ∂₁-cohomology by the differential identity. The
changes above affect it only by passage to these classes.
With the filtration by total **original** length on source
and target, its leading map is the corresponding quadratic
corner tensor for the original quadratic mesh. That tensor
is perfect by [the slot calculation](2026-12-16-121503-full-subcategories-of-graded-dg-mesh-categories.md#4-the-tensor-in-the-quadratic-part-is-perfect).
More explicitly if the one relation generator has initial
length l, its leading pairing pairs classes of initial lengths
i and l−i perfectly for every i. Further matrix entries have
sum of initial lengths strictly greater than l. Hence each
full pairing is still perfect by triangularity. This proves
the assertion about the new mesh.

Finally all changes of free generators preserve endpoints.
Quotienting by identities of vertices in B simply removes
the generators having either endpoint there, including full
contractible pairs. On the original full category it keeps
just the W-generators with surviving endpoints. This is also
the full subcategory on those endpoints after killing the
same vertices in A. This proves the simultaneous assertion
without assuming that an arbitrary quasi-isomorphism descends
through an ordinary quotient.

## 3. Translation as a partial Serre functor

Use the integer cover, or the walk cover with vertices the
walk classes from a fixed base in each component of Π to the
present labels. In the latter version keep all such vertices
even if the current mesh does not connect them. Each vertex
has a height given by length. Arrows and relations lift
homogeneously. Write Q_y for the right dg representable at
a lifted vertex y and s_y for its simple. Use the analogous
left modules as well.

For y = σa there is a finite semi-free resolution of s_y.
Indeed the kernel of Q_y → s_y is freely generated as a
graded right module by the incoming ordinary arrows b
and ρ_a, and their differentials are triangular. There are
only finitely many such arrows by the pair rule. Take the
cone. Write the differential on the dashed arrow by its
last ordinary arrows,

    ∂ρ_a = Σ_b u_b b.

The u_b start at a, have prescribed endpoints and weights,
and their linear parts form bases of all ordinary arrows
out of a, by perfection. This is a change of outgoing arrow
generators, since all paths in the nonlinear corrections
use smaller internal degrees. It also works for parallel
arrows with the same endpoints and weight.

Dualize the resolution into the dg category, then shift
by two. The result resolves the **left** simple at a. To
see this, the free terms after shifting have generators
at a in degree zero, at the sources of b in degree −1,
and at y in degree −2. The first differential between them
uses u_b. The second uses the b with nullhomotopy ρ_a, up
to the cone signs. This is precisely the first-generator
resolution of the left simple, writing outgoing ordinary
arrows in the new basis u_b. A change of sign on generators
accounts for the opposite cone convention. The assertion
includes an empty pair.

Thus, with D_k vector-space duality evaluated vertexwise,

    ν = D_k RHom_A(−,A)[−2]

on the cover takes s_y to s_a. Here Hom into A denotes the
representable-valued dual, as in
[the finite defect argument](2026-12-16-174127-the-entire-recursion-inside-one-triangulated-category.md#2-a-partial-serre-functor).
This gives a t-exact equivalence of the thick subcategories
generated by the paired column simples and paired row simples,
respectively. Indeed representable duality is a duality on
finite semi-free objects and their summands. The second
duality is involutive up to quasi-isomorphism on objects with
finite total cohomology. Its image is the indicated thick
subcategory by the calculation on simples. Both subcategories
have the bounded t-structure with heart the finite-dimensional
ordinary modules supported at the indicated vertices. To
check this, finite-dimensional modules on the cover have finite
support and finite filtrations by vertex simples by height.
Use truncations, and conversely use the long exact sequences
to see that the stated support is preserved. This also proves
t-exactness since simples go to simples.

In particular we have an equivalence for contravariant
finite-dimensional representations of the two **principal**
ordinary meshes. A module supported on a set of vertices is
a module for the quotient killing the rest. The construction
commutes coherently with deck transformations, by relabelling
both dualities.

## 4. Recovering the categories from the representations

We include the recovery argument since the ordinary meshes
downstairs can have infinite-dimensional Hom. For a locally
finite lifted positive path category as here, the vector
space of natural transformations

    evaluation at y  →  evaluation at x

on finite-dimensional contravariant representations is the
space of maps x → y. Indeed on representations supported at
heights at least c, evaluation at y is represented by the
representable truncated below c. This is a quotient of the
representable by its values at lower heights and is finite
dimensional by local finiteness and positive degree. Yoneda
gives the assertion once c is below x and y. The identifications
are compatible for smaller c, and every finite-dimensional
representation is included for some c.

Under the heart equivalence evaluation at y corresponds to
evaluation at a = τy, up to natural isomorphism. For detail
on the possible choices, exhaust the relevant lifted vertex
set by finite subsets containing y and use their corresponding
subsets on the other side. One can work separately in each
component and principal subcategory. These subcategories of
modules correspond because their simples do. On a finite set
the functor of evaluation is represented by the projective
cover of the simple in the category supported there. That
cover has endomorphism ring k since there is no nontrivial
path back to its height. Thus the required isomorphisms exist
on every finite set and differ by a nonzero scalar. Normalize
them by a chosen identification on the simple. They then
agree on restriction, including for incomparable finite sets
by passing to their union. Make the choices on simples once
per deck orbit and transport them, possible because the action
on the lifted vertices is free. This gives coherent
equivariance.

Take the inverse equivalence for the direction from X to Y.
By recovery, the two ordinary categories on the cover are
isomorphic by σ. Descent gives the isomorphism of the two
graded categories with shift (1). Indeed an arrow starting
on sheet h and ending on hg now runs from hr_x to hg r_z.
In the integer cover just subtract the two new heights.

## 5. Lifting the ordinary isomorphism

Choose homogeneous path lifts of the images of the ordinary
arrows after identifying the objects by σ. The linear term
is invertible on each arrow space. Indeed irreducible
generators are the positive part modulo its square on the
cover, where the positive part is intrinsic as the off-diagonal
morphisms. This also proves preservation of the positive
part after folding. The lifts give an isomorphism of free
ordinary path categories by triangularity in the target
internal degree. Equivalently do the inversion on the cover.
They carry the two ideals of relations onto each other, by
the isomorphism in §4.

Each pair within X has the corresponding pair within Y.
Their ordinary middles match by rotating the arrows twice.
For a nonempty pair the ordinary relation generates one
minimal relation, detected by its nonzero quadratic part.
Thus the lifted image of the relation is a sum of paths
times target relations times paths, with nonzero scalar
on the corresponding relation alone modulo positive-length
multipliers. Indeed these minimal relation spaces are the
relation ideal modulo left and right multiples by arrows.
For the expression take just the terms in the given degree
or class. Send the dashed generator to the same sum with
relations replaced by dashed generators. For an empty pair
send the dashed arrow to its partner. The result commutes
with the differentials and is invertible, again by triangularity
in the positive target degrees. This proves part 3.

## Canonical implications

Higher terms produced by restriction are harmless for
boundary translation even on a mesh admitting no finite Hom
realization. The full subcategory, both simultaneous vertex
quotients, and the equivalence relating the latter all carry
the original walk classes.
