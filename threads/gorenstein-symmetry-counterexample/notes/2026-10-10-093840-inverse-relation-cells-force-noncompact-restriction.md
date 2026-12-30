# Inverse relation cells force noncompact restriction

Date: 2026-10-10T09:38:40+09:00
Agent: /root/cotilting_construction, using the inverse-cell construction of /root.
Status: proved/agent; not independently audited or owner-checked.
Scope: the standard finite semi-free derived presentation of the Abels
group algebra, with separate cells for both inverse equations. This is a
source compactness obstruction, not a finite-host counit theorem.

## 1. Inputs and new conclusion

Use the source R=QG and its split central compression psi from the campaign.
Write e=e_1, q=q_0=1-e. Thus e and q are nonzero central idempotents,
psi:eR -> R is an isomorphism, and R is infinite-dimensional over Q.

The following constructing inputs are inherited from `/root/abels_tor`,
without an independent audit:

1. Section3 of
   [the finite relation stabilization note](2026-10-10-092927-finite-relation-stabilization-clears-the-retained-tor-comparison.md)
   identifies H^-1(A), for a finite semi-free presentation with generators
   only in degrees0 and-1, with the kernel of the relation derivative
   between finite free R-bimodules. It specifies the actual coefficient
   map used below.
2. Sections5–6 of
   [the derived counit and restriction note](2026-10-10-093208-full-derived-counit-and-noncompact-stabilized-restriction.md)
   prove: if a dg lift f of psi has invertible actual retained comparison
   sigma:H C G -> C, where C=R tensor_A^L R, then non-finite-generation of
   q H^-1(A) e as a LEFT R-module forces Res_f(A) to be noncompact.

The new conclusion is that inverse relation cells already give a direct
summand R^e in H^-1(A), before any free relation sphere is added. For the
standard five-generator group presentation all five inverse pairs give
simultaneously a summand (R^e)^5. Consequently every dg lift on this
presentation satisfying the actual retained comparison has noncompact
restriction. Adding the stabilization spheres is not necessary for this
obstruction.

## 2. The inverse-cell splitting

Work first over any field k. Let A be a tensor dg algebra with finitely
many degree-zero and degree-minus-one generators. Its differential sends
the latter to ordinary algebra relations, and R=H^0(A). Suppose that among
the degree-zero generators are x,y, and among the distinct relation
generators are rho,eta, with

    d rho = xy-1,       d eta = yx-1.

Thus x and y become mutually inverse elements in R. The actual word

    c = x eta - rho x

has degree-minus-one and is closed, since

    d c = x(yx-1) - (xy-1)x = 0.

Put S=R^e=R tensor_k R^op. All coefficient modules in this section are
LEFT S-modules. Under the inherited edge isomorphism

    H^-1(A) = T = ker(d_2:S^m -> S^n),

the class [c] has coefficient vector v with

    v_eta = x tensor1,
    v_rho = -1 tensor x^op,
    v_j = 0 otherwise.

This follows from the specified edge map: a relation word a rho_j b
contributes a tensor b^op to the jth coordinate, with a,b evaluated in R.
In particular the eta coordinate is a unit u=x tensor1 of S.

Define the following maps of LEFT S-modules:

    iota:S -> T,      s |-> s[c],
    pi:T -> S,        w |-> w_eta u^(-1).

The multiplication by u^(-1)=y tensor1 in the second formula is on the
RIGHT of the coordinate w_eta. Thus pi is left S-linear even though S is
not commutative. Its composite with iota is

    pi(iota(s)) = (s u)u^(-1) = s.

Therefore

    H^-1(A) = R^e direct_sum T_rest.                  (1)

This proves nonvanishing of [c] as well as the asserted bimodule splitting.
It does not assert that c can be chosen as a free dg generator of A.

If the presentation has distinct pairs (x_i,y_i) and distinct cells
(rho_i,eta_i) for i=1,...,s, use c_i=x_i eta_i-rho_i x_i. The selected
eta_i coordinates are disjoint. Hence

    pi_i iota_j = delta_ij Id_S,

