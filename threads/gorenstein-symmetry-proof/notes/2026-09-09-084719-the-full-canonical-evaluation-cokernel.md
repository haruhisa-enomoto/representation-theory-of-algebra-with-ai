# Dual transgression and the full canonical evaluation sequence

Date: 2026-09-09T08:47:19+09:00
Agent: /root/gsc_n2 and /root/gsc_n2/tau_orbit_transport_audit; checked and finalized by /root
Status: proved/agent; independently audited.
Origination: /root requested the canonical action obstruction;
/root/gsc_n2 proposed the dual transgression and evaluation comparison;
the finite Tor identification and naturality were independently derived here.

This completes the dual interpretation of
[the two-stage lifting calculation](2026-09-09-084719-the-exact-source-obstruction-to-canonical-surjectivity.md).
All vector-space identifications below are natural for the displayed maps.
No full bimodule structure over the stable endomorphism algebra is asserted.

## 1. Conventions and finite exact sequences

Let A be a finite-dimensional algebra over an arbitrary field. Suppose
T=D(A), regarded as a right A-module, has projective dimension two.
Write the canonical right injective coresolution and approximation as

    0 -> A -> I0 -> I1 -> Z2 -> 0,
    0 -> W -> T0 -> Z2 -> 0,

where T0->Z2 is a minimal right add(T)-approximation. Put

    S=End_right(Z2)/[injectives],
    alpha:A=End_right(A) -> S.

The ring S is also the endomorphism ring of W modulo injective
factorizations. The map alpha is induced by double cosyzygy.

Switch now to left A-modules and write

    J=D(A),    U=Omega J,    V=Omega^2 J=D Z2,
    0 -> V --j--> P1 --d--> P0 --q--> J -> 0.

Here Pj=D Ij are projective. Factor d as

    P1 --pi--> U --u--> P0.

The symbol X* means Hom_A(X,A) on the appropriate side, and
phi_X:X->X** is evaluation. Under the identification
R=End_right(T) with A, the original right R-modules defined by the
SOURCE action on Ext identify with

    Gamma=Ext_left^1(J,A),    Delta=Ext_left^2(J,A).

In particular these are right A-modules. No target/source action is
interchanged in making this identification: it is induced by the exact
duality D on the original extensions.

Let

    C=Tr J=coker(P0* -> P1*),
    B0=im(P1* -> V*).

The transpose here is Tr J, not Tr(Omega J). There are exact sequences
of right A-modules

    0 -> U* -> P1* -> B0 -> 0,                         (1)
    0 -> Gamma -> C -> B0 -> 0,                       (2)
    0 -> B0 -> V* -> Delta -> 0.                      (3)

Dualizing the projective presentation of C identifies C*=V.
Under this identification the composite C->B0->V*=C** is phi_C.

## 2. The dual first-stage obstruction

The module U is torsionless. Put Def(U)=coker(phi_U).
Dualizing (1), and observing that P1->U** is phi_U pi, gives

    B0*=V,    Ext_right^1(B0,A)=Def(U).                (4)

Dualizing (3) gives a surjection

    V** --r--> B0*=V

with r phi_V=id_V. Indeed the restriction to V is the identity under
the identifications in (4). Thus, with G=Delta*,

    V**=phi_V(V) direct-sum G.                        (5)

The long exact sequence of (3) consequently contains

    0 -> Ext_right^1(Delta,A)
      -> F:=Ext_right^1(V*,A)
      --beta--> Def(U)
      --delta--> Ext_right^2(Delta,A).                (6)

One also has

    Gamma*=ker[ U** --u**--> P0 ].                    (7)

For example, let Q0=im(P0*->U*). Dualizing
0->Q0->U*->Gamma->0 shows that Gamma* is the kernel of
U**->Q0*, and Q0* embeds into P0; this proves (7).
The composite of (7) with U**->Def(U) is injective, because

    u** phi_U=u

and u is injective. Denote this inclusion by iota.
It is precisely the connecting map obtained from (2): the map
B0*->C* is the identity on V, and (4) identifies its next
connecting map with iota:Gamma*->Def(U).

The earlier source obstruction sequence was

    Tor_2^R(Delta,T) --d2--> Gamma tensor_R T
      -> coker(alpha) -> Tor_1^R(Delta,T) -> 0.        (8)

Its dual is

    0 -> Ext_right^1(Delta,A)
      -> D coker(alpha) -> Gamma*
      --d2*--> Ext_right^2(Delta,A).                  (9)

With compatible connecting-map conventions, its last map is exactly

    d2* = delta iota.                                (10)

Equivalently, d2* is the connecting map of the actual two-extension

    0 -> Gamma -> C -> V* -> Delta -> 0.

This describes the map, not merely the dimensions of its source and
target. Reversing an overall Yoneda sign consistently has no effect
on the kernels or the pullback below.

## 3. The finite Tor calculation gives F = D S

There is a natural vector-space identification

    Tor_1^A(V*,J) = underline End_left(V),             (11)

where the underline means quotient by projective factorizations.
Here is a direct calculation, using a projective resolution of J
whose first two terms are P0 and P1.

For every finite projective left module P, evaluation identifies

    V* tensor_A P = Hom_left(V,P).

