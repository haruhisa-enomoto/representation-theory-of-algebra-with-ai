# Two corners give transversal finite pairs over a self-injective base

Date: 2026-10-21T07:26:32+09:00
Agent: /root/nakayama_extension; integrated by /root.
Status: proved/agent; not independently audited or owner-checked.
Scope: finite modules over Artin algebras, with Matlis duality over the
common commutative Artin base. The self-injective hypothesis is imposed
in Sections 2–6.

The two-corner suggestion and the identification of the induced class
with the counterpart right class were developed jointly with /root.
The Tor-relative transport and its core-count formula are inputs from
[the Tor-relative transport theorem](2026-10-21-070234-tor-relative-corner-transport-and-defect-preserving-enlargement.md).
The good counterpart theorem is an existing input. Neither is audited
here. The new construction compares the resulting two pairs, rather
than treating their opposite counting defects as a contradiction.

## 1. The second corner has a genuine additional Tor condition

Let (C,V) be a finite complete hereditary cotorsion pair over A, with
core add T. Put U=A direct-sum T, E=End_A(U)^op, and let f select A.
Then fEf=A and

    Ef=Hom_A(U,A),
    D(Ef)=DA direct-sum nu_A T,
    nu_A T=D Hom_A(T,A).

Consequently the Tor-relative transport through f applies to (C,V)
exactly when

    Ext_A^1(C,nu_A T)=0 for every C in C,

or equivalently nu_A T belongs to V. The DA summand contributes no
condition. This is not automatic, even though the established
transport through the T-corner always applies to the counterpart pair.

For a concrete example take A=k[x,y]/(x,y)^2, C=mod A, V=inj A, and
T=DA. Let S be the unique simple. Then

    Hom_A(DA,A) ~= S^4 as a right A-module,
    nu_A(DA) ~= S^4 as a left A-module.

Indeed, A has length three and socle dimension two, whereas DA has
length three and socle dimension one. A map DA->A whose image meets
the top of A would be surjective and hence an isomorphism, which is
impossible. Every map therefore lands in J=(x,y), and annihilates
J(DA). Conversely every k-linear map top(DA)->J is A-linear. Both
spaces have dimension two, giving the displayed four-dimensional
semisimple module. It is not injective. Thus the second-corner Tor
condition fails for this complete pair, although PIC holds for it.

## 2. A Nakayama twist repairs that condition in the self-injective case

Assume henceforth that A is self-injective. Pass to a basic Morita
representative and take T basic. The ambient projective-injectives
belong to the core, so A is a summand of T. Put

    p=s(A), i=|T|, B=End_A(T)^op,
    H=Hom_A(T,-), f in B selecting A,
    F=f(-), L=Bf tensor_A -, P=Bf=Hom_A(T,A).

The Nakayama functor nu=DA tensor_A - is an exact autoequivalence.
The counterpart pair over B is

    Y=H(V), Z=DT tensor_A C=D Hom_A(C,T),
    Y intersect Z=add DT=:P0.

P0 consists of ambient projective-injective B-modules and has p basic
indecomposables. Indeed DT=H(DA), and DA is an injective projective
A-generator. Its image lies in both proj B and inj B.

For every X in C, tensor-Hom duality gives

    D Tor_n^A(P,nu X)
       ~= Ext_A^n(nu X,DP)
       ~= Ext_A^n(nu X,nu T)
       ~= Ext_A^n(X,T)=0                    (n>0).

Apply Tor-relative transport to the twisted pair (nu C,nu V).
It produces a finite complete hereditary pair (Q,R) over B, where

    R={W : fW belongs to nu V}, Q=perp_1 R.

Moreover there is a natural bimodule-compatible identity

    L(nu X) ~= D Hom_A(X,T).                          (1)

To prove it, dualize the left side and use
Hom_A(nu X,DP)=Hom_A(nu X,nu T)=Hom_A(X,T).
Thus the induced class L(nu C) is exactly Z.

Derived adjunction and (1) now identify

    R=Z^perp_1, Q=perp_1(Z^perp_1), Z subset Q.       (2)

All these are finite-module assertions.

## 3. The extension formula and the two intersections

Write proj B * Z for the objects E occurring in a short exact sequence
0->P->E->Z0->0 with P projective and Z0 in Z. Then

    Q=add(proj B * Z),                               (3)
    Y intersect Q=proj B,
    Z intersect R=inj B.                             (4)

For (3), the right side is contained in Q. The transport construction
gives each M a special Q-precover E_M->M with a sequence
0->P->E_M->L(C_M)->0, C_M in nu C. If M belongs to Q this precover
splits, proving the reverse inclusion.

