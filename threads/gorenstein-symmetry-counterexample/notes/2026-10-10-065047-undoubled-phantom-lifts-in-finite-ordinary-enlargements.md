# Undoubled phantom witnesses in a finite ordinary enlargement

Date: 2026-10-10T06:50:47+09:00
Agent: /root; constructing proof by /root/regular_ext_construction
Constructing agent: /root/regular_ext_construction.
Status: proved/agent, using the specified literature lifting theorem.
Not independently audited or owner-checked. No QPA computation.

## 1. Result and distinction from the fixed150 encoder

The universal phantom coefficient removes the idempotent-completion
obstruction for an actual dg Verdier localization. This gives an
undoubled finite ordinary encoding of any fixed finite set of the
recursive Fock witnesses, with the whole phantom coefficient action
retained by a perfect kernel.

It does not establish undoubled preimages in the original fixed
150-dimensional encoder of claim29. That encoder contains a further
non-homological quotient of the free algebra. Its nonzero derived
multiplication defect survives tensoring with the phantom. Consequently
its essential image is not justified as the dense full triangulated
subcategory to which the lifting theorem applies.

The new finite algebra depends on the selected finite witness set.
The compact lifts and their coherent kernels are existence results:
no particular bounded complex, stable isomorphism, or denominator/chain
certificate for them has been constructed in this note. The finite
algebra and its evaluation are specified by a finite presentation recipe.
No global finite reset endofunctor, adjoint compatibility, or eventual
counit is asserted.

## 2. Exact source and coefficient

Use the recursive algebra R of claim15, its finitely presented graded
extension P of claim25, and the actual graded reset T_E of claim29.
These are not the separate group-algebra selector of the OpenAI
finitistic-dimension construction.

Write

    S0=k⟨u,v,t⟩,       S0→R=P_0,
    e=1−uv−vu,         r_n=x_1^n e y_1^n,
    F_n=P r_n,         k=Q.

The claim29 source gives finite polynomials w_n(u,v,t) representing r_n.
They are obtained from w_0=1−uv−vu by the corner substitution

    1↦p=uv,   u↦p t v,   v↦u t p,   t↦p t p.

In R each r_n is an idempotent. The nonzero graded compact objects
F_n⊗E have exact T_E-lifetime n+1.

Let A be the ordinary25-dimensional Liu–Shen algebra and let E be its
finite smooth proper dg phantom model. Keep its admissible inclusion
j:Perf(E)→Perf(A) and projection r with rj=Id. The diagonal Δ_E is a
perfect E–E bimodule. This uses the already recorded phantom input and
whole finite generator, not a new source audit.

The exact encoding data are in canonical
2026-10-09-233740-phantom-coefficients-and-finite-euler-invisible-encoding.md,
Sections1–3, and
2026-10-09-230958-finite-linearizations-and-integral-counit-obstruction.md,
Section2. The previous integral universal-phantom proof is the [canonical tensor-decomposition note](2026-10-10-023119-universal-phantom-and-zero-kernel-classes.md).

## 3. The universal vanishing extends to arbitrary dg coefficients

For this particular E, the integral semiorthogonal argument gives

    K0(Perf(C⊗E))=0                                         (1)

for every small k-linear dg category C, with perfect tensor products
understood idempotent-completely. C need not be smooth or proper.

Here is the extension of the existing argument. Both decompositions of
Perf(A)—the full projective exceptional collection and the exceptional
triple with phantom complement—are implemented by finite perfect A
kernels and compact adjoints. Tensor these fixed kernels with the
identity of C. On an external perfect generator c⊗A the resulting
values are c tensored with fixed perfect A-objects, so all the relevant
functors preserve perfects without a finiteness hypothesis on C.
Full faithfulness, orthogonality, and generation follow on external
generators and extend by finite cones and retracts. Thus both
semiorthogonal decompositions tensor with C.

Put G0=K0(Perf C). The exceptional components identify the two visible
Grothendieck groups with G0³. The inclusion is the already established
integral matrix

    M=[[3,1,1],[-10,-3,-2],[12,3,1]],
    M^−1=[[3,2,1],[-14,-9,-4],[6,3,1]].

A finite projective resolution tensored with c gives each column.
The matrix is invertible on any abelian group G0, including torsion.
The semiorthogonal direct-sum complement K0(Perf(C⊗E)) is therefore
zero. This proves (1); smoothness or properness of C was not used.
In particular (1) applies to dg Verdier quotients.

