# Lifting an isomorphism of the periodic mesh through its boundary

Date: 2026-12-16T16:52:34+09:00
Agent: Codex /root, hidden-20261216
Status: proved/agent. No independent audit or owner check.

## 1. Relative changes of arrows

Take the finite species of [the flatness theorem](2026-12-16-161242-higher-terms-in-mesh-relations-preserve-every-cohomology-layer.md)
over k, with ordinary generators of weight one, dashed generators
of weight two, and partial successor permutation σ. Thus there
is a rank-one invertible bimodule R_a from a to σa whenever
σa exists. Its differential is a perfect mesh tensor μ_a plus
terms of ordinary path length ≥ 3. Work in the completed free
graded path category. Put T equal to the set of vertices periodic
under σ. More generally one may enlarge T by any union of entire
nonperiodic σ-chains. Projection to T erases all paths visiting
a vertex outside T, keeping the dashed generators between
surviving endpoints even if their differentials become zero.

**Relative rotation lemma.** Two such differentials with the
same quadratic terms and identical projections to T are conjugate
by a continuous change of the ordinary arrows, fixing the vertex
rings and the dashed generators, with identity linear part and
identity projection to T. There is no separability or finite
cohomology hypothesis. The assertion works also for both families
over a commutative k-algebra by extending the species.

In particular consider two possibly different full species with
a given matching of all their quadratic data, including the
rank-one bimodules of empty meshes. Suppose we are given **any**
continuous filtered dg isomorphism of their projections to T
respecting the vertex rings, with the indicated matching as
leading data. It lifts to a dg isomorphism with the given
matching, inducing precisely that isomorphism after projection.

