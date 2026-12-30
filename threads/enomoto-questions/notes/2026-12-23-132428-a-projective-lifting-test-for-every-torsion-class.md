# A projective lifting test for all torsion classes of a small exact category

Date: 2026-12-23T13:24:28+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

This is the unrestricted counterpart to the [ordinary split-projective
correspondence](2026-12-23-132428-torsion-classes-in-exact-categories-from-split-projectives.md) for [ENO-022](../QUESTIONS.md#eno-022).
Use a skeleton of an essentially small exact category E. A torsion class
is additive, extension-closed and closed under deflations. Neither weak
idempotent completeness nor enough projectives is assumed.

Ordinary projective objects cannot distinguish arbitrary torsion
classes, even in an abelian category with enough projectives.
In finitely generated abelian groups take the finite p-groups for a
fixed prime p. They form the torsion half of a torsion pair and have
no nonzero internal projectives. Indeed the map from a cyclic group of
order p^{n+1} to one of order p^n does not split. In a length category
one can already compare zero with the entire category of finite p-groups,
where even the latter is functorially finite in itself.

## The correspondence

Take a directed inverse system P=(P_i) in E, with deflations as transition
maps. No actual limit in E is required. For two such systems set

    P ≼ Q   iff for every i there are j and a deflation Q_j ↠ P_i.

Allow all nonempty small directed index posets. We will use only systems
satisfying the following two tests.

1. For i,j some stage deflates onto P_i⊕P_j. The map need not be the
   pair of transitions.
2. Given any deflation P_j↠Y and conflation Y↪Z↠P_i, some later
   transition P_h↠P_i lifts to Z.

**Theorem.** Systems satisfying 1–2 modulo mutual ≼, ordered by ≼, are
in order-preserving bijection with torsion classes of E by

    P ↦ T(P) = {Y | P_i ↠ Y for some i}.

One can use a single fixed set of possible indices, the finite subsets
of a fixed set of labels in the proof. The second test is the vanishing

    colim_i Ext¹_E(P_i,Y) = 0   for every quotient Y as above.       (1)

In particular the representable functor of the pro-object on small
targets, X↦colim_i Hom(P_i,X), is exact on T(P). This is projective
lifting against the **ordinary** conflations there. We do not assert
projectivity against arbitrary diagrams of conflations. Equivalence
in the theorem is by generating the same finite-stage quotients and
can be coarser than isomorphism of pro-objects.

To test the additional condition that T(P) be the torsion half of a
torsion pair, require for each X a conflation U↪X↠V with U receiving
a deflation from some P_i and Hom(P_j,V)=0 for all j. Then the V's
belong to the common right perpendicular of all stages, which equals
T(P)^⊥ since deflations are epic. This proves necessity and sufficiency.

## From lifting to extension closure

Condition 1 gives additivity. Closure under deflations is immediate.
For X↪Y↠Z with X and Z in T(P), choose deflations P_j↠X and P_i↠Z.
Pull back to P_i, then along the transition given by 2. The resulting
conflation splits. Pullbacks of deflations are deflations, so
X⊕P_h deflates onto Y. This proves extension closure. The order
comparison follows directly by composition. The equivalence in (1)
is the pullback description of the zero element of Ext¹. Exactness
of the functor follows from the resulting long exact sequences and
exactness of directed colimits in abelian groups.

## A single system for an arbitrary torsion class

Fix T and work in its inherited exact structure. Use a set of labels
consisting of countably many copies of each object and each conflation
of E. Index by finite subsets F, ordered by inclusion. Ignore a label
if its object or conflation is outside T.

We construct P_F in T by induction on |F|. Require the comparison from
P_F to the limit M_F of the diagram on all proper subsets of F to be
a deflation in T. The empty limit is zero. Here is why these limits
are available. In the proper-subset diagram take any downward closed
set of indices. Build its limit by adjoining indices S one at a time,
all proper subsets of S having already been added. If the old limit
is L, the new one is

    L ×_{M_S} P_S.

It exists by pullback of the deflation P_S↠M_S in T and projects by
a deflation to L. The same procedure starting with the downward closure
of one index proves that the limit projects by deflations to each
object of the diagram. Thus all the eventual transitions are deflations.

To construct the next comparison start with M_F. For each conflation
label Y↪Z↠P_S in F whose terms belong to T and each proper subset S
with the indicated last object, pull back the deflation Z↠P_S along
the current map to P_S. Keep the resulting new object over M_F.
There are finitely many steps, and the lifts already obtained persist
by composition. Finally add, as direct summands, the objects of T
named by the object labels in F. This gives P_F↠M_F and completes
the induction.

Every object of T is a summand of some stage, so T(P)=T and condition
1 holds. For 2 the given conflation has all terms in T by extension
closure. Enlarge the index i by a fresh label for this conflation.
The construction at this larger finite set supplies the lift.
This proves the theorem, including over uncountable categories.

## Ordinary objects as a special case

If T=Fac M with Ext¹_E(M,Fac M)=0, take the increasing family of sums
M^n with projection transitions. The tests reduce to the familiar Ext
vanishing. In the finite p-group example take the stages
(ℤ/p^n)^n with coordinate reduction and projection. They satisfy 1
and generate the class. Given a kernel Y killed by p^b, a lift of
each cyclic generator through an extension has order dividing p^{n+b},
so the transition from stage n+b lifts. This illustrates why condition
2 can hold with no nonzero projective among the stages.
