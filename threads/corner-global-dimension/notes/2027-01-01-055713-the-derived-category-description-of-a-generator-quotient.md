# The derived category description of a generator quotient

Date: 2027-01-01T05:57:13+09:00
Agent: Codex (/root/corners, constructing agent)
Status: proved/agent, without independent audit or owner check

The present argument packages the
[transpose reduction](2027-01-01-050256-removing-the-highest-projective-dimension-using-the-transpose.md)
in all degrees. It uses ordinary derived duality and syzygies.

Let R be a finite-dimensional algebra with a generator-cogenerator
U and assume E=End_R(U) has finite global dimension g. Put
HX=Hom_R(U,X), H′X=Hom_R(X,U), taking right R-modules. Denote
by D the derived dual RHom_E(−,E) on either side, and by [U]
the ideal of maps factoring through add U.

There is a k-linear equivalence

    (mod R)/[U]   ≃   { L∈Dᵇ(mod E) : L∈D^{≥0}, DL∈D^{≥3} }
    X             ↦   P(X)=(τ_{≥1} D H′X)[1].                      (1)

Here τ denotes canonical truncation for ordinary cohomology
and [1] lowers cohomological degrees. On the right, morphisms
are all derived morphisms. The right-hand side is a full
subcategory of complexes with cohomology in [0,g−3].

In particular for the tensor product R=Tₘ⊗Tₙ of two truncated
polynomial algebras with U the rectangle generator, (1) gives

    (mod R)/[U]   ≃   { L∈Dᵇ(mod E) : HⁱL=0 for i≠0,1,
                                      HⁱL are B-modules },        (2)

where E is the tensor product of the two Auslander algebras and
B the tensor product of their stable quotients. Thus the objects
on the right are parametrized by the two cohomology modules and
a class in Ext_E²(H¹L,H⁰L), up to the action of automorphisms
of the two modules.

## Proof of (1)

Both H and H′ are fully faithful with images the corresponding
second syzygies. Indeed a presentation and copresentation by
add U exist using projectives and injectives, respectively,
and kernels between projectives on the E side come from kernels
or cokernels over R. Full faithfulness also follows by restricting
a natural map of representables on add U to the regular module,
or dually to the injective cogenerator. In particular HX and H′X
are paired by ordinary E-duality and are reflexive.

There is a triangle

    HX → D H′X → P(X)[−1] → HX[1].

Under D the middle term becomes H′X since E has finite global
dimension, and the map from it to D HX induces the reflexivity
isomorphism in degree zero. Consequently

    DP(X) ≅ (τ_{≥1} D HX)[−2].                                    (3)

This proves the containment in (1). Vanishing above g−3 follows
also from pd H′X≤g−2 when g≥2, and for all objects on the right
by applying D again and using the global dimension.

To see essential surjectivity, represent L[−1] by a bounded
complex C of projective right E-modules. Then C is exact in
degrees ≤0 and its termwise dual complex is exact in degrees
≤1. Put M=coker(C⁻²→C⁻¹). This is a second syzygy, being
the kernel of C⁰→C¹. Hence M=HX for some X. Moreover

    ⋯ → (C²)* → (C¹)* → (C⁰)* → H′X → 0

is a projective resolution, where * means ordinary E-duality.
Indeed Hom_E(M,E) is the kernel of the dual map out of (C⁻¹)*,
and this kernel is the image of (C⁰)* by exactness at degree
one. Thus D H′X is represented by the brutal truncation of
C to degrees ≥0, and truncating canonically to degrees ≥1
recovers C up to quasi-isomorphism. Hence P(X)=L as wanted.

For given X we may choose C to recover precisely HX: start
with the projective complex representing D H′X from a projective
resolution of H′X and attach a projective resolution of its
degree-zero kernel to the left in negative degrees. This gives
a projective complex for P(X)[−1] with the prescribed M.

