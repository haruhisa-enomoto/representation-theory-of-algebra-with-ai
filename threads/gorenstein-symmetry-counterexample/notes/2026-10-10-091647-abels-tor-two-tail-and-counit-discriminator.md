# The persistent Tor-two tail of the Abels encoder

Date: 2026-10-10T09:16:47.842852+09:00
Agent: /root/adjoint_construction.
Status: proved/agent, conditional only on the separately established
Abels source and its rational nonsmoothness as explicitly identified
below. These inputs have not been independently audited here.
No new calculation, finite presentation, or GSC counterexample.

## 1. Fixed construction and inherited inputs

Retain the notation and ACTUAL maps of canonical
`2026-10-10-090314-abels-one-sided-finite-return-and-retained-tor.md`:

    H=R_psi tensor_R -,       G=Res_psi,
    L=V tensor_B^L -,         J=U tensor_R -,
    C=V tensor_B^L U,         mu:C->R,
    L Q=H L,                 Q^R J=J G,
    sigma:H C G->C.

Here R=QG_Abels, B is the finite three-level ordinary encoder (using
left B-modules), V is its (R,B) row, and U=Hom_R(V,R) its (B,R)
column. Every V e_i and e_i U is the regular R-module. The functors
H and G are exact, their counit HG->Id is invertible, and their
bimodules are finite projective on both relevant individual sides.
For every a the same assertions hold with psi replaced by psi^a.

The separate constructing result of /root/regular_ext_construction,
canonical `2026-10-10-090314-abels-source-nonsmoothness-and-derived-localization.md`,
proves that R is NOT homologically smooth over Q. Its stated scope
is nonperfectness of the trivial module and of the diagonal; it
does not assert non-FP_3. No stronger finiteness conclusion is used.

The finite directed bar model makes C an R^e-perfect complex in
degrees -2,-1,0, with H0(C)=R and H0(mu)=Id. In particular this
perfect complex is not being confused with its diagonal augmentation.

## 2. Tor one vanishes by actual extension closure

The ordinary image of J:Mod(R)->Mod(B) consists exactly of the B
diagrams whose two homogeneous unit arrows are invertible. It is
fully faithful: identifying the three spaces using those arrows
recovers precisely the R action and all its presentation relations.
It is exact, since U is right R-free.

This image is closed under ordinary extensions. In a short exact
sequence of such diagrams the unit-arrow maps on the two outside
diagrams are isomorphisms, so their maps on the middle diagram are
also isomorphisms. The recovered R-module sequence is short exact.
Consequently Yoneda extensions give, for all ordinary R-modules Y,Z,

    Ext_B^1(JY,JZ)=Ext_R^1(Y,Z).                        (1)

This assertion does not require Y or Z to be finite-dimensional.

Let D_k denote unrestricted vector-space duality over Q. Tensor-Hom
duality and V's finite R-freeness give

    D_k Tor_1^B(V,U)=Ext_B^1(U,D_k V),
    U=J(R),       D_k V=J(D_k R).

Taking Y=R and Z=D_k R in (1) makes the right side zero. Vector-space
duality is faithful, so

    Tor_1^B(V,U)=0.                                    (2)

Thus C has exactly one possible negative cohomology module:

    T=Tor_2^B(V,U),
    T[2] -> C --mu--> R -> T[3].                       (3)

This triangle is its actual Postnikov triangle, with its actual
extension class retained. No splitting has been inferred.

## 3. Every reset iterate of T is nonzero and nonperfect

Regard H^a as acting on the left outer action of an R-bimodule. Its
application to a finite R^e-projective remains perfect: on the free
generator,

    R_(psi^a) tensor_R (R tensor_k R)=R tensor_k R

as an outer bimodule. The equality uses only the left regular
structure of R_(psi^a). Exactness gives the triangle

    (H^a T)[2] -> H^a C -> R_(psi^a) -> (H^a T)[3].     (4)

