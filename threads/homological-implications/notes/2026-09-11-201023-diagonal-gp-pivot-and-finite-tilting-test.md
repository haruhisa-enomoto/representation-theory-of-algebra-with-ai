# Diagonal Gorenstein-projectivity: a finite tilting test and a failed shortcut

Date: 2026-09-11T20:10:23+09:00
Agent: /root
Status: proved/agent for the displayed reduction and shortcut counterexample;
the selected conjecture remains open.

The root checked the proofs below. Before the owner stopped subagent work,
/root/last_layer_audit independently returned PASS for (1)-(2), the
involution example and its explicit decomposition. That check depends
on claim 150 for finite diagonal Gpd transport; a separate written audit
was not finalized before interruption. The following work continues alone.

## Target and pivot

The owner requested a pivot away from Hanihara-Iyama on 11 September
2026. The new allocation is the formally labelled conjecture of Cruz
and Marczinzik, *A new formula for the classical dominant dimension
using bimodules*, arXiv:2508.18398v2,
source/Bimodules_and_dominant_dimension.tex:1303-1307:

    If finite-dimensional k-algebras A and B are derived equivalent
    and A is Gorenstein-projective over A^e, then B is
    Gorenstein-projective over B^e.

It was already recorded in the [10 September 21:40 canonical-corner
note](2026-09-10-214031-diagonal-gorenstein-projectivity-and-the-canonical-corner-gap.md), before the fixed-pool cutoff. Claim 150 contains the preceding
conditional results and is not a full resolution. The existing free
objective and field permissions remain unchanged. This pivot does not
declare the former conjecture resolved or create another thread.

