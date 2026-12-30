# The transpose obstruction and canonical coinduction

Date: 2026-09-09T13:08:26+09:00
Agent: /root/gsc_n2, with /root; independently audited by /root/gsc_n2/tau_orbit_transport_audit
Status: proved/agent; independently audited and finalized by /root. No vanishing of the remaining obstruction is asserted.
Scope: Sections 1--3 concern the nonprojective injective-Schur branch;
Sections 4--5 apply to the entire injective-Schur residual branch of
canonical claim 99. Use the field and action conventions of the
[actual-dual factorization theorem](2026-09-09-124101-the-actual-dual-forces-schur-factorization-and-reflexivity.md).

Keep I=K*, K=I*, K=C_chi reflexive, I a nonprojective reflexive
left semi-Gorenstein-projective ideal, and M=Aa/I from the actual
canonical construction. All stars are ring duals, not vector duals.
Let

    R=rad(aA)=Omega K,
    V_q=Ext_right-A^q(K,A), q>=1.

The existing local evaluation sequence is

    0 -> M -> M** -> V_1 -> 0.                         (1)

In particular M is torsionless and left semi-Gorenstein-projective.

## 1. A minimal two-step approximation

Take the beginning of the minimal RIGHT projective resolution of K,

    P_1 --d--> aA -> K -> 0,

where P_1 -> R is its projective cover. Its left transpose is

    U=Tr K=coker(Aa --d*--> P_1*).

The kernel of d* is K*=I, so the actual sequence is

    0 -> I -> Aa -> P_1* -> U -> 0.                   (2)

The first short exact sequence in (2) defines M. The second is

    0 -> M -> P_1* -> U -> 0.                         (3)

Here M -> P_1* is injective precisely because the transpose sequence
is exact at Aa. Its dual P_1 -> M*=R is the projective cover of R;
thus it is the minimal left add(A)-approximation of M. Likewise
I -> Aa is the minimal left add(A)-approximation already established.
Consequently M and U are the first two minimal approximation
cosyzygies of I. No finiteness of their injective dimensions follows.

## 2. Exact evaluation of the transpose

The Auslander--Bridger evaluation sequence, using Tr(Tr K)=K in
the stable category and the minimal reduced transpose, gives

    0 -> V_1 -> U -> U** -> V_2 -> 0.                (4)

Applying the same sequence to the RIGHT module K, its reflexivity
gives Ext_left-A^1(U,A)=Ext_left-A^2(U,A)=0. Since id(_A A)=2,
all higher groups vanish as well. Therefore U is left
semi-Gorenstein-projective.

The minimal transpose U has no projective summand. Indeed a projective
summand of its cokernel would split off a direct summand of P_1*
missed by d*. Dualizing would give a projective summand of P_1 on
which d is zero, contrary to minimality of the projective cover of R.
Transpose is a duality of projectively stable module categories, so

    End_stable(U)=End_stable(K)^op=C.                  (5)

The simple K is nonprojective in this branch, hence its identity
does not factor through a projective. A decomposition of the reduced
U would give a nontrivial stable idempotent, so U is indecomposable.

Thus V_1!=0, if it occurs, is the evaluation kernel of an actual
indecomposable left semi-Gorenstein-projective stable brick. It proves
failure of torsionlessness for that specific module U. This is a
narrower witness than an unspecified reflexive-module obstruction,
but it does not make U self-orthogonal or give finite projective
dimension.

For completeness M is a stable brick as well. The syzygy functor is
fully faithful on stable morphisms from a semi-Gorenstein-projective
module: lift maps through projective covers, and use Ext^1(-,A)=0
to account for maps through projectives. From (3) and the first
short exact sequence in (2),

    End_stable(U)=End_stable(M)=End_stable(I)=C.

The ordinary endomorphism ring of M need not be C; its additional
endomorphisms may factor through projectives.

## 3. What the obstruction itself satisfies

Both M and M** are left semi-Gorenstein-projective. For M** this
uses that every ring dual is a second syzygy and id(_A A)=2.
The dual of evaluation M -> M** is onto, split by evaluation of
M*. Applying Hom_A(-,A) to (1) gives

    Ext_A^{>0}(V_1,A)=0,
    V_1*=coker(phi_R), R=M*.

The latter equality uses the standard splitting of the dual
evaluation and identifies the displayed quotient with the kernel
of its retraction. Since K is reflexive, double-dualizing
R -> aA -> K gives the actual split evaluation

    R**=R direct-sum V_1*.                            (6)

If V_1 is nonzero and V_1*=0, it is a left Strong Nakayama witness.
Neither condition has been proved. If V_1* is nonzero, (6) gives a
new torsionless right summand; it supplies no finite injective
dimension or vanishing of V_1.

These are specializations of the existing general reflexive-module
analysis in claims 25--29, in particular
[the orthogonal obstruction-space theorem](2026-07-24-203602-tor-duality-witness-anatomy-canonical-chain.md). The new specialization is
the indecomposable stable-brick transpose and its two minimal
approximation steps from the actual Schur ideal. No new general
criterion for Gorenstein symmetry is claimed.