The same conclusion holds with E^e=E⊗E^op as coefficient: apply (1)
to C⊗E^op. In particular [Δ_E]=0 in K0(Perf(E^e)).

## 4. The actual dense-localization lifting theorem

Let D be a small dg category and N a full dg subcategory representing
a thick subcategory of Perf(D). Write Q=D/N for the derived dg quotient.
The canonical functor from the compact Verdier quotient

    Perf(D⊗E)/thick(N⊗E) → Perf(Q⊗E)                        (2)

is fully faithful and dense. Here density means that every target
object is a direct summand of an object in the image. One may use
cofibrant dg models: over k, tensoring the quotient with E preserves
the quotient's universal property in perfect module categories.
Equivalently, extension of scalars kills exactly the localizing
subcategory generated by N⊗E; restricting to compact objects gives
(2). No homological ring-epimorphism assertion about S0→R is involved.

By (1), the target has zero Grothendieck group. Thomason's theorem
therefore makes (2) essentially surjective. Every perfect object of
Q⊗E has an actual perfect lift over D⊗E. The identical statement
holds for coefficient E^e.

Literature theorem used here: R. W. Thomason, “The classification of
triangulated subcategories,” Compositio Mathematica105 (1997),1–27,
Theorem2.1 and Lemma2.2, printed pp.5–6. For an essentially small
triangulated category, membership in a strictly full dense triangulated
subcategory is detected by membership of the object's class in the
image on K0. The exact full/dense hypotheses are supplied by (2).
Primary text checked at:
https://doi.org/10.1023/A:1017932514274
and the publisher PDF linked there; Theorem2.1 and Lemma2.2, pp.5–6.

The theorem proves that finite cone data exist, not only a virtual class.
More precisely, its proof gives existence of objects QX_0,QX_1 in the
image and an isomorphism

    W⊕QX_1≅QX_0.

