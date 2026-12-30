# The unit-case Brown dual is a compact shift

Date: 2026-09-14T04:06:21+09:00
Agent: /root
Status: proved/agent, using the source-checked compactness input below

Let A be finite-dimensional over any field k, and put W=DA and
E=Hom_A(W,A), with the canonical bimodule actions. Assume

    Ext_A^i(W,A)=0 for every i>0,
    E ~= A as A-bimodules.                                  (1)

The second hypothesis is additional. This note identifies the
Brown dual from Claim 7 under that hypothesis; it does not establish
(1) for arbitrary Tachikawa candidates or prove self-injectivity.

Write H=K(Inj A), S=K_ac(Inj A), and let j_lambda:H->S be the
left adjoint of inclusion. These categories allow infinite modules.
The compact object

    C=j_lambda(W)

represents W in the singularity category. Let P be the minimal
projective resolution of W, with finite terms in degrees <=0,
and set J=nu(P), where nu=W tensor_A -. The acyclic splice of
Claim 7 is T=Cone(J->I_N)[-1], where N=W tensor_A W and I_N is
an injective resolution of N. The new identification is

    T ~= C[-1] in S.                                       (2)

In particular T is compact in S. This is not compactness in H.

## 1. The Nakayama complex becomes K-projective

By [Claim 11's quotient argument](2026-09-14-024723-the-regular-dual-unit-and-the-orthogonal-quotient.md),
both dominant dimensions of A are infinite under (1). Dualizing
the minimal injective resolution of the right regular module
therefore shows that every term of P is projective-injective.

For a finite projective left module L, tensor-evaluation gives

    Hom_A(W,L) ~= E tensor_A L ~= L.                        (3)

The first map sends h tensor l to the function w |-> h(w)l;
it is an isomorphism for L=A and hence for every finite projective
L. The isomorphisms are of left A-modules, using precomposition
by the right action on W on the Hom side.

The Nakayama equivalence between finite projectives and finite
injectives has inverse nu^-=Hom_A(W,-). If L is also injective,
the counit nu(nu^- L)->L is an isomorphism. Equation (3) thus gives
nu(L)~=L. Consequently every term of J is projective-injective.
Since J is bounded above, it is K-projective as an ordinary
complex of A-modules. In particular

    Hom_H(J,X[r])=0 for X in S and every integer r.          (4)

Adjunction gives j_lambda(J)=0: take X=j_lambda(J) in (4)
to see that its identity is zero. This argument uses bounded-
above K-projectivity, not K-injectivity of J.

## 2. Applying acyclic stabilization to the splice

The unit condition gives N=DE~=W as bimodules. After choosing
this isomorphism, N is injective, so I_N may be taken to be W
in degree zero. The splice triangle becomes

    T -> J -> W -> T[1].                                   (5)

The exact functor j_lambda is the identity on S, up to the
adjunction isomorphism. Applying it to (5) and using (4) gives

    T -> 0 -> C -> T[1].

Hence C~=T[1], proving (2).

The compactness input is Henning Krause, *The stable derived
category of a noetherian scheme*,
[arXiv:math/0403526v3](https://arxiv.org/abs/math/0403526v3).
In the local source
`references/items/arxiv/math-0403526v3/source/arxiv-source.tex`,
lines 1116--1148 define S and its adjoints, and lines 1200--1238
prove that j_lambda preserves compact objects and identify
S^c with the idempotent completion of D_sg(A). The finite
injective W is compact in H, as checked in
[the Brown-duality note](2026-09-13-234929-the-brown-dual-and-the-compactness-gap.md#1-the-categorical-input).
Thus C, and now T, are compact in S. The versioned source and
the official version history were rechecked for this note.

## 3. Objectwise negative Serre duality and the self-Hom groups

Claim 7's Brown duality holds naturally for every X in S:

    Hom_S(X,T) ~= D Hom_S(C,X).

Combining it with (2) yields

    Hom_S(X,C[-1]) ~= D Hom_S(C,X) for every X in S.         (6)

Here D is vector-space duality, including for infinite-dimensional
spaces. No double-dual identification for such spaces is used.
Equation (6) is a right (-1)-Serre duality for the object C; it
does not assert that [-1] is a Serre functor on all of S.

Let I be the common canonical trace ideal, Q=A/I, and K=DQ.
Under the unit hypothesis the evaluation W->W** identifies
with the map lambda:W->A in Claim 11. It has kernel DQ and
cokernel Q. Claim 7's exact Hom calculation therefore reads

    H^j Hom_A(W,T) = DQ        if j=0,
                     Q        if j=1,
                     0        otherwise,                  (7)

as vector spaces; the higher terms vanish because E=A is
projective on the right. By adjunction and (2),

    Hom_S(C,C[r]) ~= Hom_H(W,T[r+1])
                   = H^(r+1) Hom_A(W,T).

Thus

    End_S(C) ~= Q^op,
    Hom_S(C,C[-1]) ~= DQ as vector spaces,
    Hom_S(C,C[r])=0 for r notin {-1,0}.                     (8)

The ring assertion uses the ring isomorphism End_S(T)=Q^op
from the splice construction and then shifts; it is not inferred
just from the vector-space calculation (7). No formality of the
derived endomorphism algebra is asserted.

For every totally acyclic injective complex G, the earlier
orthogonalities and (2) also give

    Hom_S(C,G[r])=Hom_S(G,C[r])=0 for every integer r.       (9)

This does not put C in the totally acyclic subcategory or
give a direct-product decomposition of S.

## 4. Why compactness and (6) do not themselves force zero

There is a small algebraic-category test for the abstract step,
valid over every field. Let B be the differential graded algebra

    B=k[epsilon]/(epsilon^2),   |epsilon|=-1,   d=0,

and work in the unbounded derived category of left dg B-modules.
The nonzero object U=B is compact, and

    Hom_D(B)(U,U[r]) ~= H^r(B)

is k for r=0,-1 and zero otherwise.

The graded Frobenius pairing which extracts the coefficient of
epsilon identifies DB with B[-1] as left dg B-modules, with
the usual shift and dual signs. This assertion needs no
identification of dg bimodule multiplications. Coinduction from
k gives, at the level of complexes,

    Hom_B(X,DB) ~= Hom_k(X,k).

In particular DB is K-injective, since vector-space duality is
exact. Consequently, for every X in D(B),

    Hom_D(B)(X,U[-1]) ~= D H^0(X)
                       ~= D Hom_D(B)(U,X).                 (10)

This is precisely the compactness, duality and self-Hom pattern
(6)--(8), with a nonzero object and Q=k. Thus that pattern alone
is consistent in an algebraic compactly generated triangulated
category. The test is not an ordinary finite-dimensional algebra
counterexample to Tachikawa I, and does not claim that U is
realized by the canonical DA in any K_ac(Inj A).

## Canonical implications

Claim 7 gains the conditional identification (2), intrinsic
compactness of T, and the duality and self-Hom profile (6)--(8).
The earlier unconditional compactness distinction remains:
T is compact in H exactly when A is self-injective. Under (1),
a hypothetical counterexample would therefore have T compact
in S but not in H. Intrinsic compactness has been proved in
this branch; ambient compactness and contractibility have not.

The dg test excludes an argument using only the abstract
negative-shift duality and compactness. A further argument must
use the realization by the ordinary algebra A and its canonical
injective module W. There is no novelty claim, computation,
data file, manuscript edit, or resolution of the universal goal.
