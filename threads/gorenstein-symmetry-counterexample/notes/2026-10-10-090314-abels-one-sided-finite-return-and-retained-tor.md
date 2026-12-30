# A one-sided finite return for the Abels reset and its retained Tor test

Date: 2026-10-10T09:03:14.241625+09:00
Agent: /root/adjoint_construction.
Status: proved/agent, using the established finite diagram construction of
claim72. The Abels source is inherited from /root. No independent audit,
computation, or GSC counterexample is asserted.

## 1. Source and conventions

Use the finitely presented rational group algebra R and epimorphism
psi:R->R of canonical
`2026-10-10-085519-abels-finitely-presented-exact-compression.md`.
Write

    H=R_psi tensor_R -,       G=Res_psi.

Both functors are exact, preserve compact objects, and the ACTUAL counit
HG->Id is invertible. The central averages e_a of ker(psi^a) satisfy

    H^a M=0  iff  e_a M=0.

The nonzero projectives P_n=R(e_n-e_(n+1)) have exact H-lifetime n+1.
Unlike the older compression source, H(R)=R.

For compatibility with the fixed-host construction by
/root/cotilting_construction, first form the three-level presentation
algebra B_0 for R^op and its RIGHT projectives e_i B_0. In the notation
of this note put B=B_0^op and use LEFT B-modules. Thus the same three
vertex projectives are denoted E_i. This change of notation introduces
no further algebra or localization.

After finite quadraticization of a presentation, B_0 has vertices
0,1,2, two homogeneous unit arrows, finitely many generator arrows,
and quadratic relations. There are no paths of length three. Hence B
is finite-dimensional of global dimension at most two.

Let Qbar be the actual Verdier quotient of Perf(B) by the two unit-arrow
cones. It has the unital action

    gamma:R^op -> End_Qbar(E_0).

This only uses inversion of the two unit arrows and the presentation
relations. It does not identify the enhanced quotient with Perf(R).

Let V be the (R,B)-bimodule with V e_i=R, the homogeneous unit arrows
acting identically and each generator arrow acting by right
multiplication by the corresponding element of R. Define

    L=V tensor_B^L - : D(B)->D(R).

In particular L(E_i)=R. The two denominator cones are killed by L.
This is the same evaluation as the fixed-host note, with its right-B_0
convention changed to left-B.

## 2. A finite endokernel and one-sided compatibility

In the OUTPUT quotient Qbar, place E_0 at each INPUT B vertex. Put the
identity on both homogeneous unit arrows and gamma(psi(x)^op) on a
generator labelled x^op. Because psi preserves all source relations,
these classes define the required finite B diagram in H0(Qbar).

Apply the finite diagram construction used in claim72, namely
`2026-10-10-075641-undoubled-differential-coefficient-through-the-group-selector.md`,
Section3, to this diagram. Here its vertex object E_0 is already an
actual quotient object. There is no formal idempotent summand and no
odd double to remove.

More explicitly, choose representatives for the finitely many arrow
classes and choose homotopies for their quadratic relations. The
normalized directed bar construction has only the vertex, arrow,
and composable-pair columns: no composable triple of nonidentity
arrows occurs. These data therefore define the finite rectified
diagram. Finite denominator clearing in the output quotient gives
an actual bounded B-bimodule complex Q. Projective replacement over
the finite-global-dimension algebra B^e makes Q a perfect endokernel.
This is a finite construction from a finite presentation and the
finite words psi(x); its expanded matrices are unnecessary.

Evaluation of the OUTPUT B action gives the actual identity of
R-B kernels

    V tensor_B^L Q = R_psi tensor_R V.                  (1)

The coherence in (1) is important. At every input vertex the left
side has cohomology R in degree zero only, and the specified arrow
maps on that cohomology are right multiplication by psi(x).
Consequently the whole derived R-B diagram is isomorphic to its
ordinary degree-zero cohomology bimodule. That bimodule is exactly
the right side of (1). This proves a bimodule identity rather than
an equality of vertex dimensions.

For the functor Q tensor_B^L - (also denoted Q), (1) reads

    L Q = H L.                                         (2)

No equality between a TWO-SIDED localization of Q and R_psi is claimed.

## 3. Full phantom coefficients and localized witness orbits

