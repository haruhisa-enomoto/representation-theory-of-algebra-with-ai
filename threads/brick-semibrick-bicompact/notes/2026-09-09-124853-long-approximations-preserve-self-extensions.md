# Long approximations preserve self-extensions

Date: 2026-09-09T12:48:53+09:00
Agent: codex
Status: proved/agent

## Statement

Let A be finite-dimensional over an algebraically closed field, and let
D,U be lower and upper canonical labels of a torsion pair. Suppose
Hom(U,D)=k f with f nonzero. Put C=Filt(D), and suppose there is a
universal left approximation g:U -> E in C: precomposition with g is an
isomorphism Hom(E,X) -> Hom(U,X) for every X in C.

If E has relative length greater than one and

    ker(g_*:Ext^1_A(U,U) -> Ext^1_A(U,E)) != 0,            (1)

then mod A has an infinite semibrick. This holds whether f is monic or
epic. In the monic case the constructed semibrick has dimension vector
2 dimvec D-2 dimvec U; in the epic case it has the opposite difference.

Consequently, in the absence of an infinite semibrick, every such long
approximation is injective on these self-extensions. If g is also monic
and W=coker g, then there is a natural vector-space isomorphism

    End_A(E)/(k 1_E) -> Hom_A(U,W),
    [a] |-> q a g,                                      (2)

where q:E -> W is the quotient. The quotient in (2) is a quotient of
vector spaces, not a quotient algebra.

In the rank-two chain of Claim 38, write U=B_(i+1), D=B_i,
W=B_(i-1), E=E_i, with exchange coefficient a_i=length_C(E_i).
If a_i>1 and no infinite semibrick exists, (2) gives

    dim Hom(B_(i+1),B_(i-1)) = dim End(E_i)-1.             (3)

In addition to the injection in (1), duality gives an injection

    q^*:Ext^1_A(W,W) -> Ext^1_A(E,W).                     (4)

These statements impose no rigidity or global-dimension hypothesis and
hold in arbitrary characteristic. They do not prove termination of the
chain.

## A first-quotient description of the secondary obstruction

For this section assume f monic and write

    0 -> U --f--> D --pi--> Z -> 0

with extension class delta in Ext^1(Z,U). Define

    K_D=ker(f^*:Ext^1(D,D) -> Ext^1(U,D)),
    K_U=ker(f_*:Ext^1(U,U) -> Ext^1(U,D)).

There are natural isomorphisms

    Ext^1(Z,D) --pi^*--> K_D,
    Hom(U,Z) -> K_U,                h |-> h^*delta.       (5)

For the first, apply Hom(-,D). The preceding map
End(D) -> Hom(U,D) is an isomorphism, giving injectivity, and exactness
gives the image. For the second, apply Hom(U,-); the preceding map
End(U) -> Hom(U,D) is again an isomorphism.

Let xi in K_D and zeta in K_U be nonzero. Write xi=pi^*eta and
zeta=h^*delta using (5). Then the secondary class of Claim 125 is

    omega(xi,zeta)=h^*eta in Ext^1(U,D).                  (6)

Indeed, represent zeta by the pullback of the displayed sequence along h.
Its middle term E_U has maps p_U:E_U -> U and b:E_U -> D satisfying
b j_U=f and pi b=h p_U. Thus

    b^*xi = b^*pi^*eta = p_U^*h^*eta.

The injectivity of p_U^* in the definition of omega proves (6).
In particular the obstruction is bilinear in xi and zeta, using the
linear identifications (5). Formula (6) introduces no choice of lifts.

## Long targets supply the first killed self-extension

Return to f of either type. Universality gives Hom(E,D)=k p, normalized
by p g=f. Since C is a one-simple length category, E has simple relative
top D. If its length is greater than one, it has a nonsplit relative
length-two quotient

    c_0:E -> E_D,
    0 -> D --j_D--> E_D --p_D--> D -> 0,
    p_D c_0=p.

For completeness, the relative radical of E is nonzero, and its top
has a simple quotient. Quotient E by the kernel of such a radical
quotient. The resulting length-two object still has simple top, so
it cannot be D direct-sum D. This proves nonsplitting without assuming
E uniserial.

The map c_0 g lifts f through p_D. Hence the nonzero self-extension
xi represented by E_D satisfies f^*xi=0. Conversely, such a xi supplies
a lift U -> E_D of f. If E had length one, universality would force this
lift to factor through f:U -> D, splitting the self-extension. Thus

    length_C(E)>1 <=> K_D != 0.                          (7)

This recovers the loop-kernel criterion without a uniserial hypothesis.

## Proof of the injection criterion

Take a nonzero zeta in (1), represented by

    0 -> U --j_U--> E_U -> U -> 0.

The equality g_*zeta=0 means that g extends to a map b:E_U -> E,
with b j_U=g. Compose with the quotient c_0 above to obtain

    H=c_0 b:E_U -> E_D,
    p_D H j_U=p_D c_0 g=p g=f.                           (8)

Also f_*zeta=p_*g_*zeta=0. Thus xi and zeta are two nonzero killed
self-extensions, and (8) is exactly the compatible lift of Claim 125.
For monic f its cokernel pencil gives the stated infinite semibrick.
For epic f, apply the monic assertion to the opposite algebra and the
dual map f^*:D^* -> U^*. Dualizing (8) exchanges the subobject and
quotient conditions. The resulting kernel pencil gives the opposite
dimension-vector difference. Canonical labels are exchanged by this
duality. No assertion that g itself is epic is used.

This proves the criterion. In particular, absence of an infinite
semibrick forces g_* to be injective whenever E is long.

## Outer Hom spaces and the other self-extension injection

Suppose g is monic. Applying Hom(U,-) to

    0 -> U --g--> E --q--> W -> 0

gives the exact sequence

    0 -> k -> Hom(U,E) -> Hom(U,W)
      -> Ext^1(U,U) --g_*--> Ext^1(U,E).

Under the hypotheses of (2), the last map is injective. Universality
identifies Hom(U,E) with End(E), taking g to 1_E. This proves (2).

On the rank-two chain, q:E -> W is also the universal right Filt(D)
approximation, and at the next torsion class W and D are the lower
and upper canonical labels. In particular Hom(D,W)=k. Apply the
proved injection criterion over A^op to the universal left approximation
q^*:W^* -> E^* in Filt(D^*). Its target has the same length a_i>1.
Duality turns its self-extension pushout injection into (4).
The universal properties of both maps in this chain are recorded in
[the iterated-extension note](2026-08-11-041804-iterated-extension-pencils.md),
with the primary-source locators there.

## What survives, and what is still missing

The first quotient D/U kills a self-extension direction through f,
whereas the full long approximation g cannot kill any self-extension
of U in a chain without an infinite semibrick. Thus the secondary
obstruction has a concrete transport consequence. Applying the same
argument from the other end controls self-extensions of W as well.

This does not identify nonzero self-extensions of U with self-extensions
of the next label D or W. The injections have different target spaces,
Ext^1(U,E) and Ext^1(E,W), so they cannot be iterated as an increasing
sequence in one fixed finite-dimensional space. Likewise, (3) alone is
a Hom-space equality, not an infinite-semibrick criterion: its two
outer bricks are not asserted to be opposite canonical labels of one
torsion class. Neither a decreasing invariant nor chain termination
has been established.

## Canonical implications

Claim 125 gains the long-approximation injection criterion and the
rank-two outer-Hom equality. The proof uses its compatible-lift theorem,
ordinary Hom exact sequences, and the recorded universal approximation
properties. No new computation or literature input is needed. All four
campaign targets remain unresolved at full scope.
