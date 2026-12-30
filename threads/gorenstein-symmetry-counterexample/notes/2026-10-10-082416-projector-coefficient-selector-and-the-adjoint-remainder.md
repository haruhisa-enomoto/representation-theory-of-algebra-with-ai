# An undoubled selector with the actual phantom projector coefficient

Date: 2026-10-10T08:24:16+09:00
Agent: /root/cotilting_construction; recorded by /root.
Status: proved/agent for the finite construction and selected iteration;
the actual eventual counit remains open. Not independently audited or
owner-checked. No QPA computation, expanded kernel, or new data output.

## 1. The finite coefficient with both actions

Let A=A25 over Q, B0=thick(E,F,G), and P=B0^perp. Use the enhanced
admissible inclusion j:P->Perf(A), with left adjoint l and right
adjoint r. Let Pi be the actual perfect A-bimodule kernel of jr.
It has the finite construction

    Q_Z=Cone(A -> Z tensor_k DZ)[-1],
    Pi=Q_(S_A G) tensor_A^L Q_(S_A F) tensor_A^L Q_(S_A E).
                                                               (1)

Every map in (1) is the action/coevaluation map. This is the kernel
constructed in Section5 of canonical
`2026-10-09-233740-phantom-projectors-and-two-serre-twist-boundaries.md`.
Thus (1), and not merely its three values on vertex projectives, retains
the whole left and right A action. The counit of j adjoint to r gives
the coherent multiplication equivalence

    Pi tensor_A^L Pi = Pi.                                (2)

The endomorphism complex of this A-bimodule is

    RHom_(A^e)(Pi,Pi)=HH^*(P)                             (3)

at the level of derived complexes, with its actual dg multiplication.
Here is the adjunction justification. Postcomposition with the fully
faithful enhanced j is fully faithful on kernel categories, so the
endomorphisms of jr are the endomorphisms of r. Precomposition with r
is fully faithful on functors out of P: by j adjoint to r and rj=Id,

    RHom(F r,G r)=RHom(F,G r j)=RHom(F,G).

Taking F=G=Id_P identifies this endomorphism complex with that of the
perfect diagonal of P. This proves (3), including the coherent kernel
actions, rather than only an objectwise natural-transformation claim.

The adopted Liu--Shen input for the m=0 phantom states

    HH^d(P)=0 outside 0<=d<=5,      HH^0(P)=Q.             (4)

Its exact version and locators are recorded in Section2 of canonical
`2026-10-10-070708-free-tail-deformation-excludes-coherent-phantom-kernel-lifts.md`.
Thus Pi has no negative self-Hom as an A-bimodule.

Also

    [Pi]=0 in K0(Perf(A^e)).                              (5)

One can see (5) directly without replacing Pi by an exterior generator.
For every primitive projective Ae_i, Pi tensor_A Ae_i is in the phantom,
so its ambient A-class is zero. A is directed; its Euler/Cartan pairing
is unimodular. The map from K0(Perf(A^e)) to integral endomorphisms of
K0(Perf A) given by tensoring is injective (indeed an isomorphism on
these free rank-nine lattices). Hence the zero induced matrix forces
(5). Equivalently, all nine Euler coefficients of the bimodule vanish.

This is ambient cancellation. The intrinsic class of Pi in thick(Pi)
is nonzero by (3)--(4); no claim that this thick category is all perfect
phantom bimodules is made.

## 2. A finite ordinary endokernel

Use the ORIGINAL finitely presented group-selector R, three-vertex
ordinary algebra B, central idempotent e, source module diagrams M(Y),
and H(Y)={}_alpha(eY) of canonical claim72. This is not the different
infinitely related recursive reset coordinate ring of claim70.

Set C=A tensor A^op. The balanced-complex construction of claim72
applies to a bounded projective C-model of Pi by (5). It constructs
the formal selecting object U tensor Pi as an ACTUAL object of the
C-linear localization quotient. Explicitly, stabilize its projective
complex by contractible disks until its graded terms match a
contractible complex; pair the complementary idempotent summand with
that contractible complex. The resulting finite filtration has only
objects already in the original quotient, and hence yields a finite
cone construction there.

Transport the prescribed R action, perform the finite diagram lift
and relation clearing C-linearly, and use the original three-column
rectification. The result is a finite perfect bimodule K_Pi over the
ordinary finite-global-dimension algebra

    D=B tensor A.                                        (6)