Let A=A25 and Pi be the perfect A-bimodule of the admissible phantom
projector. Tensoring Q with Pi gives a perfect kernel on B tensor A.
The fixed-host note of /root/cotilting_construction constructs perfect
two-action objects X_n with

    (L tensor Id)(X_n)=P_n tensor Pi.

Using (1) and Pi^2=Pi gives coherent identities for EVERY m>=0:

    (L tensor Id)((Q tensor Pi)^m X_n)
       =H^m(P_n) tensor Pi.                            (3)

Thus the iterates before the source lifetime are nonzero. At the
source lifetime the actual finite-host object enters the kernel of
evaluation. Its vanishing in the finite host has not been proved.
An additional finite-host comparison to X_(n-1) has not been assumed.
The exact terminal remainders are those in the fixed-host note,
Section5. Neither (2) nor (3) makes their mortality automatic.

## 4. The actual adjoint and the retained localization complex

Since V is finite free as a LEFT R-module, the right adjoint of L is

    J=RHom_R(V,-)=U tensor_R -,
    U=Hom_R(V,R),                                      (4)

where U is a (B,R)-bimodule, finite free on the right. J need not take
perfect R-objects to perfect B-objects. The identities in this section
are consequently stated on the unbounded derived module categories.

Taking the actual right adjoints of (2) yields

    Q^R J = J G.                                       (5)

This is an exact mate identity, not a claim that the right adjoint
agrees on arbitrary individually chosen compact lifts.

Set

    C=V tensor_B^L U,       L J=C tensor_R^L -,
    mu:C->R.                                           (6)

Here mu is the actual counit of L dashv J. Formula (6) is the correct
Morita row/column version of the shorthand R tensor_B^L R. The
ordinary universal localization is a ring epimorphism after its
matrix Morita identification, so H0(C)=R and H0(mu) is the identity.
Its negative cohomology has not been discarded.

The normalized directed bar resolution gives a finite R^e-projective
model of C. Its columns are the finite sums

    V e_i tensor_k e_i U,
    V e_j tensor_k B(j,i) tensor_k e_i U,
    V e_l tensor_k B(l,j) tensor_k B(j,i) tensor_k e_i U,

in degrees 0,-1,-2, with the usual action and multiplication
differentials. Each outer tensor V e_j tensor e_i U is R tensor_k R.
The summands use the directed radical morphism spaces, and the
middle-composition term uses their actual product in B. In particular
C is perfect over R^e even when its augmentation R is not.

Apply L to the actual counit epsilon_Q at J, and transport it by
(2) and (5). This is a specified bimodule map

    sigma:H C G -> C.                                  (7)

The triangle identities for the composite adjunction give

    mu sigma = epsilon_H (H mu G).                     (8)

Since H and G are exact and epsilon_H is an isomorphism, (8) implies
that H0(sigma) is invertible. Equation (8) does not imply that sigma
is invertible on the negative Tor cohomology.

If the finite endokernel satisfies its eventual intrinsic counit at
exponent a,

    Q^a epsilon_Q is invertible,

then applying L on the objects J(-), using (2), gives the necessary
condition

    H^a sigma is invertible,
    equivalently e_a H^*(Cone sigma)=0.                 (9)

The equivalence uses exactness of H and the central-average description
of its kernel. Thus (9) is a concrete retained-Tor test, with an actual
map and a finite R^e-projective source and target. It is not a test
only on the ordinary source counit HG=Id.

Condition (9) has not been proved sufficient. It tests a restricted
class of objects after evaluation, while the full finite-host counit,
the terminal compact remainders, and any subsequent ordinary
realization's complete regular seeds remain to be controlled.

## 5. Why the two-sided smoothness gate does not remove C

Extending (1) on the INPUT side by U gives

    V tensor_B^L Q tensor_B^L U = R_psi tensor_R C.      (10)

One cannot replace the right side by R_psi unless mu is an actual
isomorphism. In particular, no splitting C->R has been used.
The separate two-sided gate in the fixed-host note says that a
perfect localization equal to R_psi would force a smooth diagonal R.
Equation (10) instead retains C, and is compatible with nonsmooth R.

## 6. Proper targets cannot retain the source projective witnesses

Every Q-linear exact functor T:Perf(R)->D with D proper kills EVERY
P_n. Indeed the R action on T(R) has image in the finite-dimensional
algebra End_D(T(R)). Composing with its left regular representation
gives a finite-dimensional rational representation of R. The source
theorem says that the entire Prufer centre acts trivially on every
such representation. Thus every q_n=e_n-e_(n+1) acts as zero on
T(R), and its split image T(P_n) vanishes.

