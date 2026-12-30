# The intrinsic boundary and the largest structure with a finite generator

Date: 2026-12-26T18:58:02+09:00
Agent: Codex /root/hom
Status: proved/agent. No independent audit or owner check.

Let E be a Hom-finite idempotent-complete k-linear dualizing variety
over a field admitting an exact structure with a finite projective
generator. Work on its underlying additive category. By a categorical
almost split pair we mean a kernel-cokernel pair

    L → M → N

whose two maps are minimal left and right almost split respectively.

**Theorem.** Among the exact structures with a finite projective
generator there is a largest one under inclusion of conflations.
Its indecomposable projectives are exactly the objects which do not
end a categorical almost split pair. Its indecomposable injectives
are exactly the objects which do not start such a pair. In particular
each set is finite. All the other structures of this kind are obtained
by requiring the conflations to stay exact under Hom(H,−) for one
finite object H. The discrepancy is thus directly the difference of
the two intrinsic boundary counts.

This gives a further minimum test on an alleged counterexample. Start
from a resolving realization with least simple count. Its projective
objects cannot end categorical almost split pairs, and its relative
injectives cannot start any.

## The criterion at a projective

Use a [resolving realization](2026-10-08-201702-dualizing-exact-equivalences.md)
C over a basic algebra A, with core T and B=End_A(T)ᵒᵖ. Let P be an
indecomposable projective with simple top S. The minimal right almost
split map Y→P is a minimal special C-precover of rad P followed by its
inclusion. This follows since all nonretractions to P have image in
rad P. Write K for its ambient kernel, belonging to V=C^⊥₁.

If Y→P has a categorical kernel in C then that kernel must be K,
by testing on the regular module A. Conversely K is in C precisely
when Ω² S is in C: apply Ext against objects of V to the short exact
sequence K→Y→rad P and dimension shift. When this holds K is in
add T. The assertion that Y→P is the categorical cokernel of K→Y is
exactly that

    Hom_A(P,X) → Hom_A(rad P,X)

be invertible for all X in C. This is equivalent to Hom_A(S,T)=
Ext¹_A(S,T)=0 as in the locality test for
[deletion preserving the additive category](2026-12-26-185802-a-grade-two-deletion-test.md).

Assume these conditions. The cokernel of Hom_A(Y,T)→Hom_A(K,T)
identifies with Ext²_A(S,T). The image lies in the radical of the
projective right B-module Hom_A(K,T): a map K→T extending to Y
cannot have a split component, since a summand in the kernel of
Y→P would then split off Y. Thus simplicity of this Ext² is equivalent
to indecomposability of K and extension of every radical map K→T
over Y. This is necessary for K→Y to be left almost split.

It is also sufficient. For any nonsection K→X in C, compose with
an inflation X→T_X in C with T_X in add T. This composite is still
a nonsection and extends to Y→T_X. Its composite to T_X/X vanishes
on K and hence factors through P by the categorical cokernel property.
Lift this latter map from P to T_X by projectivity and subtract
its composite with Y→P. The result lands in X and extends the original
map. The inclusion K→Y is not a section by right minimality of Y→P.
It is left minimal as well. Otherwise by Fitting there is a nonzero
summand of Y on which its component vanishes. That summand splits
off the categorical cokernel P, impossible by indecomposability
and the nonretraction property.

This proves that ending a categorical almost split pair at P is
equivalent to all three simple tests of the deletion theorem.

## Maximality

All nonprojectives end such pairs by relative AR theory. Delete at
once the projective labels satisfying the three tests. The deletion
theorem supplies an exact structure with the same additive category
and precisely the claimed projective list. Any other exact structure
under consideration has to include all those projectives in its
own list, again by the existence of AR conflations at nonprojectives.
It follows that each conflation of the other structure is one for
the structure just constructed. Indeed exactness of Hom from its
projective generator suffices to test for a conflation in a resolving
realization.

Dually every such structure has enough injectives with a finite
cogenerator. Applying the same construction to the opposite category
gives a largest structure, which by uniqueness must be the opposite
of this one. This identifies the injectives. Finally if H generates
the projectives of any other structure, its conflations are precisely
the conflations of the largest structure preserved by Hom(H,−),
using the test by a projective generator again. Conversely imposing
one such test always gives a structure of the required kind by
[the proper construction](2026-12-16-101142-persistent-hom-relations-on-relative-syzygies.md).