Lift the inclusion QX_1→QX_0 to a roof X_1←X'_1→X_0 whose left
arrow has cone in N⊗E. Then Cone(X'_1→X_0) is a perfect lift of W.
All objects and roofs use finitely many cones. This existence argument
can be carried out with E^e, retaining the right E action on W. We have
not supplied X_0,X_1, that stable isomorphism, or its denominator in
coordinates. Thus it is not an explicitly specified finite-chain
certificate. No bound on the size of the resulting complex is asserted.

## 5. A specified finite algebra for each finite witness set

Fix a finite set J⊂Z_{≥0}. Define the finitely presented algebra

    R_J=S0/(w_n²−w_n : n∈J).                                (3)

There is a specified homomorphism R_J→R, because these relations hold
for r_n. If desired, finitely many mutual orthogonality relations
w_nw_m=0, n≠m in J, may be included. They are not needed for the
individual lift theorem.

Quadraticize (3) by introducing generators for successive partial
products in its finitely many monomials. Use the source's three-vertex
homogenization for R_J^op. Denote this ordinary directed algebra by B_J.
It is finite-dimensional, has global dimension at most two, and has
the explicit vertex, arrow, and homogenized-quadratic-relation
presentation prescribed by that procedure.

The opposite is deliberate. We will evaluate a right B_J-projective
at the left P-module P, and a generator of R_J^op acts by right
multiplication by its corresponding element of R. Composition of
these endomorphisms has the opposite multiplication.

Let E_i=e_iB_J, let N_J be generated by the cones of its two
homogenizing arrows, and put

    Q_J=Perf(B_J-right)/N_J.

The source fraction construction gives

    θ:R_J^op→End_(Q_J)(E_0).

Thus θ(w_n^op) is an actual idempotent in Q_J for n∈J. Write U_n for
its image in the idempotent completion. This is exactly the datum
that was absent at the unmodified free-algebra stage.

There is an evaluation functor

    ev_J:Q_J→Perf(Gr(P-left))                               (4)

specified as follows: every vertex object maps to P; homogenizing
arrows map to the identity; all other arrows map to right multiplication
by the corresponding generator or auxiliary word in R. The relations
hold by (3), and the killed cones go to zero. It extends to the
idempotent completion and sends U_n to P r_n=F_n.

This specifies B_J and its actual evaluation maps from finite
polynomials. No reset action is imposed on B_J.

## 6. Undoubled objects and whole coefficient diagrams lift

Apply Section4 with D=Perf(B_J-right), N=N_J, and coefficient E.
The selected object U_n⊗E has an actual compact preimage in
Perf(B_J^op⊗E). Embed its E coefficient into A using j. This gives a
perfect object over the finite ordinary algebra

    D_J=B_J^op⊗A,       dim D_J=25 dim B_J,
    gl.dim D_J≤4.                                          (5)

Define the actual encoding

    L_J=(ev_J⊗Id_E)(Id⊗r):Perf(D_J)→Perf(Gr(P⊗E-left)).

Its data are the explicit evaluation (4) and the previously recorded
perfect phantom projection kernel. The lifted object's image is
F_n⊗E, with no added suspension copy.

For the stronger statement retaining all coefficient maps, apply
Section4 with coefficient E^e and the object

    U_n⊗Δ_E.

It gives a perfect kernel X_n over B_J^op⊗E_out⊗E_in^op, together
with an isomorphism of localized kernels to U_n⊗Δ_E. Set

    a_n=(Id⊗j)(X_n⊗_E^L−):
        Perf(E)→Perf(D_J).

This functor preserves compact objects: X_n is perfect and E is
proper, so forgetting its input E action is still perfect on the
output side. There is a natural isomorphism of actual kernels

    L_J a_n ≅ F_n⊗_k Id_(Perf E).                            (6)

Thus the existence theorem is at the level of coherent E-action
kernels, rather than only a dimension vector. Once such a kernel is
chosen, applying a_n to any finite diagram of perfect E-objects gives
compatible diagram maps over the ordinary D_J. Their chain matrices
have not been supplied here. The regular input E gives the undoubled
witness. All these images have the intended localized T_E-lifetime n+1.

The use of E^e in constructing a kernel does not change the ordinary
output algebra (5). It ensures that the auxiliary complex carries
the right E action needed for the functor (6).

Nothing in (6) gives a finite endofunctor sending a_n to a_(n−1).
That would require new maps between the lifted kernels and control
of the localization remainders.

## 7. Why this does not already solve the fixed150 encoding

In claim29 the C6 functor sends its four arrows to 1,u,v,t. Inverting
the identity-labelled arrow first gives the free algebra S0, up to
the evident two-object Morita presentation. The subsequent map is
S0→R, not the relation-cleared quotient Q_J above.

Let I=ker(S0→R), and m=(u,v,t) be the augmentation ideal. The
coordinate-zero character of the recursive algebra sends u,v,t to0,
so I⊆m. On the other hand

    uvu−u ∈ I,

because u and v have the matrix-unit recursion in the source. This
polynomial has nonzero linear part, while I²⊆m². Hence

    I/I²≠0,       Tor_1^(S0)(R,R)≅I/I²≠0.                   (7)

The ordinary quotient is therefore not a homological epimorphism.
With the phantom coefficient the derived multiplication remains

    (R⊗E)⊗^L_(S0⊗E)(R⊗E) → R⊗E
       ≅ (R⊗^L_(S0)R→R)⊗E.                               (8)

Its cone is nonzero by the field-valued Künneth formula: (7) is
nonzero and E is non-acyclic. The vanishing of K0(E) does not
annihilate this actual complex.

Thus this tensor functor is not the compact Verdier localization
with fully faithful dense image required in Section4. This is a
surviving derived relation obstruction to that identification, not
a proof that an individual undoubled object cannot nevertheless
occur in its image.

Nor does a general zero-K0 argument fill the gap for arbitrary
functors. For example the diagonal functor Perf(E)→Perf(E)×Perf(E)
has zero target K0 and image containing (E,E), but cannot produce
(E,0). Full dense triangulated image is an essential hypothesis.

For the unchanged150-dimensional encoder, the existence of actual
undoubled F_n⊗E preimages is consequently still open. Sections5–6
give a genuine finite enlargement in which the idempotents and the
localization hypotheses are present, and there the undoubled lifts
are proved.

## 8. Exact campaign consequence

The phantom coefficient can remove the odd double at a finite
relation-cleared encoding stage, even for the entire E-valued
coefficient functor. It cannot by itself turn the free-cover quotient
of claim29 into a homological localization: its Tor defect survives.

This is an undoubled compact encoding existence theorem for a prescribed
finite witness set, with an explicit finite ordinary source prescription.
The finite bounded kernel and its cone/roof certificate have not been
made explicit. The global finite reset and its intrinsic and ordinary
regular-side tests remain unconstructed.


## Canonical implications

The universal phantom kills K0 after tensoring with any small dg category, not only smooth proper ones. Actual dg localizations therefore admit undoubled compact lifts. For each finite witness set a finite ordinary enlargement has coherent phantom-valued lifts, by existence proof; no explicit bounded complex or reset is supplied. The fixed150 encoder remains non-homological and its undoubled preimages remain open.