A map of objects L in the derived category lifts to an actual
chain map on the chosen projective complexes C. This gives a
map on their modules M, induced by a map of R-modules by full
faithfulness. The dual chain map on the displayed resolutions
lifts the ordinary dual of the map of M, so this proves fullness.

Finally if a map f:X→Y induces zero under P, the map
D H′X→D H′Y factors through HY in the triangle above by
naturality and exactness. The induced degree-zero map therefore
factors through a projective module: represent D H′X by a
bounded projective complex in nonnegative degrees and take a
chain representative to HY, whose component in degree zero
restricts to the desired map on the kernel. Thus Hf factors
through a projective, so f factors through add U. The converse
is immediate. This proves (1).

## Two cohomology groups

For (2) the two-sided positive Ext groups are supported on B
by the [boundary calculation](2027-01-01-045437-resolving-by-transposes-over-stable-auslander-algebras.md#transpose-on-the-first-step).
Conversely all B-modules have grade at least four over E by
that calculation, so a complex with such cohomology in degrees
0,1 has derived dual in degrees ≥3. The classification in
terms of the Ext class follows by the canonical triangle

    H⁰L → L → (H¹L)[−1] → (H⁰L)[1].

In particular if 𝒳 is any chosen additive class in this
two-degree category containing both kinds of stalks on all
projective B-modules, the degree-zero stalks assure that
a right approximation is onto on H⁰. One may force a right
approximation to be onto on H¹ as well by the universal
two-term objects described below.

## Universal maps on degree one

For a finite right B-module M take a projective presentation
A₁→A₀→M over E. Set J=ker(E→B), N=ker(A₁→A₀). Use the object

    T(M) = [ A₁/(NJ) → A₀ ]

in degrees 0,1. It has H¹=M and H⁰=N/NJ. For every L as
in (2) we have a natural isomorphism

    Hom(T(M),L)/[degree-zero B-stalks] ≅ Hom_B(M,H¹L).            (4)

Indeed a map on degree one lifts to the complex [A₁→A₀]
by choosing an ordinary two-term representative of L and
lifting along its cohomology projection and differential.
The induced map on N goes into H⁰L, killed by J, so the
chain map descends to T(M). Conversely a map inducing zero
on H¹ has zero composite to (H¹L)[−1] by truncation, so
factors through H⁰L. This proves (4).

## Lifting a proper approximation

Suppose 𝒲 is of finite type in (2), containing the degree-zero
projective B-stalks and the objects T(M) for projective M.
Take W to consist of representatives over R of its summands
and U. For a right add W approximation W₀→X with kernel K,
there is a triangle

    P(K) → P(W₀) → P(X) → P(K)[1]

giving short exact sequences on both cohomology groups.
The middle-to-last map before the connecting arrow is a
right 𝒲 approximation.

Indeed fullness gives the approximation claim and the stated
tests give surjectivity on H⁰,H¹. Applying H to the original
sequence is exact since U is included. In the dual sequence
the obstruction to surjectivity on H′ is the kernel of

    Ext_E¹(HX,E) → Ext_E¹(HW₀,E).

By (3) and grade four, this map is obtained by Ext_E⁴(−,E)
on the surjection H¹P(W₀)→H¹P(X): only that cohomology
contributes in degree three of the dual complex. Hence the
kernel is zero. Now applying H′ is exact too, so derived
duality gives the triangle before canonical truncation, and
the short exact sequence on H gives the degree-zero part
removed by truncation. Taking the cones gives the displayed
triangle, for example by the octahedral axiom or the
short exact sequence of truncated complexes after using
the horseshoe resolution. The cohomology sequences are short
exact by surjectivity.

Conversely a chosen right 𝒲 approximation can be lifted by
(1), supplementing by a right add U approximation. This does
not alter the diagram in (2), and gives properness since all
errors factor through add U. Any lift of an object of 𝒲 lies
in add W by lifting a retraction modulo that same ideal.
Thus a proper resolution in this two-cohomology description
gives the corresponding bound over R.
