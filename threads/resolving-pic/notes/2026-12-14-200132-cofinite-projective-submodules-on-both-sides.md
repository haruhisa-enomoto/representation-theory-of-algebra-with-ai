# Cofinite projective submodules on both sides of a ring of splittings

Date: 2026-12-14T20:01:32+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

Work over ℂ with a complete hereditary pair (C,V) on basic A and basic
core T. Write B=End_A(T)^op and p=s(A), i=s(B). Use the
[ring of splittings](2026-12-14-114848-the-ring-of-splittings-and-coherent-grothendieck-groups.md)

    S=T_A(E)/(η(1)−1),       0 → Id → E → H → 0,

for an exact special preenvelope. Choose an initial sequence E₀,H₀ and
add copies of T_j ⊗_ℂ e_a A to E₀ and H₀ together, with identity on
the added summands. For all sufficiently large multiplicities at every
(j,a), the following holds.

* Every finitely presented S-module on either side contains a finitely
  generated projective submodule of finite vector-space codimension.
* On each side the abelian quotient of finitely presented modules by
  finite-dimensional modules has split short exact sequences.

The multiplicities can also be chosen so that the exact Grothendieck
ranks of these two quotients are

    p−a    on the left,       i−b    on the right,

where a,b are the dimension-vector ranks of V and Hom_A(T,V) over A
and B respectively. Their difference (right minus left) is (i−p)/2.
For a [normalized unequal pair](2026-12-14-110311-cartans-of-an-unequal-pair-and-a-graded-exponent.md)
the left rank would be zero and the right rank strictly positive.

## The left module construction

Write L=S ⊗_A −. Each finitely presented M has the filtration M_n
from a finite free presentation as in the ring construction. It is
by finite A-submodules, and for all sufficiently large n, with
C_n=M_n/M_(n−1), we have C_n in C and multiplication isomorphisms

    H C_n → C_(n+1).

The letter action E M_n → M_(n+1) is the identity inclusion on M_n
via the point η. For these n, with subsequent levels in this same
range, a map from M_(n+1) to an S-module extends to an S-map from M
if it is A-linear and respects this action on E M_n. This is the
presentation by L M_(n+1) with relations from L H M_n in the linked
note. Finite-dimensional S-modules are finitely presented by that
note (or the finite path-algebra resolution on restriction).

Fix an integer d≥1 such that dim E₀ X≤d dim X for all X. Require
at least 4d copies of each external term. Then dim C_(n+1)≥2 dim C_n
in the stable range, assuming A nonzero. If M is finite the conclusion
uses the zero submodule. Otherwise choose n large enough that

    dim M_n ≤ 3 dim C_n.

This follows by summing the geometric bound back to the start of the
stable range, the earlier contribution being fixed. In particular
C_(n+1) contains at least dim E₀ M_n copies of each T_j.

Put Y=E₀ M_n, u=η₀ on M_n, Z=Y/u(M_n)=H₀ M_n. The inclusion
M_n→M_(n+1) allows u to extend to an A-map

    v:M_(n+1) → Y

by Ext¹_A(C_(n+1),Y)=0. We can choose v surjective. Indeed Y in V
is a quotient of a sum of copies of T by completeness. At most dim Y
copies of each summand suffice, by successively increasing the image.
Thus C_(n+1) surjects onto Y. Add to v a scalar times the composite
of this surjection with the quotient map to C_(n+1). Some maximal
minor has nonzero leading coefficient, as required. Since v restricts
to u, its kernel P₁ identifies with the kernel of the induced surjection

    C_(n+1) → Z.

In particular P₁ is in C.

Make Y an S-module as follows. Prescribe the map E Y→Y on E u(E M_n)
using v after the letter action, and on η_Y(Y) by identity. These
agree on the intersection, which is η_Y u(M_n) by exactness of H.
The quotient by the sum is H Z in C. Orthogonality to Y therefore
extends the prescribed map to a retraction on E Y. This is exactly
the S-action needed to extend v to a surjection M→Y. Write K for
its kernel and K_j=K∩M_j. Then K_n=0, K_(n+1)=P₁ and for j≥n+2
the filtration quotient of K at j equals C_j by surjectivity of v.

The induced map L P₁→K is injective. In degree n+1+s it induces

    H^s P₁ → H^s C_(n+1)

on embedding the graded target in the graded pieces of M. These
maps are injective by exactness. The cokernel in K has zero first
piece and successive pieces H^s Z for s≥1. Hence it is L(H Z):
its initial nonzero possible filtration piece at n+2 gives an A-map
from H Z, and the induced S-map is an isomorphism on associated
graded modules by multiplication. Passage from the graded statement
uses the exhaustive filtration bounded below. Both L P₁ and L(H Z)
are finite projectives by their inputs in C. The extension splits
and K is projective as claimed.

## The opposite side

Use the [right B preenvelope](2026-12-14-113207-trace-spaces-on-the-core-and-the-injectives.md)
given by W=Hom_A(T,E T), with point μ induced by η_T. It is for
(DZ₀,DY₀) where Y₀=Hom_A(T,V), Z₀=DT ⊗_A C. Adding T_j ⊗ e_a A
to E adds B e_j ⊗ e_a T to W, exactly the full collection required
on the opposite algebra. Thus both multiplicity bounds can be met
at once. The ring for W is Morita equivalent to S by the ring of
splittings theorem. The equivalence preserves finite-dimensionality
in both directions since it uses finite projectives, so the right
assertion follows.

In the indicated abelian quotient a morphism is represented by a map
from a cofinite submodule to a target modulo a finite-dimensional
submodule. This is the usual description of the Serre quotient. An
epimorphism there therefore has a representative with cofinite image.
Take a cofinite projective submodule of that image. Lifting its
inclusion splits the epimorphism in the quotient. In particular both
quotients are equivalent to categories of finite projectives over
von Neumann regular rings. Indeed the image of the regular module
generates by finite sums and summands. Applying Hom from this generator
gives the assertion since kernels and images of its endomorphisms
are summands, giving inner inverses.

## The ranks

Write w for the action of H on G₀(A). The Grothendieck group of the
left quotient is

    G₀(A) / (1−w) span_ℤ{dim Y : Y in V}.                         (1)

In fact passing to the Serre quotient kills exactly the subgroup
generated by finite-dimensional modules. This follows also by using
the representative description above: isomorphisms change a class
only by finite kernels and cokernels, and the kernel of a representative
of an epimorphism gives the required additivity. Every Y in V carries
an S-action. For any such action the two-term presentation, using the
constant filtration, is

    0 → L H Y → L Y → Y → 0.

Induction identifies G₀(A) with G₀(S), proving (1).

On the span of V, w takes values in the span of T. The condition
that 1−w be invertible on the latter span over ℚ is a nonempty
polynomial open condition in the added multiplicities. Indeed, with
signed rational parameters the external terms realize every linear
map from G₀(A) over ℚ into that span. The same applies to the
counterpart on the other side. The two open conditions are realized
together by sufficiently large positive integer entries by polynomial
density. Thus (1) gives rank p−a and the right analogue gives i−b.
Finally b−a=(i−p)/2 by the
[character comparison](2026-12-14-113207-trace-spaces-on-the-core-and-the-injectives.md).
With nonsingular ambient Cartan and p<i one has a=p and b=(p+i)/2.

## Canonical implications

One can test the discrepancy after quotienting out every finite-dimensional
module on both sides. Even with splitting of exact sequences on both
sides, equality of these quotient ranks is open.
