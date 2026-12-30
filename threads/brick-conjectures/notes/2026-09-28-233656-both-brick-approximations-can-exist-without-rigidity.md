# Both brick approximations can exist without rigidity

Date: 2026-09-28T23:36:56+09:00
Agent: /root
Status: proved/agent; not independently audited or owner-checked

## Result

The eight-dimensional algebra and faithful open brick B from
[Claim 8's construction](2026-09-06-185750-faithful-obstructed-brick-and-quotient-family.md)
have the stronger properties

    T_A(B)=Fac T,                F_A(B)=Sub T,
    pd_A T=id_A T=1,
    T is both tau-rigid and tau-inverse-rigid,
    End_A(T)=k[epsilon]/(epsilon^2).

Here T_A(B) and F_A(B) are the smallest torsion and torsion-free classes
containing B. The same indecomposable module T is both the canonical
covering module and the canonical cocovering module of B. Nevertheless

    dim Ext^1_A(B,B)=1.

Thus faithfulness, an open orbit, functorial finiteness of both generated
classes, and the stated projective/injective dimensions of both
approximation modules do not imply ordinary rigidity of B.

The module assertions hold over every field. As in the existing claim,
the open-orbit assertion is over algebraically closed fields. This
example has an infinite semibrick of brick quotients, so it satisfies
neither the finite-size uniqueness hypothesis nor the all-wide
approximation hypothesis. It does not refute a campaign conjecture.

## The inherited algebra and module

Use finite-dimensional right modules and paths in traversal order:

    1 --a--> 2 <--b-- 3,           x:2->2,           x^2=0.

Write R=k[x]/(x^2). The regular path basis is

    e_1,e_2,e_3,a,b,x,ax,bx.

The module T has source bases p,p' at 1 and q,q' at 3. At vertex 2
use basis u,v,w,u',v',w'. Its arrow maps and nonzero loop actions are

    p a=v,             p' a=v',
    q b=v+w,           q' b=v'+w',
    v x=u,             w x=w',             v' x=u'.

Its central R-module T_2 is free of rank three, with R-generators
v,w,v'. Both incoming arrow maps are injective.

The existing construction proves, over every field, that T is
indecomposable and faithful, pd_A T=1, Ext^1_A(T,T)=0, and

    0 -> B -> T -> B -> 0

is its nonsplit self-extension with
End_A(T)=k[epsilon]/(epsilon^2) and
im epsilon=ker epsilon isomorphic to B. In particular its
endomorphism-top quotient and endomorphism-socle submodule are both B.
These inherited assertions retain their original provenance; the
new argument below supplies the injective dimension and the dual
approximation consequence.

## An explicit injective resolution

Let I_i=D(Ae_i) be the indecomposable injective right modules.
The two source injectives are

    I_1=S_1,                    I_3=S_3.

The remaining injective I_2 has dimension vector (2,2,2). Its central
module is D R, and each incoming arrow is a vector-space isomorphism
from the corresponding two-dimensional source to D R. Since R is
symmetric, choose D R isomorphic to R. In these coordinates I_2 is

    (R --identity--> R <--identity-- R),

where only the central vertex carries the loop action.

Choose an R-linear isomorphism h:T_2 -> R^3. Define a morphism

    j:T -> I_2^3

by j_2=h, j_1=h T(a), and j_3=h T(b). The identities on the target
arrows make these maps commute with a and b, and R-linearity of h
handles x. Each component is injective: h is an isomorphism, and
both source-arrow maps of T are injective. Hence j is a monomorphism.

Its cokernel is zero at the central vertex and has dimension four
at each source. It is therefore I_1^4 direct-sum I_3^4. This gives
the explicit injective resolution

    0 -> T -> I_2^3 -> I_1^4 direct-sum I_3^4 -> 0.

Consequently id_A T<=1. Since T is indecomposable and its dimension
vector (2,6,2) differs from all three indecomposable injectives,
it is not injective. Thus id_A T=1.

This argument uses no characteristic-dependent scalar or matrix rank.

## The two finiteness conclusions

The earlier projective resolution and rigidity give tau-rigidity of T.
Dually, id_A T<=1 and Ext^1_A(T,T)=0 give tau-inverse-rigidity.
One can apply the same projective-dimension-one criterion to D T
over A^op.

For an indecomposable tau-rigid module, the
Demonet--Iyama--Jasso correspondence identifies its endomorphism-top
brick and the torsion class it generates. Applied to T it gives

    T_A(B)=Fac T.

Applying that correspondence over A^op to D T gives the dual statement.
The endomorphism-top quotient of D T is dual to

    ann_T(rad End_A(T))=ker epsilon=B.

Consequently

    F_A(B)=Sub T.

Both classes are functorially finite. The exact source input is
Demonet--Iyama--Jasso, *tau-tilting finite algebras, bricks and
g-vectors*, [arXiv:1503.00285v6](https://arxiv.org/abs/1503.00285v6),
local `references/items/arxiv/1503.00285v6/source/content.tex`,
lines 1018--1089 and 1130--1138, which give the correspondence,
the radical quotient and its generated torsion class. The
tau-rigid/partial-tilting criterion is applied only with the
projective-dimension bound, and dually with the injective-dimension
bound, as stated above.

The original proof of Filt_A(B)=add(B direct-sum T) shows further
that T is both its projective generator and its injective cogenerator.
Thus this example also fits the two-sided factorization theorem
[Four-target Claim 138](../../brick-semibrick-bicompact/CLAIMS.md#138-two-sided-brick-approximations-recover-the-intrinsic-local-algebra)
with both approximation modules already in the finite wide category.
Their actions on Hom_A(T,T) are faithful, and the intrinsic local
algebra is the nonsemisimple algebra k[epsilon]/(epsilon^2).

## Consequence for the active criterion

An attempted bridge from the finite-size hypothesis to the all-wide
approximation hypothesis still needs a global argument. Even if that
bridge were established, the individual approximation properties of a
faithful brick would not by themselves prove its ordinary rigidity:
the example above has all those local properties. It remains possible
that the global hypotheses exclude it by forcing a semibrick elsewhere,
as happens in this particular algebra.

Likewise, the finite-size uniqueness property has not been shown to
pass to an arbitrary proper wide category. The rank-descent theorem
under the all-wide hypothesis uses that stronger hypothesis both for
finite algebra models and for left finiteness inside the models; it
cannot presently be imported into the finite-size argument.

## Canonical implications

Strengthen Claim 8 with the injective resolution and the two-sided
approximation assertions. Preserve its heading and existing citations.
Link this limitation from the active finite-size state. No full target
is resolved, and no new conjecture is selected.

This extension is an algebraic proof, with no new computer-algebra
calculation or data/ file. The earlier QPA certificate and its finite
scope are unchanged; they are not claimed to verify the new injective
resolution.
