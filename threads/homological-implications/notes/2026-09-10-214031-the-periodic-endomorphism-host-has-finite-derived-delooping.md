# The periodic endomorphism host has finite derived delooping

Date: 2026-09-10T21:40:31+09:00
Agent: /root/fresh_arc_route
Status: proved/agent; independently audited
Scope: arbitrary field k; finite LEFT A-modules and finite RIGHT E-modules

## 1. The actual nontriangular host

Let A be the six-dimensional algebra with basis 1,a,b,c,w0,w1,
radical J=span(a,b,c,w0,w1), and nonzero radical products

    ac=ba=w0,  bc=ca=w1.

All other products between radical basis elements are zero. Let M=M_1
have basis e,f,g and ae=f, be=f+g, ce=g, with Jf=Jg=0. Set

    G=A direct_sum M,     E=End_A(G),
    P_A=Hom_A(G,A),       P_M=Hom_A(G,M).

Endomorphisms use ordinary composition. The functor Hom_A(G,-) takes
values in right E-modules by precomposition. The two displayed modules
are the indecomposable right E-projectives. The algebra E is split basic,
has dimension sixteen, and has Cartan columns (6,4) and (3,3).

For every q>=1, write G_q(E)=sup{q-ddell_E X: X in mod E}. Then

    G_q(E)<=3*5^q-1.                                      (1)

In particular EVERY finite right E-module has ordinary ddell at most14.
Thus this particular nontriangular endomorphism algebra cannot supply
all-depth HI119 obstructions. The proof applies in every characteristic;
it uses only M_1, not the existence of long root-of-unity orbits.

The argument does not apply Hom_A(G,-) as an exact functor to the whole
A-projective resolution. Its first failure of surjectivity is retained
as an explicit E-module of projective dimension two.

## 2. The exact quotient of the periodic sequence

Put x=a-b+c and I=A x=span(x,w0,w1). The actual period is

    0 -> M --j--> A --q--> M -> 0,                         (2)

where q(1)=e and j(e)=x, j(f)=w0, j(g)=w1. All these formulas are
A-linear by the multiplication table. The image of j is I=ker q.
The ideal I is two-sided, and M=A/I.

A map h:M->A is determined by h(e)=v with Iv=0. Since I contains
J², this condition first forces v in J. The remaining condition xv=0
gives

    V:=Hom_A(M,A)=span{b,a+c,w0,w1},                       (3)

using the top value to identify this space with a subspace of A.
For example xb=0, x(a+c)=0, and xa=-(w0-w1), xc=w0-w1.

An endomorphism of M is determined by its arbitrary top value in M.
Thus

    B:=End_A(M)=k[p,z]/(p,z)^2,

where p sends e to f+g and z sends e to g. These endomorphisms kill
rad M. Maps M->A->M have top values precisely in k(f+g): in (3),
q(b)=q(a+c)=f+g and q(w0)=q(w1)=0. Any map A->M has top value
alpha e plus a socle vector, and its composition with h therefore has
top value alpha q(v). Consequently the full ideal of maps factoring
through finite A-projectives is exactly kp, and

    underline End_A(M)=B/(p)=k[z]/(z^2).                 (4)

Apply Hom_A(G,-) to (2), keeping its cokernel. Left exactness gives
the actual exact E-projective sequence

    0 -> P_M --Hom(G,j)--> P_A --Hom(G,q)--> P_M -> C -> 0. (5)

At the A-component, Hom(A,q) is onto; at the M-component its image
is the line kp. Hence C has dimension vector (0,2), and is exactly
the regular module of (4), inflated along the quotient

    E -> E/E e_A E = underline End_A(M)=k[z]/(z^2).

This specifies the right E-action, not merely the vector-space dimension
of C. The two differentials between P_A and P_M are radical maps,
since these projectives are nonisomorphic indecomposables. Thus (5) is
minimal and

    pd_E C=2.                                             (6)

The nonzero cokernel C is precisely why one must not replace (5) by
an exact periodic sequence of E-projectives ending in P_M.

## 3. A periodic second syzygy of the new simple

Let S_M be the simple right E-module at the M vertex. The ordinary
dual-number sequence, inflated along the quotient in Section2, is

    0 -> S_M -> C -> S_M -> 0.                             (7)

Twice applying the ordinary horseshoe construction, and removing the
projective summands that distinguish covers from arbitrary projective
epimorphisms, gives

    0 -> Omega_E² S_M -> Omega_E² C direct_sum Q
      -> Omega_E² S_M -> 0                                (8)

for a finite projective Q. By (6) its middle term is projective.
Any projective epimorphism to Omega² S_M is its minimal cover plus
a projective summand. Thus (8) yields

    Omega_E³ S_M = Omega_E² S_M   in the stable category.  (9)

