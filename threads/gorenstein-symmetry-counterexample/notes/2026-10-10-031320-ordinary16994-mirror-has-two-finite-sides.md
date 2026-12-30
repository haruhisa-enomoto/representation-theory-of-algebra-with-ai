# The direct mirror of the placed block has two finite regular sides

Date: 2026-10-10T03:13:20+09:00
Agent: /root/cotilting_construction
Status: proved/agent, not independently audited or owner-checked.
No new QPA computation or data output is used.

## Construction and actual return

Use Gamma225 and its ordinary selforthogonal H1893 from
[ordinary225 complex placement and disk quotient](2026-10-10-031320-ordinary-complex-placement-and-homological-disk-quotient.md). Write
E=End_Gamma(H)^op; it has dimension12758 and finite global dimension.
Set M=DH, a right Gamma-module with End(M)=E, and inflate it to the
symmetric algebra T(Gamma)=Gamma direct_sum D Gamma. Form the ordinary
algebra

    R=End_(T(Gamma))(T(Gamma) direct_sum M).

The arbitrary-inflated-module mirror theorem (canonical claim20) applies
to these actual finite modules. Its triangular base is

    Btri=[[Gamma,0],[M,E]],

and R is its square-zero extension by the ordinary bimodule
[[D Gamma,D M],[0,0]]. Thus dim(R)=2*225+2*1893+12758=16994,
and R has30 simple modules. No full End presentation is needed for this
ordinary matrix-algebra specification; its evaluation multiplication
is the one in claim20.

Let h=H tensor_E^L - be the fully faithful embedding of the block
B_Gamma=thick(H). Put

    L_B=Cone(h h^R -> Id),

the LEFT projection onto B_Gamma^perp. The actual mirror return is

    Q=Cone(H tensor_E^L DH -> D Gamma) tensor_Gamma^L -
     =L_B S_Gamma,                                      (1)

with its evaluation map. The equality uses
RHom_Gamma(H,S_Gamma -)=DH tensor_Gamma^L -.

## Complete forward and reverse seeds

Selforthogonality gives the actual evaluation isomorphism

    M tensor_Gamma^L DM -> DE.

Consequently the mirror theorem's forward seed simplifies to

    W=S_Gamma H.                                        (2)

For clarity the reverse seed can also be specified without dropping
an inverse Serre functor. Let I be old-column induction Db(Gamma)->Db(Btri),
J top inflation, and K bottom-column induction Db(E)->Db(Btri).
The preceding evaluation isomorphism gives

    S_Btri K=I h,          S_Btri I=J S_Gamma.

Applying S_Btri to the standard triangle K(M tensor X)->I X->J X,
and then applying RHom(-,K E), gives

    RHom_Btri(S_Btri J X,K E)
      =RHom_E(M tensor_Gamma S_Gamma X,E)[-1].

Here RHom_Btri(IY,K E)=0. Since the right adjoint of M tensor_Gamma -
is h S_E^(-1), the exact reverse seed is

    Z=J^R S_Btri^(-1)(K E)
     =S_Gamma^(-1) h S_E^(-1)(E)[-1].                   (3)

Thus the complete tests from claim20 are

    right regular ID finite iff Q^b W=0 for some b;
    left regular ID finite iff (Q^R)^c Z=0 for some c.

Every ordinary realization defect is included in these two tests.

## Nilpotence caused by the retained disk category

Let a:Db(Gamma)->Db(A25) be the exceptional totalization quotient,
and L0 the left projection onto B0^perp in Db(A25). The equality
B_Gamma=a^(-1)(B0) gives

    L_B=a^R L0 a.                                       (4)

Indeed its image is a^R(B0^perp), its kernel is B_Gamma, and it is
the left projection with that kernel and image.

On the auxiliary radical-square-zero line, a^R is the terminal simple
S4=P4. Its Serre image is the injective I4=P3, the disk at3->4.
The quotient a kills that disk. Therefore, including the A25 factor,

    a S_Gamma a^R=0.

Equations(1),(4) now give Q^2=0 as an actual functor/kernel identity.
Its right adjoint also satisfies (Q^R)^2=0. Both(2) and(3), including
all their summands, are consequently killed after at most two return
steps. The ordinary algebra R16994 has both regular injective
dimensions finite. The full square-zero tensor functor in the mirror
construction is nilpotent after at most three steps.

This is a positive ordinary finite-side construction, with both sides
finite. It does not realize the nonnilpotent full phantom return:
the added disk category makes this particular mirror return nilpotent.

## Constructing correction

An earlier message in this continuation incorrectly identified
L_B S_Gamma with S_Gamma R_B and inferred conservative return orbits
and two infinite regular dimensions. That identity is false: the
kernels differ. That message is withdrawn. The actual calculation
above uses(1) and proves two finite sides. No corresponding false
canonical statement was produced. The positive placement and its
homological disk quotient are unaffected.

## Canonical implications

The direct ordinary16994-dimensional mirror is closed as a GSC target:
both regular injective dimensions are finite because its actual return
squares to zero. No numerical injective-dimension value is asserted.
