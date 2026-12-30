# Reducing cycles in the residual graph of a projective differential

Date: 2026-11-18T14:24:45+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Use the [semisimple radical of a cross bimodule and its residual
graph](2026-11-18-142409-stable-brick-brauer-thrall-for-three-simples-and-radical-cube-zero.md).
Fix a compatible list of indecomposables of its Dynkin first-layer
quiver. If all integral vectors on the list have open-orbit lifts,
the residual graph is simple and directed acyclic.

**Theorem.** On such a list, if every vertex of the underlying
residual graph has degree at most two, there are only finitely many
indecomposable presilting lifts in all multiplicities. In particular
an E-finite, brick-infinite algebra with radical cube zero requires
an unbounded compatible list problem whose non-Dynkin residual
component has a vertex of degree at least three.

Components of the graph do not interact in the effective group action.
Indeed composition by a first-layer morphism between labels of two
different components would carry an arrow to a line joining the
components, which is zero. All graph decompositions lift to direct
sums of projective differentials. The finite paths are Dynkin, so
consider a component that is a cycle of length n≥3. If all
off-diagonal first-layer morphisms act by zero, the vertex torus
at multiplicity one has orbit dimension at most n−1 on the n arrows.
This contradicts open-orbit existence. Hence some such morphism
α:h→l acts nontrivially on the arrows.

Each nonzero action of α requires a common neighbor v of h,l,
and the incident arrows at v must both enter v or both leave it.
The group contains the changes 1+α⊗u for all multiplicity maps u
from the h-space to the l-space. Their quadratic conjugation term
vanishes by the zero diagonal residual spaces. The operation at
each common neighbor is a single shear on its two arrows, with a
fixed scalar coefficient on u. In a cycle of length three or at
least five there is at most one common neighbor. In a square there
can be two.

If there is only one nonzero shear, dualize when necessary so its
arrows have common source v. Write them as A:V→W and C:V→Y with
C↦C+uA, rescaling the nonzero coefficient. The source v is incident
to no other edges. Normalize V=K⊕I with K=ker A and I=im A⊂W. The
remaining data on this part of the graph are I↪W and K→Y. All other
arrows are unchanged by the chosen subgroup. As in the triangle
reduction, changes on K are independent, and every change preserving
I in W lifts to V. The data thus form an oriented Dynkin path on
n+1 vertices: remove v from the cycle and attach new leaves at its
former two neighbors. Its decompositions preserve the required
injection and lift via V=K⊕I. This gives finite indecomposable type
already under the indicated subgroup.

If two shears occur, the component is a square and h,l are opposite
vertices. At each of the two remaining vertices the pair of incident
arrows has common source or common target. Rescale its arrow bases
so the change with parameter u is postcomposition by a lower unitriangular
block matrix for common-source arrows, and precomposition by its
inverse for common-target arrows. The two normalizations are independent
because the two pairs are disjoint. Combine the h- and l-spaces into
a single space W=V_h⊕V_l with the distinguished subspace V_l. Together
with the diagonal groups, these shears give precisely the parabolic
stabilizing V_l. For each remaining neighbor its two arrows combine
into one arbitrary map to W or from W according to their orientation.
This is a Dynkin D₄ diagram with center W, two peripheral sources or
sinks and the injection V_l↪W as the third peripheral arrow.
Isomorphisms of the diagram preserve the subspace, and any decomposition
recovers independent summands at h by W/V_l and at l by V_l. Choosing
splittings realizes that decomposition in the original matrix problem.
Once again the subgroup already gives finite indecomposable type.
These cases exhaust the cycle, proving the theorem.