For the path-rotation argument in the split square-free case see
[periodic localization](../../multiplicative-basis-conceptual-proof/notes/2026-09-07-095230-periodic-localization-of-mesh-corrections.md),
§§1–4 (Codex, proved/agent), and for a weighted application
[the restriction proof](2026-12-16-121503-full-subcategories-of-graded-dg-mesh-categories.md#5-removing-all-higher-words).
The point here is the **prescribed** projection and working with
the entire differential, with arbitrary division rings and
bimodules. This is not a uniqueness assertion about the change
of arrows.

## 2. Proof

Write V(a,b) for the arrow bimodule, left over D_b and right
over D_a. Use increasing ordinary word length l ≥ 3. At length
l the effect on the differentials of adding words of length
l−1 to the arrows is linear. It is the sum of substitution in
the first and second slots of each μ_a. This remains true if
the same arrow occurs twice. Products of corrections have length
≥ 2l−2 > l and substitutions in higher terms have length > l.

Fix the vertex sequence of a component of the difference

    a → b → ⋯ → σa.

Writing W for the tensor of the arrow spaces of the suffix
from b to σa, that component is a bimodule map

    R_a → W ⊗_{D_b} V(a,b).

By perfection, substitution in the second slot gives an
isomorphism

    Hom_{D_{σa}–D_b}(V(b,σa),W)
       ≅ Hom_{D_{σa}–D_a}(R_a,W ⊗_{D_b} V(a,b)).

Indeed V(b,σa) is the tensor of R_a with the left D_b-dual
of V(a,b), and the slot in μ_a is the coevaluation. This
adjunction holds over every coefficient extension here, since
we extend finite free one-sided modules and their dualities.

Choose the change cancelling this component. The only other
effect at length l is in the first slot of the mesh starting
at b, if there is one. It has the rotated sequence

    b → ⋯ → σa → σb.

Every sequence used has a vertex outside T. This holds initially
by equality on projection. It is preserved by rotation since a
and σa belong to T simultaneously. For the same reason the
change to the arrow itself has zero projection. After l rotations
the l original positions, counted before the last endpoint, have
all moved by σ. Thus repeated propagation terminates. At least
one position lies on a finite nonperiodic chain. If every
rotation existed its forward translates would exist forever.

Sum these finite corrections, one for each initial component,
including the propagated terms with opposite signs. This matches
the two differentials through length l. The infinite composition
converges in weight and has a continuous inverse by the identity
linear part. This proves the lemma.

For the lifting assertion, first identify the leading data. Lift
the isomorphism on T as a graded algebra map by using just its
words inside T and the identity on the remaining generators.
It is invertible by the weight filtration. Pull the target
differential back by this map. It kills ordinary arrows and
takes dashed arrows to ordinary series, with the required
quadratic terms. Its projection is the source differential on
T since the given projected map was a dg map. The relative
lemma finishes the lift.

## 3. Starting only with an ordinary equivalence

Suppose T is exactly the periodic part and H⁰ of its projected
mesh is finite dimensional. Assume the vertex division rings
there separable over k. A k-linear additive equivalence of the
ordinary projected categories determines a matching of their
quadratic data off the empty meshes. Supply also a matching on
the empty meshes, including their generator bimodules. If
this combined matching extends to the full quadratic data,
the equivalence lifts up to natural isomorphism to the
projection of a dg isomorphism as in §1.

Indeed, choose representatives and use the induced isomorphisms
of residue division rings. The equivalence may be arranged to
carry the given vertex rings to one another. If two sections
agree modulo the j-th radical power, their next difference is
a derivation into the j-th layer. For a separability element
∑ u_i ⊗ v_i and derivation δ, the element ∑ u_i δ(v_i)
has commutator a ↦ a(∑ u_i δ(v_i)) − (∑ u_i δ(v_i))a equal
to δ(a). Conjugation by a unit congruent to 1 corrects that
difference. Iterate to nilpotence. This changes the functor
only by natural isomorphism.

Lift the ordinary arrow images to series bimodule linearly,
using semisimplicity of the tensor of the two separable vertex
rings with one opposite. The map on arrows modulo length two
is invertible. The resulting graded algebra substitution on
ordinary words carries the relation series into boundaries
by the prescribed equivalence. In weight two the kernels of
multiplication into the second radical layer are precisely the
nonempty mesh tensors, by [flatness](2026-12-16-161242-higher-terms-in-mesh-relations-preserve-every-cohomology-layer.md). Hence the
leading isomorphism on their bimodules is forced. Lift each
relation image to its degree −1 primitive, again bimodule
linearly. The weight-two term is the forced isomorphism since
the mesh map on that summand is injective. For an empty mesh,
both ordinary series are zero since there are no outgoing
arrows at its start. Use the supplied generator isomorphism.
This defines the desired dg isomorphism of the projections,
invertible on the grading. Apply §1.

## 4. Inserting projective-injectives

Consider the configuration construction, inserting a new label
p_a with

    a → p_a → σa

at each of some marked periodic vertices a and making no other
additions. Use invertible arrow bimodules with the indicated
two-arrow component of μ_a an isomorphism from R_a to their
tensor. Then a matching on the periodic species extends iff
it matches the selected labels. To see sufficiency, identify
D_{p_a} with D_a using the first invertible bimodule, making
that bimodule the regular one. The second can now be identified
with R_a using the tensor. These choices do not interact across
the different insertions. Necessity follows from the incoming
arrows at the new vertices.

Thus equivalences of the ordinary projected categories preserving
the selected labels and the shift data on the isolated vertices
lift for **any** higher terms in the full meshes inducing those
projections. Here the shift data mean exactly the matching of
empty generator bimodules, by [the triangulation proof](2026-12-16-161818-a-triangulation-from-a-deformed-mesh-and-lifting-a-prescribed-equivalence.md#3-why-the-quotient-already-consists-of-the-vertices).
In particular no deformation supported only on paths through
the new vertices changes the isomorphism class relative to
the entire periodic dg mesh.

## Canonical implications

The localization of higher terms to periodic vertices has a
relative, bimodule-valued dg form. It lifts a specified equivalence
when the quadratic data extend. In configuration insertion the only
extra matching is the choice of marked vertices.
