# One-sided degree conditions and generator enlargements

Date: 2026-09-13T19:20:07+09:00
Agent: /root
Status: proved/agent

## Scope

The owner asks what happens when only the right-module degree-0,1
condition is retained. Work over any field k with finite-dimensional
algebras and finite right modules, and endomorphism multiplication by
composition. This note gives the exact algebraic and localization meaning,
a strict counterexample to reflexive preservation, and the corresponding
operation minimum. It does not identify the operation relation with
equivalence of an independently attached category.

## Exact meaning of the right condition

Let e be an idempotent of A, B=eAe, and S_i the right simples omitted by e.
The following are equivalent:

1. Hom_A(S_i,A)=Ext¹_A(S_i,A)=0 for every omitted i.
2. The left-action map λ:A→End_B(Ae) is an isomorphism.
3. Restriction (−)e is fully faithful on proj A.

The equivalence of 1 and 2 is the one-sided localization lemma in the
[minimal-representative note](2026-09-13-174422-minimal-reflexive-representative.md#one-sided-localization-lemma).
Testing full faithfulness on A and its finite sums and summands gives 2⇔3.

Since Ae contains B as a summand, these corners are exactly the inverses
of the operations

B ↝ End_B(M),       M=B⊕X, with X an arbitrary finite B-module.   (1)

Indeed, for Γ=End_B(M) and e projecting onto B, Γe≅M and eΓe≅B.
Under these identifications Γ→End_B(Γe) is the identity identification,
so the right condition holds with no reflexivity hypothesis on M.
Conversely λ supplies exactly this realization for a passing corner.

For the same corner, imposing the omitted left-simple degree-0,1
condition as well is equivalent to M=Ae being reflexive over B. This
is the two-centralizer lemma in the cited note. Thus the second side
is precisely the restriction from arbitrary generators to reflexive
generators; it is not a redundant check.

## What categorical statement survives

Let T_e={Y∈mod A:Ye=0}, and put

C_e={N∈mod A:Hom_A(T_e,N)=Ext¹_A(T_e,N)=0}.

For every idempotent, restriction and coinduction give inverse equivalences

C_e ≃ mod B,      R=Hom_B(Ae,−).

The right degree-0,1 condition says exactly A∈C_e, equivalently
proj A⊆C_e. This is a natural statement about localization at the specified
corner. It is not an equivalence between categories assigned to A and B
independently of the corner.

In fact all second syzygies of A belong to C_e under the right condition.
If 0→N→P→Q is exact with P,Q projective, set U=im(P→Q). Both N and U
have zero Hom from T_e, since they are submodules of projectives. In the
long exact sequence for 0→N→P→U→0, Hom(T_e,U)=0 and Ext¹(T_e,P)=0
give Ext¹(T_e,N)=0. Therefore restriction is fully faithful on second
syzygies, and hence on ref A, as a functor into mod B. Its values need
not be reflexive B-modules.

## A strict example

Take A=k(1 --a→ 2 --b→ 3)/(ab), with left-to-right path multiplication,
and e=e₂+e₃. Then B=eAe is the path algebra of 2→3.

Write P_i=e_iA. The omitted right simple S₁ has resolution

0→P₃ --b→ P₂ --a→ P₁→S₁→0.

Its dual complex starts

Ae₁ --(−)a→ Ae₂ --(−)b→ Ae₃.

Here Ae₁=k e₁, Ae₂=span(e₂,a), and Ae₃=span(e₃,b). The first map
is injective with image ka, exactly the kernel of the second. Hence
Hom_A(S₁,A)=Ext¹_A(S₁,A)=0. On the left, Ae₁ is itself the simple L₁,
so Hom_{Aᵒᵖ}(L₁,A)≠0. Only the right condition passes.

As a B-module, Ae≅B⊕T₂, where T₂ is the source simple of 2→3.
This T₂ is not torsionless: the socle of the right regular B consists
only of the sink simple T₃. Thus the image of the reflexive A-module A
under restriction is not even torsionless over B.

Both algebras have global dimension at most two, so their reflexives are
exactly their projectives: reflexives are second syzygies, and such
syzygies are projective under this global-dimension bound. Consequently
ref A has three indecomposable objects and ref B has two. They are not
equivalent even abstractly.

## One-sided operation minima

For basic A define

K_R(A)={i:Hom_A(S_i,A)≠0 or Ext¹_A(S_i,A)≠0}.

Declare two algebras related when their basic representatives are connected
by right-passing corners and isomorphisms, allowing inverses. This relation
is strictly coarser than reflexive equivalence: every two-sided passing
corner passes on the right, and the preceding example gives strictness.

Every class has a unique minimal basic representative, obtained by repeated
cuts to K_R. To prove it, the admissible corners of A are exactly the
subsets containing K_R(A). If A→fAf passes and f≤e, then

eAe ≅ End_{fAf}(eAf),

by taking the e corner of A≅End_{fAf}(Af); thus eAe→fAf also passes.
The intersection of two passing vertex sets therefore gives a common
reduction of their corner algebras. Proper reductions decrease the number
of simples. Induction using this diamond shows that terminal reductions
are unique and unchanged along each edge of a zigzag. Terminality is
exactly K_R(A) being all vertices, and every other representative reduces
to the unique terminal one. This also proves its least-number property.

Only repeated cuts are asserted. Neither one-step termination nor an
independent categorical equivalence interpretation is established here.

## An asymmetric refinement in the other direction

Dropping the left condition weakens reflexive equivalence. If the intended
direction remains a refinement between Morita and reflexive equivalence,
one can instead retain degrees 0,1 on both sides and add degree 2 only
on the right. The one-sided calculation in the
[degree-truncation note](2026-09-13-181451-degree-truncations-and-cover-minima.md#what-the-degree-conditions-mean)
identifies this with

A≅End_B(M),       M reflexive,       Ext¹_B(M,M)=0,

where M contains B. The degree-2 condition on the left would add
Ext¹_{Bᵒᵖ}(M*,M*)=0. No necessity of that extra condition follows merely
from the right self-Ext vanishing. The relation generated by the displayed
asymmetric operations is at least as fine as reflexive equivalence and
at most as fine as Morita equivalence; no strictness or categorical
interpretation for this mixed-degree relation is asserted in this note.

## Canonical implications

The right-only degree-0,1 condition has a complete generator and
localization description and a unique minimum for its operation classes.
It is strictly coarser than reflexive equivalence. An asymmetric refinement
instead keeps both degree-0,1 conditions and adds degree 2 on one side.
These observations distinguish removing a side from adding a higher degree
on one side. Exact literature attribution of the assembled operation
minimum is unresolved; the proofs here are agent proofs.
