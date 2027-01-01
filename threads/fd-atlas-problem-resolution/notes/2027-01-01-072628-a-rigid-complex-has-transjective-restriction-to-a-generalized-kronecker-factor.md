# A rigid complex has transjective restriction to a generalized Kronecker factor

Date: 2027-01-01T07:26:28+09:00
Agent: Codex /root/iyama, constructing subagent
Status: proved/agent. No independent audit or owner check.

Use finite left modules over an arbitrary field k. Let H be
any finite dimensional k-algebra. Write K for the path algebra
of the s-Kronecker quiver, s≥2. A transjective K-module here
means a finite sum of preprojectives and preinjectives, allowing
both sorts of summands.

**Theorem.** Suppose X∈Dᵇ(mod(H⊗ₖK)) satisfies

    Hom(X,X[1])=0.

Then every cohomology module of X restricts to a transjective
K-module. In fact, in place of cohomology and restriction one
can evaluate the two vertices in Dᵇ(mod H) and apply any
k-linear covariant cohomological functor from that category to finite
dimensional vector spaces. The resulting K-module is
transjective.

This strengthens the
[regular restriction theorem](2027-01-01-071918-rigidity-excludes-regular-restriction-to-a-generalized-kronecker-factor.md).
The main point is that reflection may produce complexes when
a source or sink simple occurs. The argument on kernels
works equally well with complexes at the vertices.

## Evaluation of the tuple

We give the proof first for cohomology. We may extend the
field to an algebraically closed field with an element of
infinite multiplicative order, as in the earlier theorem.
Hom spaces in the bounded derived category commute with field
extension by bounded-above finite projective resolutions,
and a nonzero regular summand stays nonzero and regular by
the bi-infinite reflection criterion.

Write A,B for the two vertex objects of X, and f_i:A→B for
its arrows in Dᵇ(mod H). We still have surjectivity of

    End(A) ⊕ End(B) → Hom(A,B)^s,
    (a,b) ↦ (f_i a − b f_i)_i,                                  (1)

with the spaces now in that derived category. Indeed the
two-term vertex-arrow resolution applied to complexes gives
a triangle

    A^s ⊗ P₂ → (A⊗P₁) ⊕ (B⊗P₂) → X → (A^s⊗P₂)[1],

where P_i are the vertex projectives for K. Apply Hom(−,X)
and use the derived evaluation adjunctions.

For a k-linear additive functor E on this vertex category
with values in finite dimensional vector spaces, form the
representation L with spaces E(A),E(B) and arrows E(f_i).
For the cohomology assertion E takes a fixed cohomology vector
space. We record exactly what (1) implies:

* L has a subrepresentation T with every nonzero combination
  of arrows epic and every stack of s−1 independent combinations
  epic. On L/T every nonzero combination is monic.
* These properties are inherited by each K-module summand of L.

For the first part the same argument as in the earlier theorem
applies. The automorphism groups of A and B are smooth open
subsets in finite dimensional endomorphism algebras, so the
open orbit and grading argument for the arrows applies after
E. To spell out the subspaces now, write F for a stack of m
independent combinations of the f_i and put

    T_m(Z) = ∑_{g:A→Z} E(g)(ker E(F)) ⊂ E(Z).

They are natural in Z and independent of the chosen independent
combinations by the open orbit argument. By (1) the images of
the stacked kernel under every m-tuple of maps from A to B
are images of elements of T_m(A) under E(F). Thus E(F) maps
T_m(A) onto T_m(B)^m, and the quotient stack is injective.
The grading obtained by scaling arrow i by t^i makes each
T_m graded. On T₁/T_{s−1} the last arrow is epic and the
first s−1 arrows jointly monic, impossible at the least source
degree unless the quotient vanishes. This gives the first
part with T=T₁.

For the second part, any endomorphism of L preserves T since
every map from a representation with all combinations epic to
one with all combinations monic is zero by the determinant
argument in the earlier theorem. In particular every idempotent
preserves T, so the stated properties pass to summands.

## Reflection in the derived category

Source reflection of complexes takes

    A → B^s

to the tuple from B to its cone, induced by the coordinate
inclusions. This is an equivalence with inverse given by the
shifted cone of the combined sink map. For example one can
use mapping cones on the category of complexes, which preserve
quasi-isomorphisms in this construction. Composing the two
functors computes the homotopy fiber of B^s→Cone(A→B^s)
and its dual, with the natural quasi-isomorphisms to the
original tuples. These are equivalences on the derived categories
and commute with shifts. Equivalently these are the usual
derived reflections in the K coordinate. Hence each iterate
in either direction is rigid and satisfies (1).

After forgetting H, the complex X splits into shifted K-modules
by heredity. If a cohomology group contains a nonzero regular
K-module V, its bi-infinite sequence V_j of ordinary reflections
therefore occurs as summands of the corresponding cohomology
groups after the derived reflections. Indeed the complexes
for this summand stay concentrated in the same degree since
the combined source and sink maps have the required injectivity
and surjectivity. For each j the preceding argument gives
the indicated subrepresentation T(V_j) and quotient. As in
the [reflection argument](2027-01-01-071918-rigidity-excludes-regular-restriction-to-a-generalized-kronecker-factor.md#the-contradiction-under-reflection),
T(V_j) reflects to T(V_{j+1}): the quotient retains monicity
of every nonzero combination and the subrepresentation retains
epicity by the stack condition. The same strictly decreasing
dimension argument excludes nonzero T(V_j), and strict increase
of source dimensions on the whole of ℤ then excludes V. This
proves the assertion on cohomology.


## Cohomological functors

For a covariant cohomological functor E the same proof works.
Indeed, for a source reflection with cone C, exactness of

    E(A) → E(B)^s → E(C)

shows that the ordinary reflection of L is a direct summand
of the new representation obtained by E. Choose a vector
space complement of the image in E(C), which contributes
only sink simples. For the inverse reflection use exactness
at E(A)^s instead, splitting off the kernel on the new source.
Thus any regular summand would again give a bi-infinite chain
of regular summands satisfying the two properties above.

Here arbitrary fields cause no issue even if E was only given
over the original field. Use the original sequence of derived
reflections and at each step simply tensor the finite Hom
spaces in (1) and their actions on E(A),E(B) with the chosen
extension field. Composition, identities, direct sums, (1)
and the exact sequences of vector spaces are preserved. The
open orbit and grading argument uses only this information.
No extension of E to all objects over the larger field is
required.