For completeness, the diagonal gate applies to every a: if
R_(psi^a) were perfect over R^e, tensoring on the right with
{}_(psi^a)R would preserve perfect bimodules and give R itself.
The preservation follows on the free outer generator from the
right-regular structure of {}_(psi^a)R; the actual H^a G^a counit
identifies the result with R. It would contradict the inherited
nonsmoothness theorem.

The middle term in (4) is perfect, whereas the next term is not.
Therefore

    H^a T is nonperfect over R^e, hence nonzero,
    for EVERY integer a>=0.                           (5)

Equivalently, no central average e_a annihilates T. The retained
localization defect cannot be made uniformly mortal by the source
reset. This is stronger than merely noticing that the localization
is not homological.

Statement (5) does not say T is not finitely generated. Such a
conclusion would require an additional FP_3 obstruction, not the
recorded nonsmoothness statement.

## 4. The precise remaining map on Tor two

Both H and G are exact. Consequently (7) of the canonical one-sided
note induces an actual ordinary bimodule map

    theta=H^-2(sigma): H T G -> T.                     (6)

Its degree-zero cohomology map is already an isomorphism by the
composite-counit identity mu sigma=epsilon_H(H mu G). Applying the
cohomology sequence to Cone(sigma), using (2), gives

    H^-3(Cone sigma)=ker(theta),
    H^-2(Cone sigma)=coker(theta),
    all other cohomology=0.                            (7)

Thus the necessary localized test for an eventual finite-host
counit is EXACTLY

    H^a theta is invertible,
    equivalently e_a ker(theta)=e_a coker(theta)=0.     (8)

It is not the requirement H^a T=0; that requirement is impossible
by (5). A successful finite-host return would have to transport
this nonperfect tail isomorphically after a finite stage. The
nonsmoothness theorem alone does not decide that transport map.

The finite augmentation discriminator remains available: for the
finite B-module M=J(k), Q^R M=M, and the dual of the doubly
augmented sigma is the actual map

    RHom_B(M,M)->RHom_B(M,M),       f |-> Q^R(f),

with the specified fixed-object identification. Eventual counit
forces this to be an isomorphism in each of degrees 0,1,2. This
finite test retains the completed lift's relation homotopies; it
is not identified with group cohomology without another theorem.

## 5. Changing denominator representatives does not repair sigma

Here is a useful precise invariance scope. Suppose Q' is a second
finite endokernel and t:Q'->Q is an actual natural transformation
whose image L t is an isomorphism. Transport the identification
LQ'=HL through L t. The right-adjoint mate t^R J is then an
isomorphism Q^R J->(Q')^R J. Naturality of the two adjunction
counits identifies their maps

    H C G -> C.

In detail, the composite

    Q' Q^R --t Q^R--> Q Q^R --epsilon_Q--> Id

equals

    Q' Q^R --Q' t^R--> Q'(Q')^R --epsilon_(Q')--> Id.

Applying L at J gives the claimed comparison. The same statement
holds for a finite zigzag of such transformations.

Therefore replacing roofs or adding/removing output-localization
cones through such a zigzag does not alter theta. A new correction
would have to change the enhanced localized return itself, or
evade this specified comparison, rather than merely change its
finite denominator presentation. This is not an assertion that
all one-sided lifts admit such a zigzag.

## 6. Current boundary

The persistent Tor module and its actual test are now isolated.
Neither its nonperfectness nor its nonvanishing contradicts an
eventually invertible theta. An explicit presentation-level lift
of psi, including the quadratic-relation homotopies, is still
needed for a finite computation of the map in (8) or its augmented
degree-two action. Alternatively a structural argument must use
the non-Hopf central ladder to rule out or construct that map.

## Canonical implications

Claim76 now isolates the sole negative localization homology in Tor degree2, and proves that it survives every source reset. The actual counit criterion requires transporting this tail, not annihilating it. The source-specific transport map remains undecided.
