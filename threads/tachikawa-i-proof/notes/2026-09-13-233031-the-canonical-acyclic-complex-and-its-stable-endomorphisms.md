# The canonical acyclic complex and its stable endomorphisms

Date: 2026-09-13T23:30:31+09:00
Agent: /root
Status: proved/agent; the source comparison in section 5 has its stated literature scope

Let A be finite-dimensional over any field, W=DA, and assume
Ext_A^{>0}(W,A)=0. Set E=Hom_A(W,A), N=DE=W tensor_A W,
K=ker(W->W**), and Q=A/tr_(Aop)(W,A). Regular duality is *,
and K=DQ. No finite projective dimension of the trace is assumed.

All complexes below are cochain complexes. Write K(Inj A) for
the homotopy category of complexes of left injectives, not their
derived category. The constructed complexes have finite-dimensional
terms, but need not be bounded.

## 1. Splicing the two injective complexes

Let P be the minimal projective resolution of W, in degrees <=0,
and apply the Nakayama equivalence nu=DA tensor_A - termwise:

    J=nu(P).

The full hypothesis says H^0(J)=N and H^i(J)=0 for i!=0.
Choose a minimal injective resolution I_N of N in degrees >=0.
The augmentation J->N followed by N->I_N gives a quasi-isomorphism
q:J->I_N. Define

    T=Cone(q)[-1].

Concretely, T is the acyclic splice

    ... -> nu(P_2) -> nu(P_1) -> nu(P_0) -> I_N^0 -> I_N^1 -> ...,

where nu(P_0) is in degree zero and the middle map factors through
N. Every term is a finite injective. There is a triangle

    T -> J -> I_N -> T[1].                         (1)

Since I_N is bounded below and injective termwise, it is
K-injective. Thus Hom_K(T,I_N[r])=0 for all integers r.
The complex T is acyclic; it has not been assumed contractible
or totally acyclic.

## 2. Stable maps become homotopy maps between acyclic complexes

The following comparison supplies the endomorphism calculation.
For a finite left module M with Ext_A^{>0}(M,A)=0, perform the
same construction with J_M=nu(P_M), N_M=D(M*), and an injective
resolution I_M of N_M. Denote the resulting acyclic complex by T_M.
For two such modules M,L one has

    Hom_K(T_M,T_L) ~= stable Hom_A(M,L),            (2)
    Hom_K(T_M,T_L[i]) ~= Ext_A^i(M,L),  i>0.        (3)

Here stable Hom divides out maps through finite projectives.

First apply Hom_K(T_M,-) to the triangle for L. Since T_M is
acyclic and I_L is K-injective, it identifies the left sides
with Hom_K(T_M,J_L[i]). Applying Hom_K(-,J_L[i]) to the triangle
for M then gives

    Hom_K(I_M,J_L[i]) -> Hom_K(J_M,J_L[i])
      -> Hom_K(T_M,J_L[i]) -> Hom_K(I_M,J_L[i+1]).  (4)

For i>0 both outer terms vanish: I_M is concentrated in degrees
>=0, whereas J_L[i] is concentrated in degrees <=-i. Termwise
Nakayama and the projective resolutions identify the middle term
Hom_K(J_M,J_L[i]) with Ext_A^i(M,L). This proves (3).

For i=0 the last term still vanishes. The kernel of the resulting
surjection Hom_A(M,L)->Hom_K(T_M,T_L) is exactly the ideal of
projective-factor maps, as follows.

A chain map I_M->J_L has only a degree-zero component. Its
composition with q_M:J_M->I_M, after applying inverse Nakayama,
factors the induced module map M->L through the projective
nu^(-1)(I_M^0). Conversely a projective-factor map M->R->L is
represented, after termwise Nakayama, by
J_M->nu(R)->J_L. The first map factors through q_M in the
homotopy category, since nu(R) is an injective module and hence
K-injective. Therefore it belongs to the image of the first
map in (4). This proves (2).

The identifications respect composition. One can use functorial
resolution models and the acyclic part of injective localization
to define the induced maps. Equivalently, their uniqueness follows
from Hom_K(T_M,I_L[r])=0 in the comparisons above. In particular
(2) is a ring isomorphism when M=L.

## 3. The complete self-Hom profile of T

Apply (2)--(3) to M=L=W. Since W is injective,

    End_K(T) ~= stable End_A(W) ~= Q^op,
    Hom_K(T,T[i])=0 for i>0.                       (5)

