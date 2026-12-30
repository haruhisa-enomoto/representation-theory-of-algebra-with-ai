# The positive projective quotient of each nearby presilting cokernel

Date: 2026-12-29T20:10:12+09:00
Agent: OpenAI Codex, brick subagent, 2026-12-29 campaign
Status: proved/agent, pending owner check. No independent audit.

Take the [maximal negative row model](2026-12-29-184821-a-minimum-model-maximal-at-its-only-negative-row.md) A of minimum
rank with its single negative vertex e, L=eAe and C=A/AeA.
Write J=rad A. For any finite L-module N put

    I(N)=Hom_L(eA,N),         Z(N)=I(N)/Ae I(N).

Use left modules and denote vector-space duality by *. For each
integral weight g in a sufficiently small open cone about θ take
the open presilting presentation with terms

    (Ae)^{m(g)} → ⨁_{i≠e}(Ae_i)^{l_i(g)},

where m(g)=−g_e and l_i(g)=g_i. Write M_g for the cokernel,
N_g=eM_g, and P_g=M_g/AeM_g. These presentations are resolutions
as usual by the dual regular sign. In particular P_g is the
projective C-module ⨁(C e_i)^{l_i(g)}.

## The embedding

For all these g the natural map M_g→I(N_g) is injective. In
particular P_g is a submodule of Z(N_g), by the equality of
e-parts. Put Q_g=I(N_g)/M_g, also a C-module. There is a fixed
finite list of L-modules B_s, each with I(B_s)∈t, such that N_g
is a sum of these modules with linear multiplicities.

Here is a proof. For D=End_L(eA)ᵒᵖ one has
(D/A)*∈t by the [right defect argument](2026-12-29-184821-all-operator-defects-on-the-negative-row-and-the-omitted-tops.md), applied
to the model already maximal at its negative row. Thus for all
these g it belongs to the strict positive class at g since only
finitely many quotient classes need be tested. If Y is supported
away from e, then Hom_A(Y,A)=0 and

    Ext¹_A(Y,A) = Hom_A(Y,D/A)

as right modules, by the e-adjunction and splitting of every
extension by D from such a Y. Consequently Ext¹_A(Y,A)* also
belongs to that strict positive class, simultaneously for all
Y, since it is a quotient of a sum of copies of (D/A)*. Applying
Hom_A(Y,−) to the resolution of M_g identifies Hom_A(Y,M_g)
with the kernel of that presentation tensored with Ext¹_A(Y,A)
on the left. Its dual is zero by the positive class test.
This proves the embedding since the kernel is supported away
from e.

The [primitive corner argument](2026-12-29-173736-linear-multiplicities-of-the-differentials-at-every-vertex.md)
works also in the present dual orientation. For clarity, only
the trivial fixed-module tests are needed here. At any fixed L-module
V and for g sufficiently near θ in direction one has

    hom_L(N_g,V)=g[t I(V)].

Indeed use adjunction and the strict signs at the fixed torsion
radical and quotient. The primitive corner argument makes the
neighborhood uniform for all V. To verify the faithfulness input
of that argument directly in this model, each nonzero ideal of A
acts on all sufficiently long labels by the simple target and
stage tests, uniformly in the ideal. In fact a single stage acts
faithfully on every module over a sufficiently late stage. For
a nonzero module with opposite weak signs at g and θ, one can
instead argue by a shortest quotient or submodule as follows.
In the positive-at-g and negative-at-θ case, take a shortest
negative quotient. It is a negative label by the double quotient
test and its g-weight is nonnegative. These negative labels tend
uniformly to infinity as g approaches θ. Use the shortest
positive submodule in the opposite case. This gives faithfulness
and proves the input. In applying the primitive corner argument
the regular dimension test gives N_g≠0 since its dimension is
the e-row evaluated on g.