The same argument applies after tensoring by any fixed compact
coefficient: fix that coefficient first and regard the resulting
functor as a functor from Perf(R). This strengthens the finite
idempotent-count obstruction to vanishing of all these particular
witnesses. It does not obstruct L, which goes from the finite proper
host TO Perf(R), or the individual balanced preimages in Section3.

## 7. Current construction interface

The finite endokernel (1), its exact one-sided adjoint mate (5), and
the retained Tor condition (9) are established. The unresolved next
step is either to control that actual Tor map and the compact
terminal remainders, or to prove that their control is impossible
for this finite host. No ordinary regular dimension is inferred
from the source's invertible counit.

## 8. A finite augmented discriminator

Let k=Q have the trivial R action and put M=J(k). This is an ordinary
finite-dimensional B-module: its three vertex spaces are k, with the
presentation arrows acting by their augmentations. Since
augmentation composed with psi equals augmentation, G(k)=k, and (5)
gives a specified isomorphism

    Q^R M=M.                                           (11)

The right B-module k tensor_R V is D_k M. Consequently the doubly
derived augmented complex in (6) has the canonical description

    k tensor_R^L C tensor_R^L k
       =D_k M tensor_B^L M
       =D_k RHom_B(M,M).                               (12)

No derived-flatness of R over B is used: V is left R-free and U is
right R-free, so the outer augmentations themselves are ordinary.
The B-derived tensor in (12) retains all its cohomology.

Both ends of (7) augment to (12). The dual of that augmented map is
exactly the endomorphism-complex map

    RHom_B(M,M) -> RHom_B(Q^R M,Q^R M),
    f -> Q^R(f),                                       (13)

with the target identified by (11). Indeed the dual of applying
D_k M tensor_B^L - to epsilon_Q at M is precomposition with that
counit; under the tensor/right-adjoint adjunction this is (13).

Every e_a acts as the identity on k. Therefore (9), at ANY exponent,
forces (13) to be a quasi-isomorphism. This is a finite test on the
actual completed kernel Q: gl.dim B<=2 and M is finite, so only the
finite groups Ext_B^i(M,M), i=0,1,2, occur. It is not an assertion
that they equal group cohomology, and the degree-two action must
retain the relation homotopies from the lift. In particular psi's
action on the ordinary abelianization does not determine (13).

The same argument applies to any finite source module Y equipped
with an actual G(Y)=Y identification. The trivial module supplies
one without an extra choice of representation or a computation.
Passing (13) would not settle the nontrivial central projective
tails, which no finite-dimensional source representation detects.

## 9. Nonsmoothness alone does not force failure of sigma

There is a precise limitation to an argument using only perfection
of C, its augmentation, and invertibility of a reset comparison.
Take instead R'=k[x]/(x^2), use its same finite three-level encoder,
and take psi'=Id and Q'=Id on that encoder. Then all the formal
identities (1)--(8) hold, and sigma'=Id_C' is invertible. The finite
bar complex C' is perfect over (R')^e with H0(C')=R'.

Nevertheless R' is not smooth. If its diagonal were perfect, tensoring
a finite diagonal resolution with the simple k would make k perfect
over R'. The explicit infinite resolution with every differential
multiplication by x proves that this simple has infinite projective
dimension. In particular the augmentation C'->R' cannot split in
D((R')^e), since that would make its target a perfect direct summand.

This example has no noninjective reset or infinite central ladder;
it does not decide (9) for the Abels source. It proves that the
source-specific non-Hopf action, the actual map (13), or another
additional constraint is indispensable. Perfection of C plus an
invertible comparison cannot silently be promoted to a smooth
diagonal tail by treating the augmentation as split.

## Canonical implications

Claim76 records the finite return together with its complete retained derived-localization factor. Its [fixed-host witness lifts](2026-10-10-090314-abels-fixed-host-compact-witness-lifts-and-orbit-remainders.md) give coherent localized orbits, not finite-host mortality. The [source nonsmoothness theorem](2026-10-10-090314-abels-source-nonsmoothness-and-derived-localization.md) excludes deleting the additional factor C. No eventual finite-host counit or ordinary GSC counterexample is established.