Both A actions are preserved throughout. No identification with an
external rank-one kernel is used or asserted.

For each source Y the vertex evaluations are eY tensor Pi and the
arrows are the prescribed alpha(r) tensor Id_Pi. Equation (4) supplies
Hom_C(Pi,Pi[-1])=0. The finite bar argument of claim72 therefore lifts
these vertex isomorphisms to the complete derived B-C diagram:

    K_Pi tensor_B^L M(Y) = M(HY) tensor_k Pi.              (7)

As before, the arrow obstruction vanishes because the classes agree;
the sole remaining obstruction is in negative internal Hom degree.
There are no longer composable paths in B. Formula (7) retains the
right A action and is therefore natural after applying it to any
perfect A-object X.

Consequently, using the actual multiplication (2),

    K_Pi^n(M(Y) tensor X)
       = M(H^nY) tensor (Pi tensor_A X),   n>=1.          (8)

In particular for any nonzero X=jZ in the phantom,

    K_Pi^n(M(Y) tensor jZ)=M(H^nY) tensor jZ.             (9)

This gives an actual nonzero killed object and unbounded exact finite
mortal depths. It also gives a nonzero selected fixed object for the
periodic source module H(k)=k:

    K_Pi(M(k) tensor jZ)=M(k) tensor jZ.                  (10)

The finite relation-clearing matrices are not expanded. The construction
has the same finite-source dependence as claim72, now with the explicit
coevaluation kernel (1) as its coefficient.

## 3. Why the preceding global rank-one obstruction does not carry over

The factorized companion construction K=L tensor DV has actual global
positive-degree maps inherited from DV. Independent tensor slots remain
visible as separate factors in (DV tensor_A V)^tensor n; this produced
unbounded global self-Hom degree.

Here Pi^n=Pi. For a class alpha:Pi->Pi[d], tensor-slot multiplication,
transported through (2)--(3), is Hochschild cup multiplication. Thus
the product of classes of total positive degree greater than five is
zero by (4). In particular alpha^tensor n vanishes for nd>5 if d>0.
There is no widening coefficient W^tensor n in (8).

This does not prove that every global self-map of K_Pi^n arises from
Hochschild cohomology, or that all relation-clearing choices avoid a
different operator. It identifies precisely why the already constructed
rank-one map cannot simply be repeated for this coefficient. No
eventual counit is inferred from the disappearance of that obstruction.

## 4. The actual adjoint remainder is the decisive unresolved input

Let F=K_Pi tensor_D^L -, and let R_F be its actual right adjoint.
The selected formulas (8)--(9) do not identify R_F on those objects.

There is a source warning, preserved in canonical
`2026-10-07-134925-periodic-selection-witnesses-obstruct-the-raw-counit.md`:
the group selector has source modules Y_m with H^R(Y_m)=0 but
H^a(Y_m)!=0 for m>a. Hence its raw source counit fails at every
exponent. The projector coefficient does not repair that raw map.

It is invalid to infer the same conclusion for R_F by transporting an
adjoint through the localization. Any successful finite counit would
instead have to use the actual extra components of R_F(M(Y_m) tensor jZ)
that the raw source-adjoint formula omits. For a proposed exponent a<m,
the precise required map is

    F^(a+1) R_F(M(Y_m) tensor jZ)
        --F^a epsilon--> M(H^aY_m) tensor jZ.             (11)

The target is nonzero. Thus the finite left side must supply that
target through the actual adjoint and its localization remainders.
Neither (7) nor the coefficient idempotence determines those remainders.

The nine-map tensor-dual criterion over D remains an exact alternative:
one must decide the maps induced by tensoring K_Pi between the actual
right-D rows and their powers. A new global operator could refute them;
concrete relation refinements and their adjoints could conceivably prove
them. Neither is supplied in this note.

This construction therefore gives a changed finite nonconservative
kernel with coherent selected dynamics and no rank-one coefficient
growth. Its actual eventual counit, and the complete seeds of any
ordinary regular-dimension realization, remain open.

## Canonical implications

Claim72 now supplies a finite selector whose coefficient is the actual phantom projector. It retains exact unbounded finite lifetimes and a fixed object without rank-one coefficient growth. Its actual adjoint and eventual counit require separate tests.