To prove the first equality in (4), take X in Y intersect Q and write
X as a summand of E with 0->P->E->Z0->0 as above. The special
Y-precover of Z0 is a sequence

    0 -> Z1 -> T0 -> Z0 -> 0

with Z1 in Z and T0 in Y intersect Z=P0. Pulling it back along E->Z0
gives an epimorphism E'->E with kernel Z1 and a sequence
0->P->E'->T0->0. The latter splits, so E' is projective. Since
Ext_B^1(X,Z1)=0, the inclusion X->E lifts to E'. Composing E'->E with
the projection E->X makes that lift a split inclusion. Hence X is
projective. The reverse inclusion is immediate.

For the second equality, take X in Z intersect R and an injective
envelope 0->X->I->Z1->0. Coresolvingness gives Z1 in Z. Its class is
in Ext_B^1(Z1,X)=0, so X is injective. Conversely every ambient
injective belongs to both classes.

The new core contains

    L(nu T)=D End_A(T)=DB.

Its number of basic indecomposable summands is 2i-p, by the transport
count formula: the base core has i summands, and B has i-p vertices
outside its A-corner. Thus the two cores have counts p and 2i-p over
the same algebra with i simples. Their opposite defects alone do not
give a contradiction.

## 4. What the two approximations actually do

For X in Q, take its special Y-precover

    0 -> Z_X -> Y_X -> X -> 0.

Since Z_X and X belong to Q, so does Y_X. Formula (4) makes Y_X
projective. In particular every minimal ordinary syzygy of an object
of Q belongs to Z:

    Omega_B(Q) subset Z.                              (5)

Here the kernel of the displayed, possibly nonminimal, projective
epimorphism is Omega_B X plus a projective summand. Summand closure
of Z gives (5).

For X in Y there is the further exact formula

    Q-resdim(X)=pd_B(X),                              (6)

where both sides may be infinite and Q-resdim uses ordinary finite
Q-resolutions. In a complete hereditary pair (Q,R), dimension shifting
shows that Q-resdim(X)<=n is equivalent to Omega_B^n X belonging to Q.
One direction follows from the projective truncation. For the other,
a Q-resolution of length n gives Ext_B^{n+1}(X,R)=0, hence
Ext_B^1(Omega_B^n X,R)=0. Since Y is resolving, every such syzygy of
X is in Y. Formula (4) therefore says that it belongs to Q exactly
when it is projective. This proves (6).

Now start with arbitrary M and a special Q-precover
0->R0->Q0->M->0. Follow it by the special Y-precover of Q0. Its middle
term P is projective by the preceding argument. The composite P->M
has kernel K fitting into

    0 -> Z0 -> K -> R0 -> 0, Z0 in Z, R0 in R.         (7)

The available orthogonality is Ext_B^1(Z,R)=0. Sequence (7) instead
has its class in Ext_B^1(R0,Z0), which is not supplied by either pair.
Thus this composition gives an ordinary projective precover and does
not establish a finite Gorenstein-projective approximation. No claim
that a different construction cannot do so is made.

## 5. The remaining intersection is the Nakayama-orbit intersection

Restriction satisfies fH(V)=V. Therefore

    Y intersect R=H(V intersect nu V).                (8)

In particular, approximation finiteness for this intersection cannot
be inferred merely from the two already complete pairs: the direct
translation is the outstanding finiteness question for the special
Nakayama-orbit intersection on the original self-injective algebra.
No assertion that this intersection fails approximation finiteness
has been proved here.

Nor does (2) give a cotorsion triple with middle class Z. The condition
Q=Z is equivalent to B belonging to Z. If B belongs to Z, every
projective belongs to Y intersect Z=P0; therefore i=p. Conversely,
i=p makes the p projective-injective summands of P0 exhaust proj B,
so B belongs to Z and (3) gives Q=Z. Thus promoting the induced
coresolving class Z to the whole new left class already requires the
desired count in this self-injective situation.

## 6. Conclusion of this bounded construction

The two corners yield actual finite adjacent pairs, the transversal
identities (4), the syzygy inclusion (5), and the resolution-dimension
identity (6). They do not yet give a Frobenius pair or finite
Gorenstein-projective approximations. The immediate approximation
composition has the explicit uncontrolled extension (7). The other
natural intersection is exactly (8). These are structural constraints
and a precise boundary of the proposed transfer; self-injective PIC
and the full Artin target remain open.

## Canonical implications

The self-injective two-corner construction gives the two complete pairs
and their intersection identities in claim 42. The identities determine
what the immediate composition of approximations supplies and locate the
remaining intersection at V∩νV. Neither completion of that intersection
nor a finite Gorenstein-projective approximation has been obtained.