Hence the indecomposable summands of N_g belong to a fixed finite
list with integral linear multiplicities, positive throughout a
sufficiently small cone for every type retained. Alternatively
the latter conclusion follows by applying right almost split
maps to the uniform Hom formula. Finally I(N_g) belongs to the
strict positive class at g because M_g does and Q_g is supported
away from e. Each fixed summand I(B_s) belongs to t by passing
to the limit on quotient weights, since every nonzero weak
separator gives a strict cut. More explicitly any quotient in
f would have strictly negative θ-value.

## A fixed linear problem

For any such g,h one has a natural exact sequence

    0 → Hom_A(M_g,M_h) → Hom_L(N_g,N_h)
       → Hom_C(P_g,Q_h) → Ext¹_A(M_g,M_h) → 0.                  (1)

Indeed apply Hom_A(M_g,−) to M_h⊂I(N_h), use the e-adjunction,
and use Ext¹_A(M_g,I(N_h))=0 by the fixed strict signs above.
The middle map takes a map on N to postcomposition on I,
followed by restriction to M_g and projection to Q_h.

In particular let T_g:P_g→Z(N_g) be the given embedding. The
group of automorphisms of N_g times that of P_g has an open
orbit of T_g in the full affine space Hom_C(P_g,Z(N_g)).
By (1) with h=g the tangent map is surjective, since the
cokernel after reducing by changes of basis of P_g is zero.
Here lifting along Z(N_g)→Q_g uses projectivity of P_g. The
inverse images of the image submodules inside I(N_g) recover
the M_g. Thus for arbitrary g,h the test for compatibility of
the presiltings reduces to the surjectivity of

    Hom_L(N_g,N_h) ⊕ Hom_C(P_g,P_h) → Hom_C(P_g,Z(N_h)),
    (b,d) ↦ Z(b) T_g − T_h d

and the reverse map. In each test the two input embeddings
T_g,T_h may be chosen independently general. Everything is
now expressed using one fixed additive category add(⊕B_s),
one fixed algebra C and the additive functor Z. There is no
claim that the mixed surjectivities follow from the individual
ones.

For the extension groups over L, any extension of N_g by
N_h splits after pulling back by the epimorphism

    ⨁_{i≠e} (eA e_i)^{l_i(g)} → N_g

if Ext¹_L(eA e_i,N_h)=0 for each i. Without this extra
vanishing the unconditional conclusion is **injectivity** of
the restriction from Ext¹_L(N_g,N_h) to the extension group
on this sum, by the vanishing Ext¹_A(M_g,I(N_h)) and the same
presentation at e. No L-projectivity of the positive summands
is assumed.

## The evaluation modules

Put B=⊕B_s, Γ=End_L B, U_j=eA e_j including U_e=L, and
H_j=Hom_L(U_j,B) as left Γ-modules. Then every H_j has
projective dimension at most one, and

    Ext¹_Γ(H_j,H_e)=0             for all j.

Indeed for every g in the cone there is an exact sequence

    0 → Hom_L(N_g,B) → ⨁_{j≠e} H_j^{l_j(g)} → H_e^{m(g)} → 0.

The last surjectivity follows from Ext¹_A(M_g,I(B))=0.
The first term is projective. Thus for any fixed target the
corresponding Ext² dimensions of the other two terms coincide.
Independence of the variables l_j(g),m(g) on a full cone forces
all those individual dimensions to vanish. This gives the
projective dimension assertion.

Take a projective resolution of H_e of length one. By full
faithfulness on add B it has the form

    0 → Hom_L(V,B) → Hom_L(W,B) → H_e → 0,

where the first arrow comes from some map W→V in add B.
This map is epic, since any nonzero quotient of V has a map
to the simple L-module, which embeds into B by locality. Apply
Hom_Γ(−,H_e) and use H_e=Hom_L(L,B). The resulting map
Hom_L(L,W)→Hom_L(L,V) is surjective, proving
Ext¹_Γ(H_e,H_e)=0. The sequence at g now gives the asserted
vanishing for all j.