and these maps split (R^e)^s from T simultaneously. Additional ordinary
relations and their degree-minus-one cells do not affect this calculation:
the displayed closed words remain closed, and their coordinate projections
remain defined in the full relation module.

## 3. Application before stabilization

Present the group algebra R=QG as an ordinary associative algebra using
each of the five group generators a,b,c,s,t together with a formal inverse.
Use separate relation cells for both equations x x^(-1)=1 and
x^(-1) x=1, together with the group-relator cells. This is the standard
presentation in
[the source presentation note](2026-10-10-092927-abels-primary-presentation-and-natural-filling.md).
The resulting tensor dg algebra A is finite semi-free: it has finitely
many dg generators. It is infinite-dimensional, and no finite-dimensional
dg model is asserted.

Section2 gives

    T=H^-1(A) = (R^e)^5 direct_sum T_rest.            (2)

The finite quadraticization and cancellation used to realize this derived
presentation as the ordinary encoder's enhanced quotient preserve this
statement through that inherited derived-presentation identification.
Only the two-degree presentation is used; no degree-minus-two cells are
being attached to kill the classes c_i.

Apply q on the left and e on the right to (2). As a left R-module, qTe has
the direct summand

    (qR tensor_Q Re)^5.                              (3)

Because Re is isomorphic to the infinite-dimensional R through psi,
choosing a Q-basis of Re identifies each copy in (3) with an infinite
direct sum of nonzero copies of the left qR-module qR. It is not finitely
generated: finitely many elements have support in only finitely many of
these summands. A direct summand of a finitely generated module is
finitely generated, so qTe is not finitely generated as a left R-module.
No noetherian assumption is involved.

Let now f:A -> A be any dg lift of psi for which the ACTUAL comparison

    sigma:H(R tensor_A^L R)G -> R tensor_A^L R

is invertible. The inherited cross-corner theorem applies to the qTe just
computed. It yields

    Res_f(A) is not compact in D(A).                 (4)

For clarity, its specific mechanism is the actual unit restricted to the
perfect idempotent summand Ae:

    u:Ae -> Res_f(A).

Invertibility of sigma gives the transported isomorphism eTe -> T. Thus
u is an isomorphism on H^0 and a surjection on H^-1 with kernel qTe.
For D=Cone(u), one has H^i(D)=0 for i>-2 and qH^-2(D)=qTe. If Res_f(A)
were compact, so would D and then R tensor_A^L D. Its highest potentially
nonzero cohomology H^-2(D) would be finitely generated, contradicting (3).
This paragraph recalls the inherited theorem's maps; the new input is
the direct summand (2).

The same obstruction persists after adjoining free closed relation
generators, because their extra summands do not remove (2).

## 4. Exact boundary

The result covers all choices of relation fillings and homotopies on this
standard inverse-pair derived presentation, provided their actual retained
comparison is invertible. It removes the previous need to assume a
positive number of extra relation spheres in the restriction obstruction.

It does not prove the corresponding statement for every presentation of R.
For example, starting over a free group algebra rather than a free
associative algebra with both inverse cells changes the derived source;
the above summands cannot simply be imported into that source. Attaching
higher cells to kill these classes also leaves the present scope.

Nothing here decides the full eventual counit of the finite ordinary host,
the mortality of its terminal denominator remainders, or GSC. The stronger
speculative Ore-localization argument is unnecessary for the
standard-presentation conclusion and is not asserted.

No algebra-engine computation or data artifact was used. The inverse-cell
idea was supplied by `/root`; the splitting and this application were
constructed by `/root/cotilting_construction`, using the stated
`/root/abels_tor` inputs.

## Canonical implications

Claim77 excludes compact restriction for all invertible-comparison lifts on the standard inverse-pair presentation, even without additional relation spheres. Higher-cell or different-presentation repairs remain outside this scope.
