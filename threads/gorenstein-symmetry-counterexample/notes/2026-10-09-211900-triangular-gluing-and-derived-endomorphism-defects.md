# Triangular gluing and derived-endomorphism defects

Date: 2026-10-09T21:19:00+09:00
Agent: /root/adjoint_construction
Status: proved/agent

These constructing arguments have not been independently audited or
owner-checked. The Gorenstein-symmetry counterexample goal remains open.

Let A and B be finite-dimensional algebras of finite global dimension, and
let M be a finite (A,B)-bimodule. Put

    C = [[B,0],[M,A]],

and let e be the bottom idempotent. The algebra C has finite global dimension.
Use left modules, written (X,Y,f:M tensor_B X->Y), with derived tensors when
needed. Let J:Db(B)->Db(C) be top inflation X |-> (X,0), and a extract the top
component. The idempotent mutation projector is

    K=cone(Ce tensor_A^L eC -> C)=J a.

For the positive Serre projector Q=nu_C K, the return on the surviving block
Db(B) is

    P = a nu_C J
      = cone(DM tensor_A^L M -> DB) tensor_B^L -,       (1)

where the arrow is the ordinary bimodule evaluation, derived in the tensor.

To derive (1), write I(X)=C(1-e) tensor_B^L X=(X,M tensor_B^L X). The standard
triangle is

    (0,M tensor_B^L X) -> I(X) -> J(X).

The Serre functor sends the two column projectives as follows:

    nu_C C(1-e)=D((1-e)C)=(DB,0),
    nu_C Ce=D(eC)=(DM,DA),

with the natural evaluation structure map in the second module. Taking top
components of the resulting triangle gives exactly (1), including its map.
Consequently, for n>=1,

    Q^n = nu_C J P^(n-1) a.

Thus arbitrary lifetimes for Q require arbitrary finite lifetimes for P.

## A restriction on attempts to prescribe the return

Dualizing the evaluation in (1) identifies its return bimodule with

    D cone(B -> RHom_A(M,M)^op)[1],                      (2)

Here the opposite dg algebra makes the right action a unital algebra map;
its underlying B-bimodule has (b f c)(m)=f(mb)c. Therefore this direct
triangular construction does not independently prescribe an arbitrary
bounded return complex: it prescribes the shifted dual of a derived
endomorphism defect, including the unit and its compatibility with algebra
multiplication.

In particular, put I=ker(B->End_A(M)^op). The cohomology of the return is

    H^0(P)=D I,
    H^(-1)(P)=D coker(B->End_A(M)^op),
    H^(-j-1)(P)=D Ext_A^j(M,M)  for j>=1.

If the right B-action is faithful and balanced, so B=End_A(M)^op, only the
last groups remain. For hereditary A this simplifies to

    P = D Ext_A^1(M,M)[2]

as a derived B-bimodule: with only one nonzero cohomology degree, the complex
is its cohomology bimodule shifted. The bimodule action is part of this
identification, not just a vector-space calculation.

The last formula is a concrete design option: choose a finite generator M
of a hereditary algebra with finite-global-dimension endomorphism algebra,
then test the derived powers of its self-Ext bimodule. It does not establish
the required termination of the distinguished counit object.

## A scalar surviving block cannot work

If B=k, then P is tensoring with a bounded finite vector-space complex V.
If V=0 then Q^2=0. If V is nonzero, the Kunneth formula shows that
V^n tensor X is nonzero for every nonzero bounded vector-space complex X and
every n. Hence every finite Q-termination time is at most two: Q(X)=0 exactly
when aX=0, except in the globally nilpotent case V=0 where Q^2=0.

Thus no such C/e with a scalar surviving block can retain the coordinate
witnesses with unbounded finite lifetimes, regardless of the choice of A
or the nonprojectivity of M. This excludes the naive two-block scalar
realization but leaves nonsemisimple B and general idempotent gluings open.

## Formal dg design, not an ordinary realization theorem

For a desired bounded return P with H^i(P)=0 for i>-2, the formal square-zero
dg algebra E=B semidirect DP[1] has cone(B->E)=DP[1], and (2) would return P.
What is missing is an ordinary finite-dimensional finite-global-dimension
A and a finite module M realizing E as RHom_A(M,M)^op, together with the given
B-action. No such general realization theorem is asserted here. A
Beilinson-type degree unfolding alone retains several separate degree
idempotents and does not identify them into the one module M required by
(2). Treating that identification as automatic would discard precisely
the Ext and adjunction data under investigation.
