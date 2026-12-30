# How much of the singular category is seen by the periodic regular module?

Date: 2026-12-26T17:58:29+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let j be inflation along a periodic quotient Λ→R. The single
object jR sees the ordinary derived category on the inflated
objects via its dg endomorphisms. In the singularity category
it need no longer see every map. We prove that the kernel on
maps between inflations is a square-zero ideal. The map test
uses the entire complex of maps from jR with its action. Testing
only the induced linear functions on its cohomology would be
a different question.

For the [sphere families](2026-12-26-174333-relative-cohomology-of-sphere-families-and-embeddings-of-whole-module-categories.md#1-the-geometric-statement) this
determines all the products. The extra lists of negative maps
there form a square-zero ideal. In particular the degree-zero
singular endomorphisms of the module from the twice suspended
three-sphere form the dual numbers. The two extra lists can also
be kept arbitrarily far below zero.

## 1. A square of complexes

Use finite left modules over finite-dimensional algebras over k.
Assume R=Λ/ΛeΛ with a period of length d≥2,

    0 → jR → P_{d−1} → ⋯ → P₁ → Λ(1−e) → jR → 0,

as in [recognition](2026-12-26-165302-one-period-determines-the-supported-derived-and-singular-categories.md#1-the-recognition-theorem), with P_i
in add Λe and the period bimodule invertible, so the twist τ
there is an automorphism. Use bounded complexes X,Y of finite
R-modules. No bound on the regular dual is imposed. We use
the notation

    O_R(X,Y)=RHom_R(X,Y),       X^∨=O_R(X,R),
    I_R(X,Y)=X^∨ ⊗ᴸ_R Y,        S_R(X,Y)=cone(I_R(X,Y)→O_R(X,Y)).

Where an unbounded second argument occurs in O or I, use derived
Hom or tensor in all modules. The finite-support model of I and
the identification of S with maps in the singularity category
on bounded objects are recalled in [the comparison argument](2026-11-28-145615-singular-morphisms-of-tensor-products-and-isolated-self-extensions.md#the-external-tensor-product-in-singularity-categories).

Use the following dg algebras and R-bimodule. The opposite is
graded in each case.

    E = O_Λ(jR,jR)ᵒᵖ,         F = S_Λ(jR,jR)ᵒᵖ,          L = cone(E→F).

More precisely resolve jR by a bounded-above complex P of finite
projective Λ–R bimodules. Take E to be the opposite algebra of
all Λ-linear maps of P into itself. For F quotient E by the
ideal of maps with only finitely many nonzero components on
each homogeneous diagonal. Thus L≃I_Λ(jR,jR)[1], with the
bimodule actions as in E. Write ⊗ for derived tensor over R
in the formulas below unless indicated otherwise.

**Proposition.** There is a homotopy pushout square of complexes
over k, with the vertical maps induced by E→F on the left and
localization on the right,

    X^∨ ⊗ E ⊗ Y  ──────→  O_Λ(jX,jY)  ≃ O_R(X,E ⊗ Y)
          │                     │
          ↓                     ↓
    X^∨ ⊗ F ⊗ Y  ──κ───→  S_Λ(jX,jY).                                    (1)

Both horizontal maps use composition, via the inflated regular
module. The following splitting is in D(Rᵉ),

    F ≃ E ⊕ L,               H^{>−d}(L)=0.                              (2)

The maps on (1) therefore give a splitting in D(k),

    S_Λ(jX,jY) ≃ O_R(X,E ⊗ Y) ⊕ I_R(X,L ⊗ Y).                            (3)

On the second summand the map into S is κ after (2).
In the case of a quiver of exact functors with invertible linear
parts, E⊗Y and L⊗Y are precisely the two [objects of nonnegative
and negative powers](2026-12-26-173657-negative-powers-of-the-period-compute-the-extra-singular-maps.md#1-the-two-objects-over-the-original-algebra).
In particular (3) specifies how to use composition with that
additive calculation. For a single untwisted vertex compare
also [the homotopy pullback for an external tensor product](2026-11-28-145615-singular-morphisms-of-tensor-products-and-isolated-self-extensions.md#the-external-tensor-product-in-singularity-categories).

### Proof

Let Q_X,Q_Y be bounded-above resolutions by finite projectives
over R and write X′=P⊗_R Q_X, Y′=P⊗_R Q_Y for ordinary tensor
complexes. They resolve jX,jY by finite projectives over Λ.
Represent X^∨ by a homotopically projective resolution with a
map to Hom_R(Q_X,R). Such resolutions can for instance be built
by adjoining free generators in successive steps for cycles
and relations. With this choice on the left and Q_Y on the right,
ordinary tensor complexes in the two rows compute the derived
ones. For example a homogeneous map Q_X→R gives a map X′→P
by tensoring on the left. Each element of Q_Y gives a map
P→Y′. Compose these with maps P→P in between, using the tensor
signs. Finite support in the middle gives finite support in
the result, so this defines the two horizontal maps, including
their compatibility with the quotient. The identification on
the top right is [derived adjunction](2026-12-26-165302-one-period-determines-the-supported-derived-and-singular-categories.md#3-from-endomorphisms-to-all-the-supported-objects).

The square is a homotopy pushout exactly when the map on the
fibres of the vertical arrows is a quasi-isomorphism. This map is

    X^∨ ⊗ I_Λ(jR,jR) ⊗ Y → I_Λ(jX,jY).                                   (4)

Under the identification of finite-support maps with derived
dual tensor target, it is given by the evaluation comparison

    X^∨ ⊗ O_Λ(jR,Λ) → O_Λ(jX,Λ)

followed by derived tensor over Λ with jY. Indeed on projective
resolutions a map with finite support is a finite sum of maps
factored degreewise through Λ. Composition on either side is
exactly these operations.

The evaluation comparison becomes an isomorphism after this
tensor. We recall the argument since X may have infinite pd.
Use B=eΛe and the triangle of bimodules

    Λe ⊗ᴸ_B eΛ → Λ → Π

of [the singular localization calculation](2026-12-26-165302-one-period-determines-the-supported-derived-and-singular-categories.md#4-the-singular-localization).
Here eΛ is perfect on the left over B. For both source objects
jR and jX, applying O_Λ(−,Λe ⊗ᴸ_B eΛ) amounts to applying
O_Λ(−,Λe) and tensoring over B with eΛ, by perfectness.
Derived tensor with jY thus kills these terms since e jY=0.
It remains to check the comparison for Π. There

    O_Λ(jR,Π) ≃ K[d−1],

where K is regular on the left over R with right Λ-action
through the twist on R, by [the calculation on Π](2026-12-26-165302-one-period-determines-the-supported-derived-and-singular-categories.md#5-regular-duals-and-maps-through-projectives).
The map for Π is therefore X^∨⊗K[d−1]→O_R(X,K[d−1]), an
isomorphism by left projectivity. This proves (4), hence (1).

The same computation gives

    I_Λ(jR,jR) ≃ K ⊗ᴸ_Λ jR [d−1].

Thus L has top −d. In D(Rᵉ) the map from I_Λ(jR,jR) to E
is zero by the degree ranges, since E is supported in degrees
≥0. The triangle splits as in (2). The section L→F is unique
there since maps L→E vanish as well. Splitting the left side
of (1) and using the pushout gives (3). In the quiver case
the expression for L⊗Y is I_Λ(jR,jY)[1], as follows also from
(4) at X=R. This is the indicated negative-power formula.

## 2. A square-zero kernel

Test singular maps by applying the enhanced Hom functor from
jR, with values in the derived category of left dg F-modules.
It sends jY to F⊗Y by (1) at X=R. Indeed the composition map
there is F-linear and the top horizontal map is invertible.
Thus on morphisms the test takes values in

    RHom_F(F⊗X,F⊗Y) ≃ O_R(X,F⊗Y).                                       (5)

The tensor formula on the left uses the map R→F. Its adjunction
can be checked by using Q_X and the induced resolution over F.
In particular this comparison includes the R-linearity on
a resolution of X.

**Theorem.** Under (2),(3) and (5) the map is

    identity on O_R(X,E⊗Y),
    evaluation I_R(X,L⊗Y) → O_R(X,L⊗Y).                                 (6)

On the graded category of all such objects jX the kernel is a
square-zero ideal. In fact a map in the kernel annihilates by
postcomposition the whole image of κ with matching target.

### Proof

In the resolution model a map v:Y′→Z′ modulo finite support
acts on the maps out of P by postcomposition. Its adjoint under
(5) is

    Q_Y → S_Λ(P,Y′) → S_Λ(P,Z′),                                        (7)

where here S uses the indicated resolutions directly. The
first arrow comes from inserting each coefficient of Q_Y after
P. On ordinary maps this gives the usual derived adjunction
followed by E→F. On the lower left of (1) one is precomposing
κ with the insertion of coefficients of Q_X. In the tensor
description of κ this just evaluates X^∨ against Q_X. This
gives the evaluation on I_R(X,F⊗Y). Restrict to L to obtain
(6). These assertions are identities on the tensor and Hom
models used for (1), with graded signs for composition.

If the test of a homogeneous class v is zero, its adjoint (7)
is nullhomotopic over R, since Q_Y is bounded above projective.
The composite of v with κ for X,Y factors on complexes through

    X^∨ ⊗ F ⊗ Q_Y → X^∨ ⊗ F ⊗ S_Λ(P,Z′) → S_Λ(X′,Z′).

In this line use the chosen resolution of X^∨ and ordinary
tensor complexes. The first arrow applies (7) to the last
factor. The second is composition, using maps X′→P from the
first factor. One sees the factorization on a simple tensor
by composing in the indicated order through P. Thus the
composite is nullhomotopic. By (6) and (3) every kernel class
is in the image of κ. This proves the assertion for all
composable pairs of kernel classes.

For comparison the second summand of (3) alone need not be an
ideal. At a single vertex over k the positive and negative powers
multiply as Laurent monomials. In this case the kernel in (6)
is zero. More generally for X perfect over R the test on maps
out of jX is an isomorphism, since evaluation is then invertible.

## 3. Products for the relative orientation construction

Use the [algebraic criterion for families](2026-12-26-174333-relative-cohomology-of-sphere-families-and-embeddings-of-whole-module-categories.md#2-a-criterion-in-terms-of-exact-functors),
with B the finite-global-dimension base and ℓ the orientation
line in the geometric case. To avoid a conflict of notation let
T denote the autoequivalence called L there, tensor by ℓ in that
case. Denote the algebra before passing to period d=a+n−1 by R
in this section and the final one by Λ. Write Z V for the object
over R, so ΨV=jZ V. Here a,n≥2 and d is even. These are the
quivers of exact functors used in §1 by [the quotient description](2026-12-26-165302-one-period-determines-the-supported-derived-and-singular-categories.md#7-which-presentations-does-this-compare).

**Corollary.** The full graded category of singular maps on the
ΨV is the square-zero extension of the ordinary graded derived
category on V by

    ⊕_{m≥0} O_B(V,T⁻¹ W)[a−2+md]
    ⊕ ⊕_{m≥0} O_B(V,T W)  [n−2+md],                                    (8)

taking cohomology. The actions of ordinary maps are the usual
composition and composition after applying T⁻¹ or T to a map
on the target, with the signs for the shifts. The whole group
(8) is exactly the kernel of (5). In particular any two
composable maps in the two lists have zero composite, including
maps between different objects.

### Proof

By [the two-functor calculation](2026-12-26-173657-negative-powers-of-the-period-compute-the-extra-singular-maps.md#4-testing-a-functor-by-composition-with-one-extension)
and [the application to the orientation class](2026-12-26-174333-relative-cohomology-of-sphere-families-and-embeddings-of-whole-module-categories.md#all-maps-and-the-regular-bound),
the first term of (3) is O_B(V,W), and the second is (8).
The test (6) on this latter term has target O_R(ZV,L⊗ZW).
We claim that

    O_R(ZV,L⊗ZW) ≃ O_B(V,W)[−1].                                       (9)

Indeed use the same presentation (10) of the two-functor
calculation with ordinary maps into the negative powers.
On these powers the comparison pairs exponent −m with exponent
−m−1 for every m≥1, by [−m]_q times the same isomorphism χ_O
as on the positive powers. For Hom into this possibly unbounded
target use products. Each shifted vertex sum is a product by
the degree ranges, and derived Hom out of a fixed source
preserves products. Every paired contribution is acyclic. The
target term at −1, missed by all those maps, contributes

    O_C(H EV,G EW)[d−1] ≃ O_B(V,W)[−1]

in the notation of the criterion. This proves (9).

At V=W=B the source (8) has cohomology in degrees ≤0, since
T and its inverse are exact. The target (9) is in degree one.
The map in (6) is therefore zero even with both B-actions.
Indeed one retains these actions by taking resolutions of
Z B as R–B bimodules. The map is evaluation in D(Bᵉ), and
the usual truncation subcategories there are orthogonal in
these ranges. All bounded B-complexes are perfect. Tensor on
the source side with RHom_B(V,B) and on the target side with W
to obtain the assertion for V,W. To check this extension one
can simply use bounded resolutions by finite projectives over
B. The two sides of (6) are then obtained by finite totalization,
and evaluation commutes with these totals. This proves vanishing
on (8) for all pairs, and hence the square-zero assertion by §2.

We spell out the bimodule identification for the actions.
In (8) at the regular module, the two types of coefficients
are T⁻¹ B and T B with their right multiplications transported
by the functors. The [two source calculations](2026-12-26-174333-relative-cohomology-of-sphere-families-and-embeddings-of-whole-module-categories.md#the-category-of-maps-into-f)
of I give these with the indicated shifts even as bimodules.
Indeed each of the individual calculations before taking the
power sums has cohomology in a single degree at B. Its actions
are given by the functorial comparisons there, so truncation
identifies the bimodule complex. The map χ_I is zero with both
actions since it factors through the acyclic complex of
finite-support maps between the two copies of the original
fibre coefficient at B. Thus taking its fibres gives the same
splitting of the two lists in D(Bᵉ). The negative-power
calculation can be performed with the right B-action throughout,
by the matrix calculation for bimodules. Hence finite
totalization as above gives precisely the stated two-sided
action. The lift of the ordinary summand is Ψ, which preserves
composition. This proves the corollary.

### A single sphere

For a pointed three-sphere with n=2 over a point, the graded
singular endomorphism algebra is k with a square-zero ideal
having one basis element in each of the degrees

    −4m,     −1−4m                  (m≥0).

Thus its degree-zero ring is k[ε]/(ε²). With n=4 the two lists
instead begin in degrees −1,−2 and repeat with step −6. The
degree-zero ring is then k. All of these formulas persist for
syzygies since taking syzygy shifts the object in the singularity
category. They describe the singular endomorphism ring, without
identifying it with the ordinary endomorphism ring of a particular
syzygy.

More generally for a base of finite global dimension b and a
chosen positive integer l, taking a,n>b+l+2 makes the singular
and ordinary groups on all modules agree in every degree ≥−l.
Equation (8) records the extension outside that range.