Repeated syzygies preserve this stable isomorphism. In particular,
for every q>=1, Omega² S_M is a stable retract of Omega^(q+2) S_M.
The definition of ordinary q-delooping therefore gives

    q-dell_E S_M<=2,  and hence q-ddell_E S_M<=2.           (10)

This all-degree estimate comes from the actual short exact sequence
(7) and the finite projective dimension (6). It is stronger than a
finite window of relative syzygies. It does not assert that S_M itself
has finite projective dimension.

## 4. The other simple and the degree induction

Let S_A be the other simple right E-module. It embeds in P_A via the
nonzero map h:G->A with h restricted to A equal to right multiplication
by w0 and h restricted to M equal to zero. Indeed rad End_A(A)
consists of right multiplications by J, killed on composition with h.
Every map M->A has image in J by (3), and its composition with h
also vanishes. The other matrix blocks compose through h|M=0.
Thus kh is annihilated by rad E and supported at the A vertex.

This copy of S_A lies in rad P_A. Hence P_A->P_A/S_A is an actual
projective cover, and

    S_A=Omega_E(P_A/S_A).                                 (11)

In particular ddell_E S_A=0. Write ell=LL(E), and let a_q bound the
degree-q derived level of both simple types. The Loewy filtration and
the source-matched extension estimate of HI136 give

    G_q(E)<=ell(a_q+1)-1.                                 (12)

Use a_1=2, justified by (10)--(11). The syzygy degree shift and (11)
give

    (q+1)-ddell S_A<=q-ddell(P_A/S_A)<=G_q(E),

while (10) continues to bound the other simple by2. Since ell>=2,
induction permits

    a_q=3*ell^(q-1)-1,  G_q(E)<=3*ell^q-1.                (13)

Only the ordinary-degree-zero assertion for S_A is used at the base.
There is no assumption of higher-degree submodule closure. The
q+1 step uses its actual cover (11), and all finite modules are
bounded by their finite Loewy filtration.

## 5. The exact Loewy length

Here is a direct composition calculation giving ell=5. In the two-by-two
matrix for End_A(A direct_sum M), rows denote targets and columns
denote sources. Identify maps A->M with their top values, maps M->A
as in (3), and End_A(A) with A^op by right multiplication. Set

    Z=J²=span(w0,w1),  w+=w0+w1,  p=f+g.

In the lower-right block p denotes the endomorphism of M with that
top value; in the lower-left block it denotes the map A->M. In the
upper blocks w+ denotes the map with that top value. Then actual
composition gives

    rad E   = [[J, V],        [M, rad B]],
    rad² E  = [[V, Z],        [rad M, kp]],
    rad³ E  = [[Z, k(w+)],    [kp, 0]],
    rad⁴ E  = [[k(w+), 0],   [0, 0]],
    rad⁵ E  = 0.                                         (14)

For the only potentially nonzero later products, products of two
elements of V have span k(w+): b(a+c)=w+, (a+c)b=0, and
(a+c)^2=w+. The first two radical powers also use JV+VJ=Z,
q(V)=kp, and J(rad M)=0. These verify every block in (14), with
composition reversing multiplication in the upper-left A^op block.
The line k(w+) is nonzero in every characteristic because w0,w1
are independent. Thus rad⁴ E!=0 and LL(E)=5. Combining (13) with
this value proves (1).

## 6. Exact consequence and boundary

The previous Cartan obstruction shows that Hom_A(G,M_t) has infinite
E-projective dimension for t!=1. This is fully compatible with (1):
finite derived delooping level does not imply finite projective
dimension. The present proof bounds those modules and every other
finite right E-module uniformly at ordinary degree one.

The host is genuinely nontriangular in its two natural projective
types. What resolves its all-degree finiteness is the explicit
finite-pd dual-number quotient (5), followed by the simple-support
induction in Section4. It is not a use of the triangular theorem,
an exactness assumption on Hom_A(G,-), or a derived quotient with
its negative homology discarded.

This excludes E=End_A(A direct_sum M_1) as a DDLC counterexample over
every field. It neither settles general DDLC nor determines the exact
ordinary derived delooping level of E. The proof is symbolic and requires no numerical computation.

Dependencies: HI135 supplies the algebra and period (2), both checked
again explicitly above. HI136 supplies the projective-stabilization,
extension, syzygy-degree and Loewy-certificate estimates. The primary-source locators are retained in the [flat-gluing proof](2026-09-10-205257-flat-triangular-gluing-and-derived-delooping.md).

## Independent review

The [audit record](2026-09-10-214031-endomorphism-quotient-and-delooping-proof-audits.md) preserves the independent checks, their authors, and the corrected coefficient in the injective-generator proof. The evidence status is proved/agent; publication novelty and owner verification have not been certified.