The argument does not control Ext_right-A^1(K,A). The finite
injective dimension of D(W_e) belongs to that actual ambient module,
and has not been transferred to I, M, U, or V_1.

## 4. The actual coinduced module is also semi-Gorenstein-projective

The following further deduction was proposed and checked by /root,
and independently checked here. Retain the residual full-action
identity

    C=RHom_A(S,A)=nu X[-2], J=H^0 C=Hom_A(S,I).

Since X is injective Schur over S, Serre duality gives

    RHom_S(X,C)=D RHom_S(X,X)[-2]=C[-2].             (7)

The complex C has cohomology only in degrees 0,1,2. In the
hyper-Ext spectral sequence with entries Ext_S^p(X,H^q C),
p,q>=0, the terms Hom_S(X,J) and Ext_S^1(X,J) have no incoming
or outgoing nonzero higher differential: an incoming differential
would have negative first index, and an outgoing one negative
second index. They must vanish by (7). Therefore

    Hom_S(X,J)=Ext_S^1(X,J)=0.

Adjunction and Serre now identify

    RHom_A(J,A)=D RHom_S(X,J)[-2].                  (8)

Global dimension at most two leaves only Ext_S^2(X,J) on the
right, so (8) is concentrated in degree zero. This proves that
the actual LEFT A-module J is semi-Gorenstein-projective.

Ordinary coinduction gives

    J*=Hom_A(J,A)=End_S(J)

as vector spaces with the prescribed right A action: on the right
it comes from the target J, which has the scalar character chi.
Thus J* is K-isotypic. The S-linear unit u:I -> J is A-split by
evaluation at 1. Write J=I direct-sum J' as LEFT A modules, where
J'=ker(ev_1). Then J' is semi-Gorenstein-projective and

    dim J'^*=dim End_S(J)-1.                       (9)

If End_S(J)=C and J' is nonzero, J' is an actual left Strong
Nakayama witness. Neither additional hypothesis has been established.
Also Hom_S(I,J)=Hom_A(I,A)=C. Postcomposition on this one-dimensional
space gives a unital character End_S(J) -> C. Thus the actual
endomorphism algebra of J must admit such a character, even though
it has not been proved one-dimensional.

There is a direct interpretation of the complement. Put R=im alpha.
For an A-linear map f:S -> I, the identity f(alpha(a))=a f(1)
shows that vanishing at 1 is equivalent to vanishing on R. Hence

    J'=Hom_left-A(S/R,I),

with the LEFT A action induced by the RIGHT alpha(A)-action on
S/R. In particular alpha onto would give J'=0 and J=I. Evaluations
at arbitrary elements of S are not generally A-linear for the
coinduced left action, so they cannot be used to assert that J is
torsionless without a further argument.

## 5. Exceptionality alone does not make the lowest cohomology Schur

The following small example only tests that possible shortcut. It
does not realize the actual I/coinduction package.

Let S be the algebra over C with vertices 1,2,3, arrows
a,b:1 -> 2 and c:2 -> 3, and relations ca=cb=0. Left modules
are quiver representations and P_i=S e_i, I_i=D(e_i S).
The simple X=S_1=I_1 is injective Schur, and its minimal resolution is

    0 -> P_3^2 -> P_2^2 -> P_1 -> X -> 0.

Every simple has projective dimension at most two and X has
projective dimension two, so gl.dim S=2. Applying nu gives

    I_3^2 -> I_2^2 -> I_1

in degrees -2,-1,0. The first map is induced by c in each
component. Its kernel is S_3^2 and its image is the vertex-2
submodule S_2^2. The last map is onto; at vertex 1 it is one
nonzero functional on C^4, and at vertex 2 it is zero. Hence

    H^(-2)(nu X)=S_3^2,
    H^(-1)(nu X)=S_1^3,
    H^0(nu X)=0.

The complex nu X is exceptional because nu is a Serre equivalence
and X is injective Schur. Nevertheless its lowest cohomology J0
has End_S(J0)=Mat_2(C), not C.

This matrix algebra has no unital character. Therefore it violates
the actual extra condition Hom_S(I,J)=C from Section 4 and cannot
serve as a model of the full canonical package. Its sole purpose
is to show why exceptionality of nu X, or the low-degree vanishing
alone, does not prove End_S(J)=C.

## Canonical implications

This strengthens gorenstein-symmetry-proof:99 with the selected reduced
transpose, its two minimal approximation steps, and its exact evaluation
sequence. The actual coinduced module J and its A-linear complement
Hom_A(S/im alpha,I) are semi-Gorenstein-projective, and End_S(J) has
the stated character. Neither the transpose kernel nor that complement
is forced to vanish. The example excludes only the proposed inference
from exceptionality to Schur lowest cohomology; it fails the canonical
character condition. No classical conjecture is resolved.
No literature search, algebra computation or data output was used.