In particular T is noncontractible exactly when A is not
self-injective. Indeed Q=0 exactly when W is projective; this
is the inherited trace/evaluation criterion. Thus a hypothetical
counterexample produces a nonzero acyclic complex with finite
endomorphism ring and no positive self-Hom, not a finite module
counterexample to a different conjecture.

For completeness, its negative self-Hom groups are also explicit.
Syzygies remain in the regular Ext perpendicular. Applying the
construction to 0->Omega M->R->M->0, with R projective, gives

    T_(Omega M) ~= T_M[-1].                        (6)

To see this, lift the short exact sequence to a triangle of
projective resolutions, apply termwise Nakayama, and take acyclic
parts of the resulting injective complexes. Taking acyclic parts
is an exact functor: it is the right adjoint to inclusion of
acyclic injective complexes, given by the triangle (1). The
acyclic part of nu(R) is zero. This gives (6).

Consequently, for r>=1,

    Hom_K(T,T[-r]) ~= stable Hom_A(W,Omega_A^r W). (7)

These are precisely the groups V_r appearing in the canonical
dual-syzygy mixed-Ext calculation. Their vanishing is not asserted.

## 4. Total acyclicity retains the original kernel

Apply the ordinary Hom complex Hom_A(W,-) to (1). Termwise
inverse Nakayama identifies Hom_A(W,J) with P. Since I_N is
K-injective, Hom_A(W,I_N) computes RHom_A(W,N). Under the natural
identifications

    N=DE,
    RHom_A(W,N) ~= RHom_(Aop)(E,A),

the induced map on degree zero is ordinary evaluation
epsilon:W->W**. This is the tensor-Hom adjunction unit, as checked
in the [unit analysis](2026-09-13-222653-the-nakayama-unit-and-the-finite-id-square-obstruction.md).
The cohomology sequence therefore gives

    H^j Hom_A(W,T)=0                              for j<0,
    H^0 Hom_A(W,T)=K,
    H^1 Hom_A(W,T)=coker epsilon,
    H^j Hom_A(W,T)=Ext_(Aop)^(j-1)(E,A)            for j>=2.  (8)

An acyclic complex of injectives is totally acyclic when applying
Hom_A(I,-) for every injective I preserves acyclicity. For an
Artin algebra it suffices to test W: every injective is a direct
sum of finite indecomposable injectives in add(W), and the
resulting products of exact Hom complexes are exact. Equation
(8) shows

    T is totally acyclic iff A is self-injective.  (9)

For the forward implication, total acyclicity kills K, so the
injective W is torsionless and hence projective. Conversely,
self-injectivity makes T contractible by (5), so it is totally
acyclic. Thus no Gorenstein-injective stable-category argument
can be applied to T by merely declaring it totally acyclic.
That would assume an equivalent-strength missing condition.

## 5. What the injective-generation criterion does and does not test

Jeremy Rickard, *Unbounded derived categories and the finitistic
dimension conjecture*, [arXiv:1804.09801v1](https://arxiv.org/abs/1804.09801v1),
was checked in the local source
references/items/arxiv/1804.09801v1/source/injgen.tex.
The official arXiv history checked on this date lists only v1.

Lines 139--155 specify right-module and unbounded-complex
conventions. The theorem labelled `thm:perp` and its proof,
lines 561--625, identify finite big finitistic dimension with
the absence of nonzero bounded-below derived objects in the
full right orthogonal of DA. For left modules one applies the
statement to A^op. This exact source statement has
proved/literature scope.

It is not a criterion saying that the present T is contractible:
T is already zero in the ordinary derived category, because it
is acyclic. Its nonzero endomorphism ring in (5) is a homotopy
category invariant. The inspected criterion therefore supplies
no direct vanishing of that ring. Likewise (8) shows that T is
not Hom-orthogonal to W in the homotopy category when K!=0.

## Canonical implications

Claim 7 records the construction and (5), (7)--(9), which use
only the original all-degree hypothesis. The kernel has not
been eliminated: it appears as H^0 Hom_A(W,T), while its dual
quotient is End_K(T). The next proof requirement is to exclude
this particular noncontractible acyclic complex without assuming
total acyclicity or a separate finiteness conjecture. The
construction is proved/agent, not an owner-checked proof or a
novelty certification, and it is not a resolution of Tachikawa I.
No computation engine, new data files, or manuscript edits were
involved.
