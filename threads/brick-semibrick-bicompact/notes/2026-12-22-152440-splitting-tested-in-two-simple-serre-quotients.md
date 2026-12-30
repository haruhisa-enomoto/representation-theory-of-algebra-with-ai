# Splitting tested in two-simple Serre quotients

Date: 2026-12-22T15:24:40+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Use the [lattice C of occurrences of W=Filt S](2026-12-22-152244-the-lattice-and-pair-filtrations-after-fixing-an-arbitrary-semibrick.md)
in any J=[a,b], with E=b∩a^⊥∩{}^⊥W∩W^⊥. Thus S is any
semibrick in b∩a^⊥, over any field. For x∈C write

    T_x=E∩s_x,               F_x=E∩u_x^⊥.

Fix a subinterval [v,w] in C. A brick of E is mixed here
when it lies neither in T_w nor in F_v. Let P,N run
through Hom-orthogonal pairs of bricks with

    P∈T_w∖F_v,               N∈F_v∖T_w.

Set Y=Filt(S∪{P,N}) and let Q:Y→Y/W be the Serre quotient.

## The criterion

There are no mixed bricks in E iff for every such pair

    Ext¹_{Y/W}(QN,QP)=0.                                           (1)

Equivalently, in C one has

    (x∨v)∧y ≤ x∨(w∧y)                for every x≤y.

Equivalently x↦(x∧w,x∨v) reflects order. In particular
at v=w we get a left modularity test after fixing S.
For S empty this recovers the [ordinary test](2026-12-22-151918-the-shortest-brick-crossing-a-torsion-pair-and-a-converse-splitting-test.md)
when the testing interval is contained in J.

For **every** mixed brick B there is such a pair failing
(1) with nonzero Hom(P,B) and Hom(B,N), and a mixed section
of B in E of the form

    0 ⊂ P ⊆ D ⊂ M,          D/P∈W,          M/D≅N.               (2)

Here P,N are the indicated bricks, the top of M in Y
is N, the socle P. Its image in the Serre quotient is a
nonsplit extension. In particular each shortest mixed B
itself has this form.

## Two preliminary observations

For a brick B∈E write j_B for the least x with B∈T_x,
and m_B for the greatest x with B∈F_x. They exist by
the endpoint formulas. For bricks P,B in E one has

    j_P≤m_B   iff   Hom(P,B)=0,

since s_{j_P}=a∨tors(S,P). When y≰x there is a brick in
T_y∩F_x by the lattice theorem. If the two coordinates
of y are at most those of x then this brick is mixed.
Failure of the lattice inequality likewise gives a brick
in the torsion side for (x∨v)∧y and the free side for
x∨(w∧y). It is mixed.

Conversely the largest element strictly below j_B is
j_B∧m_B by the predecessor formula in that theorem. Dually
the least element strictly above m_B is j_B∨m_B. For a
mixed B take x=m_B and y=j_B∨m_B. Then v≰m_B and
j_B≰w. Hence x∨v≥y. For the other test, if y∧w≰x
there is a brick in T_{y∧w}∩F_x. It must be B by the
cover test, contradicting j_B≰w. Thus x and y violate
both lattice tests.

In the Serre quotient, Q restricts to a fully faithful
functor on the objects orthogonal to W on both sides.
Indeed in the formula for morphisms one restricts the
source by a quotient in W and factors the target by a
subobject in W. Both operations here must be trivial.
Every object of the quotient has such a representative,
by removing nonzero subobjects or quotients in W until
neither is possible. Also QP,QN are the two simples, by
exactness and the same formula on simples. Thus a nonsplit
extension in (1) gives a brick M in E with P-subobject
and N-quotient. The maps lift by full faithfulness, and
the middle section D/P lies in W by exactness. This M
is mixed since its inclusion rules out F_v, and its
projection rules out T_w. Conversely any (2) in E with
the indicated top and socle gives a nonsplit extension
since maps in the reverse direction would lift.

## Narrowing within C

Given mixed B put

    h=v∨j_B,                 l=w∧h∧m_B.

Work in [l,h], testing at [l∨v,w∧h]. The effective
category is T_h∩F_l. The brick B is there and is still
mixed. Within this category membership in T_w and F_v
is equivalent to membership in T_{w∧h} and F_{l∨v},
respectively. This uses the two endpoint formulas.

By the [pair filtration theorem with S fixed](2026-12-22-152244-the-lattice-and-pair-filtrations-after-fixing-an-arbitrary-semibrick.md#bricks-at-every-cut),
B has a filtration by S and two smaller Hom-orthogonal
bricks of T_h∩F_l, both used. If one of these is mixed,
repeat inside [l,h] with the new testing interval. The
lattice theorem identifies this with the same construction
over [u_l,s_h], still fixing S. This terminates by length.

Let C′ be the last mixed brick. Both final factors cannot
belong to T_w, or both to F_v, since the ambient torsion
and free classes contain S and are extension closed.
Thus they have the indicated types P and N. The formulas
for the last narrowing give nonzero maps P→C′ and C′→N.
Indeed already in the first narrowing Hom(P,B)=0 would
give j_P≤w∧h∧m_B=l, impossible. Hom(B,N)=0 would give
m_N≥v∨j_B=h, also impossible. This proves the two
assertions both at the last step and for the original B.

Now C′ is in Y. The two maps exhibit P in its socle
and N in its top there. Neither S nor the other type
can occur in the respective top and socle by orthogonality
to W and brickness. To obtain (2), take a minimal subobject
of C′ in Y having N as a composition factor. It has simple
top N, exactly one N, and contains P in its socle. Divide
it by a maximal subobject with no P factor. The resulting
object M has P as its simple socle, exactly one P and
still N as simple top with no other N factor. Indeed any
proper subobject before division has no N factor, and
any nonzero subobject after division has a P factor.
These facts give (2), and M is orthogonal to W on both
sides. It is a brick, since no proper subobject can be
a nonzero quotient. This proves the criterion and the
assertions on sections.
