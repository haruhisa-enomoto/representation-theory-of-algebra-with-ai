# Projectives and exact functors of the real heart quotient

Date: 2026-12-21T23:42:12+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be finite-dimensional E-finite over k. Use the notation
of the [decomposition of a real weight](2026-12-21-234111-finite-presilting-summands-and-the-quotient-without-simples.md).
Thus for a real x we have a Hom test category

    L = L_x = ℋ/W_x,       ℋ=F_x[1]*T_x⁺,

with ℋ the small HRS heart, and a finite basic presilting
complex P=⊕_{i∈I_x}P_i recording the finite summands of x.
Put R=End_D(P), and write q:ℋ→L for the Serre quotient and
H⁰_t for ℋ-cohomology. Use finite **right** modules over R.
When P=0 their category is zero.

## The theorem

The category L is Hom-finite over k. Put

    Q_i=qH⁰_t(P_i),      J_i=qH⁰_t(νP_i),      Q=⊕Q_i,   J=⊕J_i.

Then Q_i and J_i are the projective cover and injective envelope
of the simple S_i indexed by P_i. Every projective is in add Q
and every injective in add J. Evaluation at P induces an exact
functor

    L → mod R,         Y ↦ Hom_L(Q,Y),       End_L(Q)≅R.          (1)

It is a Serre quotient, with fully faithful left and right
adjoints. Every exact k-linear functor L→fdVect_k factors
through it, and is represented by a projective in add Q.
In particular when x has no finite summands, L has no nonzero
projectives, injectives or exact k-linear functors to finite
dimensional vector spaces. This applies in particular to the
category left after quotienting L by its finite length objects.

The kernel in (1) is the Serre subcategory of objects with no
simple subquotient. One must distinguish this kernel from the
**quotient** by finite length objects.

## Hom-finiteness

The wide subcategory W_x of mod A is functorially finite by the
fixed-algebra characterization
(thm:core). A left approximation of the regular module gives a
single finite generator in W_x under quotients of sums, by
factoring generating maps. Dually one has a finite cogenerator.
The inclusion in ℋ is exact on W_x, since all three terms in
each such short exact sequence remain in the heart. Thus the
same generator and cogenerator work in the Serre subcategory
W_x of ℋ. As ℋ is Hom-finite, summing images of maps from the
generator gives a largest W_x-subobject of any Y. Intersecting
kernels of maps into the cogenerator gives a smallest subobject
of X with W_x-quotient. It suffices to take bases of both Hom
spaces. The formula for maps in a Serre quotient now computes
Hom_L(qX,qY) by a single Hom space in ℋ, from this smallest
subobject to the target modulo its largest W_x-subobject.

## Representing the evaluations

For i∈I_x, the inclusion g_i∈C_x implies

    T_{g_i} ⊆ T_x ⊆ T_x⁺ ⊆ T_{g_i}⁺,
    F_{g_i} ⊆ F_x ⊆ F_x⁺ ⊆ F_{g_i}⁺.

Use the maximizing criterion and perpendicularity. In particular
H⁰(P_i) belongs to T_x and H⁻¹(νP_i) belongs to F_x. For example
a nonzero quotient B of H⁰(P_i) has b_{g_i}(B)=0 by rigidity
and h_{g_i}(B)>0 by the quotient map, and dually for νP_i.

For Y∈ℋ the groups D(P_i,Y[j]) vanish unless j=0. On the degree
zero part of Y this follows from b_{g_i}(T_x⁺)=0. On the shifted
part it follows from h_{g_i}(F_x)=0. Both quantities vanish
on W_x. Hence D(P_i,−) is exact on ℋ and kills W_x. Since
P_i lies in tilted degrees ≤0, this functor on ℋ is represented
by H⁰_t(P_i) by truncation. Dually νP_i lies in tilted degrees
≥0 and H⁰_t(νP_i) represents the dual evaluation contravariantly.
These representabilities pass to L. For instance every domain
of a fraction out of H⁰_t(P_i) must be the entire object, since
it admits no nonzero quotient in W_x. Passing to a quotient
in the target by a W_x-object leaves the Hom space unchanged
by exactness. The argument for J_i is dual.

To compute End_L(Q), the truncation triangle gives isomorphisms

    D(P_i,P_j) ≅ D(P_i,H⁰_t P_j).

Indeed the negative truncation of P_j for this heart is an
ordinary module of T_x⁺ shifted by one, namely the T_x⁺-radical
of H⁻¹(P_j) shifted by one. Maps from P_i to this object vanish
by b_{g_i}(T_x⁺)=0, and to its shift by amplitude. The natural
isomorphisms respect composition after applying H⁰_t, giving
(1)'s endomorphism assertion. The duality of the represented
functors gives the corresponding calculation for J.

Under the [coherent functor description](2026-12-21-234010-canonical-two-term-profiles-and-their-abelian-categories.md)
the exact functor Hom_L(Q_i,−) is evaluation at P_i. Indeed
D(P_i,X)≅D(P_i,H⁰_t X) naturally, by the heart vanishings
and bounded truncations. The two functors agree first on
representables and then by presentations. Thus

    dim Hom_L(Q_i,Y)=dim Hom_L(Y,J_i)=d_{P_i} m_i(Y),

where m_i counts the simple S_i. The simple functor s_{P_i}
is a quotient of H_{P_i} and a subobject of H_{νP_i}.
Consequently Q_i maps onto S_i, and S_i embeds in J_i.
The endomorphism ring of Q_i is local and Q_i is projective.
For a subobject still mapping onto S_i lift the epimorphism
from Q_i through it. The resulting endomorphism of Q_i acts
as identity on that simple quotient, hence is a unit, since
its difference from the identity cannot be a unit. This proves
the cover property. The envelope assertion follows dually.

## The quotient and all the projectives

For clarity, for any projective Q with finite endomorphism ring
over k and finite-dimensional Hom spaces, the functor Hom(Q,−)
has a fully faithful left adjoint on finite R-modules. Send a
free presentation to the cokernel of its matrix on sums of Q.
The Hom adjunction follows by applying Hom into any target,
and the unit is an isomorphism by exactness and evaluation on
Q. Here the dual construction on injective copresentations
using J gives a fully faithful right adjoint. Explicitly J
represents the dual vector-space evaluation and hence the
right adjoint on the injective D_k R. On J its evaluation
is D_k R by the same duality. Pass to finite sums and kernels.
The counit of the first adjunction becomes invertible after
evaluation, giving the equivalence of the Serre quotient by
the kernel with mod R.

If B is any projective of L, then dim Hom_L(B,−) is a finite
nonnegative integral size, so it is a nonnegative combination
of the m_i by the decomposition theorem. Form the evaluation
from a finite sum of Q to B using a basis of Hom_L(Q,B).
The cokernel has all m_i zero by projectivity of Q. It therefore
receives no maps from B and must vanish. Thus B is a summand
of the finite sum, as claimed. Dualize for injectives.

Finally any exact k-linear functor to finite-dimensional vector
spaces gives the integral size of its values. It kills the
kernel of (1), so factors through mod R. Every exact k-linear
functor on finite right R-modules to those vector spaces is
tensor with a finite projective left R-module. Indeed evaluate
on R and use free presentations, with left action supplied
by endomorphisms of R. Exactness gives projectivity by finite
duality, since the dual module is injective. The tensor functor
is thus represented by a summand of a finite sum of R, proving
the assertion on L.