Thus degree-one cycles are maps V->P1 whose composite with d is
zero. Since ker d=j(V), these cycles identify with End_left(V).
Take a projective epimorphism P2->V to continue the resolution.
Its tensor map onto V* tensor_A V is surjective. Degree-one
boundaries therefore consist exactly of the evaluation images of
V* tensor_A V, namely the maps V->A^r->V. These are precisely
all maps factoring through finite projectives. This proves (11).

Finite-dimensional Ext--Tor duality now gives

    D F = D Ext_right^1(V*,A)
        = Tor_1^A(V*,D A)
        = underline End_left(V).

Duality identifies this last ring with S^op. Hence, as vector spaces,

    F = D S.                                         (12)

In particular F is zero exactly when S is zero. This calculation
uses no unbounded derived bidual and no finiteness of pd_left(J).

## 4. Naturality: the resulting map is D alpha

The natural map induced by phi_C:C->V* is

    F=Ext_right^1(V*,A)
      -> Ext_right^1(C,A)
      = ker(phi_J) -> J.                              (13)

The displayed equality is the usual evaluation exact sequence for
the finite projective presentation defining Tr J. Under (12),
the composite (13) is D alpha: D S->D A=J.

We give both a concrete description and a finite Tor check.

Define

    m:Def(U)->J,    [g] |-> q u** g,

where g is an element of U**=Hom_right(U*,A). This is well-defined
because q u** phi_U=q u=0. Its image lies in ker(phi_J), by
naturality of evaluation. Moreover

    ker m=iota(Gamma*).                               (14)

Indeed, if q u**g=0, then u**g belongs to u(U). Subtracting the
evaluation of the corresponding element of U leaves an element of
ker u**=Gamma*. The converse is immediate. Under (4), m is the
map Ext^1(B0,A)->Ext^1(C,A), followed by its evaluation-sequence
inclusion into J. In particular (13) is m beta.

For its compatibility with alpha, represent an element of F by
an extension 0->A->Q->V*->0. Pull it back to B0 and lift P1*->B0
to Q. Restricting the lift to U* gives g:U*->A representing beta
of the extension. In the Tor calculation (11), the connecting
map of this extension sends the identity cycle of V to q u**g.
For an endomorphism of J, naturality sends the identity cycle to
the class of its double syzygy on V. Thus the pairing just computed
is the dual of double syzygy. Under D, double syzygy is the original
double-cosyzygy map alpha. This proves the assertion about (13).

An alternate finite naturality check is

    Tor_1^A(C,J) = underline End_left(J).              (15)

Use the right projective presentation P0*->P1*->C. After tensoring
with J, degree-one cycles in P0* tensor J=Hom(P0,J) are exactly
maps factoring through q:P0->J, hence End(J). The preceding
boundaries are the evaluation images of J* tensor J, namely
projective factorizations. The map C->V* induces on (15)->(11)
the double-syzygy map. The preceding connecting-cycle computation
also verifies this compatibility without choosing a particular
balanced Tor comparison. Dualizing gives (13).

Consequently the exact pullback description is

    D coker(alpha)
      = ker(D alpha)
      = beta^(-1)(iota(Gamma*)) subset F=D S.          (16)

The map of this pullback to Gamma* is induced by beta and the
injection iota. Its kernel is Ext^1(Delta,A), and its image is
ker(delta iota). This recovers (9)--(10) with the actual maps.

## 5. The entire evaluation defect of D W

Put E0=D W. Dualizing the right approximation gives

    0 -> V --a--> P -> E0 -> 0,

where P=D T0 is projective. The approximation property says that
a*:P*->V* is onto. Thus

    0 -> E0* -> P* -> V* -> 0

is exact. Dualizing once more gives

    0 -> V** -> P -> E0** -> F -> 0.

Compare this with the first sequence using the evaluation maps.
Formula (5) identifies coker(phi_V) with G=Delta*. The resulting
exact sequence of left A-modules is

    0 -> G -> E0 --phi_E0--> E0** -> F -> 0,           (17)

and F is naturally D S as a vector space by (12). Thus the concise
vector-space form of the full evaluation sequence is

    0 -> Delta* -> D W -> (D W)** -> D S -> 0.         (18)

The left A-module structure on F in (17) is its actual Ext target
action. No additional full S-bimodule interpretation of (18) is
needed or claimed here.

## 6. Scope and consequence

Surjectivity of phi_E0 is equivalent to F=0, hence to S=0. The
latter says that the identity of Z2 factors through an injective,
so Z2 is injective. Its minimal right add(T)-approximation is then
an isomorphism and W=0. Conversely W=0 implies all these conditions.
Consequently

    phi_(D W) onto  <=>  S=0  <=>  Z2 injective  <=>  W=0.

Under pd_right(D A)=2, proving this for every A is exactly the
dimension-two Gorenstein-symmetry conclusion. It is an
equivalent-strength requirement, not a weaker route to that
conclusion. In particular a hypothetical nonzero canonical W
necessarily has a nonzero evaluation cokernel as well as whatever
evaluation kernel occurs in (18).

In contrast, alpha-surjectivity only asks that the particular map
D alpha:F->J be injective. Formula (16) identifies its exact
obstruction inside F without asserting that F itself vanishes.
No nonzero canonical W is constructed here, and no classical
homological conjecture is resolved by these identities.

## Canonical implications

Claim 91 now identifies the entire evaluation cokernel of D W, in addition
to its previously identified kernel. Claim 99 supplies the source
obstruction sequence. These identities leave the required canonical
vanishing and the classical resolution goal open.
