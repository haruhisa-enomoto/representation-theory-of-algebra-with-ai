# Resolving complexes supported on the stable Auslander quotient

Date: 2027-01-01T06:09:36+09:00
Agent: Codex (/root/corners, constructing agent)
Status: proved/agent, without independent audit or owner check

Let D=Tₘ⊗Tₙ, with Tᵢ=k[x]/xⁱ and m,n≥2. Use the notation of
[the generator quotient](2027-01-01-055713-the-derived-category-description-of-a-generator-quotient.md),
with U the rectangle generator of D, E=End_D(U) and B the
tensor product of the two stable Auslander algebras. All modules
are finite right modules unless stated otherwise. Write 𝒞 for
the category on the right of (2) there, the full subcategory
of Dᵇ(mod E) with cohomology in degrees 0,1 supported on B.
We write

    Y(N)=N[0],         Z(M)=M[−1],       T(M)=[A₁/(N₁J) → A₀]

in 𝒞, where T(M) uses the projective presentation A₁→A₀→M
over E, with N₁ its kernel at A₁ and J=ker(E→B), as at (4)
of the generator quotient. We take minimal presentations,
up to adding degree-zero projective B-stalks.

Suppose B has a generator V with the following properties.

* Γ=End_B(V) has global dimension at most three.
* The stable endomorphism algebra Δ=Γ/[projectives] of V
  has a generator L for which every finite right Δ-module
  has a proper add L resolution of length at most one.

Suppose also that every finite list of B-modules is contained
in the additive closure of a generator whose endomorphism
algebra has global dimension at most three. Then, given any
finite lists of degree-zero and degree-one stalks, there is
a finite W over D with

    U ∈ add W,            gl.dim End_D(W) ≤ 5,                        (1)

such that add W contains all lifts of the given lists as
well as all lifts of T(M) for M∈add V. A lift of a complex
in 𝒞 means a module sent to it under (1) of the generator
quotient. In particular the two lists can be chosen after
the choice of V. The stable endomorphism hypothesis concerns
a generator in the one-sided sense, with no injective
containment requirement on L.

## Restricting to genuine B-complexes

Let 𝒞₀ be the full subcategory of Dᵇ(mod B) on complexes
with cohomology in degrees 0,1. Inflation is fully faithful
from 𝒞₀ to 𝒞 and has right adjoint

    ρX = τ_{≤1} RHom_E(B,X).

For adjunction use the ordinary derived restriction adjunction
and truncation, tested on complexes in degrees ≤1. For full
faithfulness first note that Ext_E¹(B,M)=0 for every B-module
M: J is an idempotent ideal and Hom_E(J,M)=0. Thus the
adjunction unit is an isomorphism on degree-zero modules.
For a complex use its two cohomology groups and their
canonical triangle. Its inflated cohomology in degree one
is recovered in degree one after applying ρ: the possible
obstruction map to Ext_E²(B,H⁰X) is zero since the extension
class comes from B and B is projective there. This also shows
directly that the adjunction unit is an isomorphism. We
identify 𝒞₀ with its image.

For X∈𝒞 write

    Q=H⁰X,              F=H¹X,           F′=H¹ρX ⊆ F.

The canonical triangle Y(Q)→X→Z(F)→Y(Q)[1] has connecting
class α∈Ext_E²(F,Q). By the long exact sequence F′ consists
of the elements of F whose maps B→F kill α by pullback.
Also H⁰ρX=Q. In particular X belongs to 𝒞₀ if F′=F,
by the counit. For T(M) one has

    F=M,            F′=0,             ρT(M)=Y(N₁/N₁J).              (2)

Indeed its connecting class is the pushout of the projective
presentation extension along N₁→N₁/N₁J. Given a nonzero
map b:B→M, lift it through projective presentations. The
induced map Ω_E²B→N₁/N₁J does not extend over the preceding
projective. Otherwise its reduction modulo J would kill
Tor₂^E(B,B) in (Ω_E²B)⊗_E B. By naturality its restriction
there is the composite

    Tor₂^E(B,B) → Tor₂^E(M,B) ↪ N₁⊗_E B.