The [official arXiv page](https://arxiv.org/abs/2508.18398v2) still lists
v2, revised 13 August 2026. The
renewed complete-pagination attempt again returned two citations from
Semantic Scholar, with the correct target, and an exact-title resolution
failure from OpenAlex. The two citing works are the same ones checked
in the 10 September note; neither supplies an eligible matching
settlement. Focused public discovery also found the matching unanswered
[MathOverflow question from 7 May 2020](https://mathoverflow.net/questions/359653/invariance-under-derived-equivalence-of-a-gorenstein-projective-bimodule). This is qualified discovery
coverage, not proof of novelty or complete literature coverage.

## 1. The finite working test

Use finite left modules, A^e=A tensor_k A^op, and D=Hom_k(-,k).
Assume A is diagonal Gorenstein-projective. The checked source gives

    domdim A=infinity,    Ext_A^i(DA,A)=0 for i>0.

Put V=Hom_A(DA,A), with the left action induced from the right action
of DA and the right action from the codomain A. Let T be an arbitrary
bounded tilting complex of finite projective left A-modules, and set
B=End_D(A)(T)^op. Then

    Ext_B^i(DB,B)
      = H^i Hom_A^bullet(T, V tensor_A T).                (1)

Indeed the derived equivalence sends the derived Nakayama image of
T to DB, so the left side is

    Hom_D(A)(DA tensor_A^L T,T[i])
      = Hom_D(A)(T,RHom_A(DA,T)[i]).

For every projective term of T, Ext_A^{>0}(DA,T^j)=0. Finite
totalization therefore computes RHom_A(DA,T) by the termwise
Hom_A(DA,T), naturally identified with V tensor_A T. Since T is
bounded projective, the outer derived Hom is its ordinary Hom complex.
This proves (1), including the indicated module-side convention.

The induced derived equivalence of enveloping algebras gives finite
Gorenstein-projective dimension for B as a B-bimodule, by the bounded
complete-resolution transport already audited in claim 150. For a
finite-Gpd module, positive Gpd is detected by its highest nonzero
Ext into the regular algebra. The diagonal adjunction thus gives

    B is diagonal Gorenstein-projective
      iff H^i Hom_A^bullet(T,V tensor_A T)=0 for all i>0. (2)

If the chosen projective complex T is supported in degrees a through b,
only i=1,...,b-a need testing: the Hom complex has no terms above b-a.
For a fixed presentation and fixed T, this is a finite linear-algebra test. The input that A is diagonal GP is still an
all-degree condition; no finite test for that input is asserted.

If V=A as a bimodule, (2) is the selforthogonality of T; this recovers
the established gendo-symmetric case in claim 150. In general there
is no reason yet that V tensor_A T is orthogonal to T. The present
attack must exploit how V is constructed from DA, rather than treat
it as an arbitrary bimodule or derived autoequivalence.

## 2. Finite order does not repair concentration

A possible repair would replace the unit condition V=A by invertibility
and a finite-order condition, and try to deduce concentration of its
transport from nonnegative cohomology. The following example disproves
that general implication. It does not have diagonal-GP input.

Let A=kQ, where Q has arrows 2->1 and 2->3. Use the path convention
in which left modules are representations with arrow maps in the
displayed directions. Write P_i for the indecomposable projectives:

    P_1=S_1,    P_3=S_3,    dim P_2=(1,1,1),

with both arrow maps of P_2 equal to the identity. Put

    M=P_2/P_1,       N=P_2/P_3,
    T=P_2 direct_sum P_3 direct_sum M.

The sequence 0->P_1->P_2->M->0 shows pd M=1. Applying Hom(-,T)
shows Ext^1(M,T)=0: the restrictions from Hom(P_2,P_2) onto
Hom(P_1,P_2) are surjective, and Hom(P_1,P_3)=Hom(P_1,M)=0.
The other summands of T are projective. Hence T is selforthogonal;
the same sequence recovers P_1 from T, proving that T is tilting.

Let sigma be the algebra involution interchanging vertices 1 and 3
and the two arrows. Its induced exact autoequivalence satisfies

    sigma(T)=P_2 direct_sum P_1 direct_sum N.

Using the same projective resolution,

    Ext^1_A(M,P_1)=k,
    Ext^1_A(M,P_2)=0,
    Ext^1_A(M,N)=0.

For the first equality, Hom(P_2,P_1)=0 and Hom(P_1,P_1)=k.
For the second, the restriction map is an isomorphism. For the
third, Hom(P_2,N)->Hom(P_1,N) is also an isomorphism: the arrow
2->1 in N is the identity. The two projective summands of T give
no positive Ext. Consequently

    Ext^1_A(T,sigma(T))=k.                               (3)

Let F=RHom_A(T,-), B=End_A(T)^op, and Psi=F sigma F^(-1).
This is a standard derived autoequivalence with Psi^2 isomorphic
to the identity. It is represented by a two-sided tilting complex
Z over B, with Z tensor_B^L Z isomorphic to B. Its underlying left
B-complex is

    Z=Psi(B)=RHom_A(T,sigma(T)).

Since T and sigma(T) are modules, H^i(Z)=0 for i<0. Equation (3)
gives H^1(Z)=k, and heredity gives H^i(Z)=0 for i>1. Thus Z is
derived-invertible, has order two, and has no negative cohomology,
but is not concentrated in degree zero. This works over every field.
More explicitly, B has dimension six and quiver M->P_2->P_3.
Writing Q_X=F(X) for its projectives and S_X for the corresponding
simples, the underlying left complex is

    Z = Q_(P_2) direct_sum S_(P_2) direct_sum S_M[-1].

In particular dim H^0(Z)=3 and dim H^1(Z)=1. Also
Psi(Q_(P_3))=S_M[-1] and Psi(S_M)=Q_(P_3)[1]. Thus the image of the
regular module has no negative cohomology, while another module's
image has nonzero cohomology in degree -1. The first condition is
not a statement about the functor's action on all modules.

The example refutes only the proposed general concentration argument.
Neither A nor B is a diagonal-GP input: both have finite global
dimension and are not selfinjective. The canonical bimodule
RHom_B(DB,B) is not being identified with this particular Z.

## 3. Remaining task

The full conjecture is equivalent, for each diagonal-GP A and each
tilting T, to the vanishing in (2). Claim 150 already detects failure
for the canonical one-step tilt exactly when its projective-injective
core is not stable under the Nakayama functor. No example of that
failure has been constructed, and no proof excludes it in general.

The next step must use the canonical duality and core coupling to
control (2). Finite diagonal Gpd alone does not give that control; Section 2 also
excludes a general concentration argument based on derived invertibility,
finite order and nonnegative cohomology of the kernel. This is an unresolved attack on the fixed conjecture,
not a replacement by the auxiliary assertion disproved in Section 2.

No algebra computation was run. The example is proved by the displayed
projective resolution and Hom restrictions. The citation-provider
report is the only new data output: `data/homological-implications/diagonal-gp-derived-invariance/2026-09-11-pivot-forward-citations.json`.

## Canonical implications

Record the owner-directed pivot to the Cruz-Marczinzik conjecture and
the instruction to continue without subagents. Preserve the previous
Hanihara-Iyama results as partial progress. Claim 150 remains unchanged:
the finite test is a working form of its transport argument, and the
auxiliary involution is a route obstruction. No new numbered claim or
conjecture resolution is recorded.