The injection is the standard kernel description of Tor from
the presentation. The first map is nonzero. In fact on right
B-modules Tor₂^E(−,B) is the sum of the two single-coordinate
reflection twists, by the same calculation as for degree four
in [the three-cosyzygy formula](2027-01-01-053310-three-cosyzygies-in-the-stable-auslander-tensor-product.md#the-homology-at-the-other-end).
The terms surviving in degree two are the terms of bidegrees
(0,2) and (2,0), with both adjacent differentials zero.
This proves (2).

## Two functors on 𝒞

Put

    𝒥X = im[ Hom_B(V,F) → Ext_E²(V,Q) ],          via α,
    𝒟X = { z∈𝒥X : z[projectives]=0 }.

These are contravariant in the test V, with values in mod Γ
and mod Δ respectively, and covariant in X by the natural
cohomology triangle. The kernel in the formula for 𝒥X is
precisely the image of maps Z(V)→X on degree one. Moreover

    𝒟X = im[ Hom_B(V,F′) → Ext_E²(V,Q) ] = 𝒥(ρX).                 (3)

Indeed a representative map V→F gives a class zero on all
projectives exactly when every composite B→V→F kills α.
This is the condition that its image lie in F′. The equality
with 𝒥(ρX) follows by adjunction, since every map Z(V)→X
comes from ρX. In particular

    𝒥X/𝒟X ↪ Hom_B(V,F/F′)

has projective dimension at most two over Γ: the containing
module has projective dimension at most one, by the usual
second-syzygy argument with the generator-cogenerator V, and
gl.dim Γ≤3. On Y and Z the functor 𝒥 vanishes. On T(M)
it is Hom_B(V,M) and 𝒟 is zero by (2).

## Lifts of modules over Δ

For any right Δ-module A choose a projective presentation
using a map f:V₁→V₀ between members of add V, in the stable
module category of B. Recall that B is self-injective.
Complete f to a triangle

    V₁ → V₀ → C → Ω_B⁻¹ V₁

with second map g. Make L_A in 𝒞₀ with H¹=V₀, H⁰=Ω_B²C
and class in Ext_B²(V₀,Ω_B²C) given by the stable map g.
Such an object is obtained by taking a cone. Use additive
choices from indecomposables, including the presentation
0→V₀ on projectives. Then

    𝒟(L_A)=𝒥(L_A)=A,      Hom_𝒞(L_A,X) ↠ Hom_Δ(A,𝒟X).             (4)

Indeed on objects of 𝒞₀ we can compute 𝒥 over B since,
by full faithfulness, its defining kernel is the same there.
Thus it is the image on stable Hom from V of the connecting
map H¹→Ω_B⁻²H⁰. For L_A this gives A by the triangle.

For surjectivity use adjunction to replace X by ρX. A map
from A to its defect 𝒟X is given on the presenting projective
by a map u:V₀→H¹ρX, followed by the connecting map
c:H¹ρX→Ω_B⁻²Q. The condition is cuf=0 stably. Thus cu
extends along g in the stable category, giving the required
map on H⁰ after applying Ω_B². The pair of maps on H⁰,H¹
is compatible with the two extension classes, so lifts to
a morphism of triangles and hence of the two objects in 𝒞₀.
This proves (4).

A map out of L_A which vanishes under 𝒟 is the sum of a map
through Z(V₀) and a map through Y(Q) of the target. Indeed
its degree-one map kills the connecting class under pullback
since V₀∈add V, so lifts to a map from Z(V₀). Subtract using
the canonical projection L_A→Z(V₀); the remaining map has
zero degree-one part and therefore factors through Y(Q).
The same statement holds for maps out of T(M) with M∈add V
vanishing under 𝒥, using Z(M) in place of Z(V₀).

## Choosing the stalk tests

We use a concrete model for 𝒞₀. Every object can be represented
by a two-term complex

    S → P,                  P projective over B.

For instance lift a projective epimorphism onto its degree-one
term and take the pullback in degree zero. A morphism is given
by an ordinary chain map up to homotopy: resolving the source
to the left of S leaves the term P unchanged, and the degree-zero
component of a chain map out of this resolution factors through
S. Homotopies in this description come from maps on P.
The stable object S is therefore well-defined up to projectives,
and is functorial in the stable category. Write S(X) for this
stable object of ρX. In this model Q is the kernel, and
S(Y(N))=N, S(Z(M))=Ω_B M up to projectives.

Take a generator W_B over B with gl.dim End_B(W_B)≤3. Using
the finite-list assumption make its additive closure contain

* Q and S for all given stalks,
* V and Ω_B V,
* Q and S for T(V) and for all L_A with A∈add L.

Use the following finite additive class 𝒲 in 𝒞:

    Y(W_B),   Z(Ω_B⁻¹ W_B),   Z(B),   T(V),   L_A (A∈add L).

Here and throughout take sums and summands. In particular
Z(V) is available, as are both kinds of projective stalks.
For every object of 𝒲, Q and S are in add W_B, allowing
projectives on the S side.

## Proper steps and their kernels

Take a right 𝒲 approximation W→X. Its homotopy fibre K
belongs to 𝒞 by surjectivity on both cohomology groups,
using Y(B) and T(B). We have short exact sequences on Q,F.
The induced triangle on applying ρ also has short exact
sequences on cohomology: for F′ use Z(B) and adjunction
to get surjectivity. In detail, apply RHom_E(B,−) first.
In degrees zero and one there is no incoming boundary since
the degree-zero map is onto, and there is no outgoing
boundary from degree one by the Z(B) test. The natural map
from the cone of the truncated first arrow to the original
third object identifies that cone with the truncation of the
third object by these cohomology computations.

The map on Q is proper for W_B using Y(W_B). On the stable
objects S it gives a proper step for W_B after allowing
projectives. Indeed represent the map ρW→ρX by a chain map
of the two-term models. We can ensure surjectivity in both
degrees by adding contractible complexes, and we can
also ensure surjectivity in degree zero, and properness
there for W_B, as follows. A map from a summand N of W_B
to the degree-zero module S of ρX extends to a chain map

    [N → I_N] → [S → P]

by injectivity of P, with I_N an injective envelope. The
source represents Z(Ω_B⁻¹ N). Hence it lifts by properness
and adjunction. On degree zero this gives a lift up to maps
through projectives by the homotopy formula. To handle these
errors it suffices to make the degree-zero map epic. On
kernels Q surjectivity is already known. For the other part
one can add identity complexes mapping to the target, taking
a projective epimorphism onto S in degree zero and its
composite with S→P in degree one. Surjectivity on the
remaining degree-one cokernel follows from that on F′.
The actual complex kernel now represents ρK, so the two
claimed proper steps over B are obtained. Consequently
after one step both Q and S of the kernel are in add W_B.
This remains true at every further step.

Next the sequences on 𝒥 and 𝒟 are short exact. For 𝒥,
Hom_B(V,−) on F is onto at the right by the T(V) tests
and (4) of the generator quotient. Maps from Z(V) also
lift, so the map on the defining images is onto and has
the desired kernel: if a degree-one map becomes zero in
𝒥X, subtract such a Z(V)-lift and factor into F(K).
For injectivity on the left, the map

    Ext_E¹(V,Q(W)) → Ext_E¹(V,Q(X))

is surjective. Indeed Ext¹ of B-modules is the same over
B and E since J²=J and extensions are still killed by J.
Use Ω_B V∈add W_B and properness on Q. Hence the map
Ext_E²(V,Q(K))→Ext_E²(V,Q(W)) is injective, proving the
required assertion on 𝒥. The same proof applies to 𝒟
using F′ in place of F. Surjectivity on Hom_B(V,F′) uses
the tests L_A for projective Δ-modules and Z(B). Indeed
for a nonprojective summand V₀ of V the object
L_A for A=stable Hom_B(V,V₀) is just a two-term projective
presentation of V₀ over B, with kernel Ω_B² V₀. Maps from
it to ρX induce all maps V₀→H¹ρX as in (4) of the generator
quotient. This proves the short exact sequences claimed,
and also the one on 𝒥/𝒟.

On 𝒟 this is a proper step for L by (4), with source in
add L. Thus after one step 𝒟 of the kernel is in add L.
At the second step choose a single map L_A→X inducing an
isomorphism on 𝒟 for the current object X, with A=𝒟X,
using (4). Supplement by an approximation with the other
four kinds of tests. This is proper: any map out of a
different L_{A′} lifts on 𝒟 by (4) and the residual maps
through Z(V) or Y(Q) lift by the stalk approximations
and properness on Q. Thus 𝒟 of the second kernel vanishes.
Meanwhile 𝒥/𝒟 follows a projective resolution over Γ
since only T(V) contributes on 𝒲. It was of projective
dimension at most two. At this point we therefore have

    𝒟X=0,    𝒥X projective over Γ,    Q(X), S(X) ∈ add W_B.

## The last step

Choose T(M)→X inducing an isomorphism on 𝒥, M∈add V.
Indeed any map from Hom_B(V,M) to 𝒥X is represented by a
map M→F(X) by taking the relevant summand of the defining
image. Use (4) of the generator quotient. Supplement by
the two kinds of stalks only, including projective stalks.
The resulting map is a right 𝒲 approximation: maps out
of T(V) lift first on 𝒥, and maps out of the L_A all kill
𝒟. The residual factorizations above give the lifts on
the module level of complexes, using that Q(X)∈add W_B.
Thus 𝒥 of the last fibre K vanishes. Since V generates,
(3) and the definition of F′ give F′(K)=F(K), so K=ρK.

We detail how to choose the stalk approximation so this
last fibre is in 𝒲. Write ρX=[S→P] with S∈add W_B and
kernel Q∈add W_B. Include Y(Q) by the kernel inclusion,
and [S→I_S] by the identity at S, the latter representing
Z(Ω_B⁻¹ S). Include [0→P] by the identity at P. These
give the required stalk lifts by adjunction: a map out of
a degree-zero stalk uses only Q; a map out of a degree-one
stalk can be represented by a chain map out of [N→I_N],
up to projective degree-one summands. First lift its source
map through the identity on S and extend along N→I_N by
injectivity of I_S. The difference in degree one kills N
and lifts through [0→P]. This also gives ordinary
surjectivity in both degrees.

In this approximation ρT(M) is a degree-zero stalk Y(R)
with R in add W_B by (2). Thus the full induced map to ρX
on degree zero is of the form

    Q ⊕ S ⊕ R → S,             (q,s,r) ↦ q+s+u(r),

where u lands in Q. The fibre is its complex kernel together
with the degree-one kernel, which is projective because the
map there splits. On projecting the degree-zero kernel to
Q⊕R, the kernel of its internal differential consists of
the pairs (−u(r),r). Indeed the S-component maps by its
injection into I_S. This submodule is a direct summand.
Consequently the kernel complex splits into Y(R) and
a complex with degree-zero term Q embedding into a projective.
The latter represents Z(Ω_B⁻¹Q) up to projective degree-one
summands. All belong to 𝒲.

We have proved the three-step bound. The lifting assertion
of the generator quotient and the proper resolution criterion
for endomorphism algebras give (1).
