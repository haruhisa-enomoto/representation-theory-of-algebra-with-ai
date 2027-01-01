# The Auslander–Reiten conjecture fails for cellular algebras

Date: 2027-01-01T06:53:24+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

## Result

Let k contain an element of infinite multiplicative order.

* There is a split basic algebra over k with 32 simples,
  nonsingular Cartan matrix and a simple-fixing k-linear
  anti-involution, for which ARC fails.
* There is a split basic **Graham–Lehrer cellular**
  algebra with 32 simples over k for which ARC fails. It can
  have all cell modules semisimple.

Thus in particular both assertions hold over ℚ. This settles
the cellular question of [ARC-Q11(2)](../QUESTIONS.md#arc-q11).
Outside characteristic two the second assertion follows from the first by
[the square-zero extension theorem](2027-01-01-063901-when-a-square-zero-extension-can-be-made-cellular.md).
Section 7 handles characteristic two. The number of vertices comes from two
copies of the tensor product of algebras on 2, 2 and 4 vertices.

We adapt the [one-arrow argument](../ONE-ARROW.md). For an
algebra with duality, using an arrow between two blocks also
requires the opposite arrow. It has its own contribution to
singular Hom. Taking a high syzygy of the arrow bimodule moves
the two contributions in **opposite** directions in degree.
Then just one of them can affect positive self-maps of the cone.
A second change is the use of two copies of a single exceptional
simple. A map through its projective removes a whole term of
the finite-support calculation while leaving an ordinary class
in degree three.

## 1. Notation and the singular calculation

Modules are finite left modules. D is k-duality. Tensor products
without a subscript, including external products denoted by ⊠,
are over k. Paths are composed from right to left. The superscript
r uses an anti-involution to convert left modules to right ones
or conversely, without dualizing the vector space.

Use the complexes

    O_R(X,Y) = RHom_R(X,Y),
    I_R(X,Y) = RHom_R(X,R) ⊗ᴸ_R Y,

and let Q_R(X,Y) be the cofiber of the evaluation I→O.
Use bounded finite complexes X,Y, usually with bounded regular
dual O_R(X,R). We write top for the greatest degree of nonzero
cohomology, allowing −∞. By the
[finite-support formula](2026-11-28-145615-singular-morphisms-of-tensor-products-and-isolated-self-extensions.md)
the cohomology of Q gives graded Hom in the singularity category.
On bounded-above finite projective resolutions this amounts to
dividing all maps by the subcomplex of maps with finite support
in resolution degrees. Products with ordinary maps can be
computed on representatives. The terms O and I, and evaluation,
respect external products for these bounded tests with bounded
regular dual. For O this follows on resolving the sources
against bounded targets. For I use the same rule for the regular
duals, followed by tensor product of resolutions.

Recall [Claim 7](../CLAIMS.md#7-arc-in-the-singularity-category-with-bounded-regular-dual).
To contradict ARC it suffices to find a nonzero object with
bounded regular dual and no positive self-maps in the singularity
category. The image of the bounded-regular-dual category is
triangulated, since it contains the perfects before localization
and one can represent morphisms by roofs with perfect error.

A high syzygy of such an object is a module up to shift and has
no positive extensions to the regular module. For such a module
the stable Hom formula for positive self-Ext is unchanged by
all further syzygies, giving the assertion by stabilization.

We will use a directed mixed calculation over two algebras A,B.
Let X,Y be modules over A,B respectively, with bounded regular
duals. For a bounded complex U of B–A bimodules define

    O_U = RHom_B(Y,U ⊗ᴸ_A X),
    I_U = RHom_B(Y,U) ⊗ᴸ_A X,
    Q_U = cofib(I_U → O_U).                                      (1)

Require RHom_B(Y,U) and U⊗ᴸ_A X bounded. The map is the usual
tensor comparison. The construction is exact in U, using
complexes for the natural comparison and its cone. It is also
compatible with the actions of ordinary derived endomorphisms
of X,Y. For a perfect bimodule complex Q_U vanishes. Indeed
one can check this on B⊗A, when the comparison is the identity
on RHom_B(Y,B)⊗X. Here and below perfect for a bimodule alone
means perfect over the enveloping or corresponding product
algebra. Also (1) has the external product rule on O_U,I_U
and the comparison for the bounded tests used below.

## 2. The doubled arrow

Assume A,B split basic with simple-fixing anti-involutions,
both written ρ, and nonsingular Cartan matrices over ℚ.
For U write Uᵒ for its reversal, an A–B bimodule on the same
space with a·uᵒ·b = (ρ(b)uρ(a))ᵒ. For complexes reverse the
two actions while retaining the complex degrees and differential.

First take a single B–A bimodule P projective on the right.
Form

    Γ = [ A     Pᵒ               ]
        [ P     B ⊕ (P⊗_A Pᵒ)  ].

The product Pᵒ·P is zero. P·Pᵒ is tensor product in the
displayed ideal, which is square-zero and kills both crossings.
These rules are associative by balancedness. Extend the two
involutions by exchanging the crossings, sending
p⊗rᵒ to r⊗pᵒ. This is an anti-involution fixing all simple
types since the ideal generated by the crossings has cube zero.
In particular Γ is split basic.

For a bimodule P write C_P for its matrix of corner dimensions,
rows on the left, columns on the right. Since P is projective
on the right, its row multiplicities as a sum of right
projectives form C_P C_A⁻¹. Reversal transposes corner
dimensions. Thus

    C_Γ = [ C_A      C_Pᵀ                   ]
          [ C_P      C_B + C_P C_A⁻¹ C_Pᵀ ].

We use primitive idempotents fixed by the involutions in
our examples. This matrix is nonsingular by the Schur
complement.

Write e,f for the units of A,B, and use Γ-modules

    JX = Γe⊗_A X,               iY = Y inflated along Γ→B.

The ideal ΓeΓ identifies with Γe⊗_A eΓ. It is projective
on either side since P is right projective. Thus Γ→B is a
homological epimorphism with B perfect on both sides, as seen
by tensoring its kernel sequence with B.

The functors J and i are fully faithful both on bounded derived
categories and on singularity categories. For J use the right
adjoint e(−), for i the left adjoint B⊗ᴸ_Γ−. These adjoints
preserve boundedness and perfects, and the pertinent unit or
counit is invertible. Also all maps from JX to iY vanish in
both categories, by e(iY)=0.

Put T_P=Pᵒ⊗ᴸ_B Y. Assume (1) has bounded inputs as specified,
and T_P is bounded with bounded regular dual over A. Then
JX and iY have bounded regular duals and there is a splitting

    Q_Γ(iY,JX) ≃ Q_P ⊕ Q_A(T_P,X)[−1].                            (2)

The splitting respects the two actions by ordinary endomorphisms
in all degrees. Here is the verification. Take a bounded-above
projective resolution R of Y. A resolution of iY is the cone

    Γe⊗_A Pᵒ⊗_B R → Γf⊗_B R,

with map multiplication. Both complexes have projective terms.
On each term the map is injective with cokernel iR, by the
description of Γf and projectivity of the terms of R. Against
JX the induced map between the two Hom complexes is zero,
since Pᵒ kills P⊗_A X. Thus

    O_Γ(iY,JX) ≃ O_P ⊕ O_A(T_P,X)[−1].

One may replace X here by its projective resolution, giving
compatibility with both actions by chain maps. Taking X=A
computes O_Γ(iY,Γe), including its right A-action.

This last calculation is bounded. The sequence ΓeΓ→Γ→B and
full faithfulness of i give boundedness of O_Γ(iY,Γ).
For JX boundedness follows by adjunction since eΓ is left
A-projective. To obtain I_Γ(iY,JX) tensor the calculation for
Γe over A with X, since JX=Γe⊗ᴸ_A X. The evaluation map on
both summands is precisely the indicated comparison in (1)
and usual evaluation on the A side. This also follows by taking
maps of finite support on the two resolution summands. This
proves (2).

### Moving the second summand away

Now start from a bounded complex U of B–A bimodules projective
on the right, with (1) bounded as specified. Suppose

    T_U=Uᵒ⊗ᴸ_B Y is bounded, with O_A(T_U,A) and O_A(T_U,X)
    bounded.                                                     (3)

Represent U by a bounded-above finite bimodule projective
resolution. Cut far enough to the left with the last cokernel
P in degree −s, so the remaining terms in degrees >−s are
bimodule projectives. This P is right projective because U
was right perfect. Explicitly the resolution after forgetting
the left side is homotopy equivalent to a bounded complex
of projectives, so its sufficiently far tail splits. There
is a triangle

    K → U → P[s] → ,

with K perfect as a bimodule. The boundedness conditions used
in (2) pass to P, since T_K is perfect, and K has bounded
tests by boundedness of the regular dual of Y. Consequently

    Q_P ≃ Q_U[−s],            Q_A(T_P,X) ≃ Q_A(T_U,X)[s].           (4)

Indeed (1) kills K on Q and the other comparison kills T_K
in the singularity category. The first identification respects
ordinary actions, with the usual shift signs.

By (3) the second complex in (4) has upper bound a fixed
constant minus s, because the tensor in I cannot increase
the upper bound of the regular dual. In (2), including the
[−1], it will have no effect at degrees s+3 and higher.

### The target dimensions

Suppose the ordinary-to-singular self-comparisons for each
of X,Y are isomorphisms, with graded self-Hom

    E=k·1 ⊕ k·v,                          |v|=1.

Suppose H³Q_U=k·w and the actions of the two degree-one
classes on w are a basis of H⁴Q_U, with nothing higher.
Take s large and set d=s+3. In the singularity category use

    W=iY[−d],                 V=JX.

By (2) and (4) we have a degree-zero map w′:W→V spanning
Hom(W,V). In degree one the two compositions with w′ form
a basis, and in higher degrees there are no maps from W to V.
Both diagonal groups are E, all reverse groups vanish.

The cone Z of w′ has no positive self-maps. Indeed write
[−,−]ʲ for the indicated degree-j groups. The maps

    [W,W]ʲ ⊕ [V,V]ʲ → [W,V]ʲ

by difference of composition are onto for j≥0 and injective
for j>0. In the triangle of w′ we have [V,Z]ʲ=[V,V]ʲ.
For j≥0, [W,Z]ʲ is the cokernel of [W,W]ʲ→[W,V]ʲ by
injectivity in degree j+1. Thus [V,Z]ʲ→[W,Z]ʲ is onto
for j≥0 and injective for j>0, as required. The object Z
is nonzero by [V,Z]⁰=k. Section 1 now gives ARC failure.

## 3. A point over a four-dimensional algebra

Choose q∈k of infinite multiplicative order. Use the quantum
plane

    H=k⟨x,y⟩/(x²,y²,yx+qxy),       cᵢ=y−qⁱ x,        L=H/Hc₀.

Here H has basis 1,x,y,xy and is Frobenius by the pairing
given by the coefficient of xy in a product. We use the
anti-involution ρ(x)=−q y, ρ(y)=−q⁻¹ x. It respects the
relations and fixes r=c_{−1}. On L, both x and y take the
top vector to the same socle vector.

A resolution of L has right multiplication by c_{j−1} out
of degree j>0. This follows by c_{i+1} cᵢ=0 and rank two.
Then

    End_H(L)=k[x]/x²,     Ext¹_H(L,L)=k,      Ext^{>1}_H(L,L)=0.

Indeed the first differential into L is zero and subsequent
differentials have image and kernel the socle. The right
regular dual of L is rH. In Lʳ the right action of cᵢ is
multiplication by (q^{i+1}−q⁻¹)x, nonzero for i≥0. In rH,
r cᵢ=(q^{i+1}−q⁻¹)xy. Thus

    Lʳ⊗ᴸ_H L ≃ k,                    rH⊗ᴸ_H L ≃ k.

The latter evaluates to the socle endomorphisms since
r acts nontrivially on L. Consequently Q_H(L,L) has
cohomology E by §1. In particular the first extension
survives stabilization.

## 4. The two-vertex factor

Let C=End_H(H⊕L)ᵒᵖ with vertices a,t in this order. Identify
aCa=H, aCt=L, tCa=rH, tCt=End_H(L)ᵒᵖ. Use arrows
u:t→a, v:a→t from the quotient H→L and the map sending
the generator of L to r, respectively. We have

    c₀u=0,           vρ(c₀)=0,          uv=r.

Together with the relations of H these present C. Indeed
v x u=0 by the first two relations and q²≠1. The four blocks
are spanned by H, Hu, vH and the span of e_t,vu of dimensions
at most 4,2,2,2. They map onto the indicated blocks, since vu
acts by the nonzero socle endomorphism. The formulas also
give an anti-involution extending ρ and exchanging u,v.
The algebra is split basic with Cartan matrix

    [4 2]
    [2 2].

Let S be the simple at t. We have

    0 → Ca⊗_H L → C e_t → S → 0,

by multiplication. Indeed the a-part of the first map is
the identity on L, and at t the tensor line of §3 maps onto
k·vu. The induction on the left is derived induction since
Ca on the right has rows H,rH. Thus a resolution of S uses
only Ca after its first term C e_t. We obtain

    O_C(S,S) ≃ k,                 Sʳ⊗ᴸ_C S ≃ k.

Mapping the sequence to Ca and to C e_t gives

    O_C(S,Ca)=0,               O_C(S,C e_t) ≃ k[−2].

For the first target the map rH→Hom_H(L,H) is an isomorphism
and H is injective. For the second the map in degree zero is
the identification of tCt with End_H(L) as vector spaces.
The only remaining group arises from Ext¹_H(L,L).
In particular the regular dual of S is Sʳ[−2].

Set B₀=C⊗C, N=S⊗S, p=e_t⊗e_t, and use the bimodule complex

    Π = cone(B₀p⊗pB₀ → B₀)

of multiplication, in degrees −1,0. For the test (1) on N,N,
the domain bimodule has O and I both k[−4], mapping into
O=k and I=k[−4] for the identity bimodule. The map on I is
invertible, since the regular dual is Nʳ[−4] and the inclusion
of the p-component induces an isomorphism on ordinary tensor,
with higher Tor zero. Hence

    H*O_Π = k in degrees 0,3 only,             I_Π=0.              (5)

The regular tests and (3) for Π are bounded. Indeed its terms
are the identity and a projective bimodule, and the same holds
after reversing. On N the identity contributes N itself.

## 5. A four-vertex algebra retaining exactly the circle

Here we need the scalar endomorphism ring in ordinary
degree zero as well. Use a different algebra R with vertices
a,t,s₁,s₂ and aRa=H. Introduce

    w:t→a,     ℓ:a→t,      uᵢ:t→sᵢ,      dᵢ:sᵢ→t,       i=1,2.

Use the relations

    wℓ=0,        w dᵢ=0,      uᵢ ℓ=0,     uᵢ dⱼ=0,
    d₁u₁=ℓw,                  d₂u₂=ℓ r w.

In addition to H and the other vertex idempotents the basis
consists of Hw, ℓH, ℓHw (each with the four basis choices
in H), and the four arrows involving sᵢ. Indeed one reduces
each dᵢuᵢ as displayed. Its further products with any arrow
are zero by the other relations, so this replacement introduces
no additional relation. The paths through t from a to a
are zero, giving the three free copies of H. Equivalently
these spaces multiply by the regular actions, pairing ℓH
with Hw by multiplication in H and using the displayed
products through sᵢ. This table is associative by the
annihilations just noted. It gives a split basic algebra
with anti-involution exchanging opposite arrows and using
ρ on H, since ρ(r)=r. Its Cartan matrix is

    [4 4 0 0]
    [4 5 1 1]
    [0 1 1 0]
    [0 1 0 1]

of determinant −4.

Let M have a-part L, t-part k and zero on both sᵢ. Take
w to send 1 to the cyclic generator of L, and ℓ to act by
zero. Put J₀L=Ra⊗_H L, using the ordinary tensor since Ra
is free on the right. There is a short exact sequence

    0 → Ra ⊕ R e_{s₁} ⊕ R e_{s₂} → J₀L ⊕ R e_t → M → 0.

The first column is minus the induced quotient and right
multiplication by w. The other two are right multiplication
by uᵢ into R e_t. The last map is given by the identity on the
old L and the top generator at t. On the a-row this is the
presentation by the graph of the cyclic quotient. On the
sᵢ-rows the first map is the identity in the arrow bases. On
the t-row the first column identifies ℓH with the graph
of the negative quotient over ℓHw, while the two remaining
columns give ℓw and ℓrw. Their residues in the quotient
by that graph form a basis of L by the actions of 1,r on
its generator. This verifies exactness.

The regular dual of M is bounded by one, since aR is free
on the left and H is injective. Also Mʳ⊗ᴸ_R M is bounded,
by the sequence, induction and Lʳ⊗ᴸ_H L from §3. Mapping
the presentation to M gives the fiber of

    O_H(L,L) ⊕ k → L.

The first term in degree zero evaluates isomorphically on
the generator. Thus O_R(M,M) has cohomology E, with the
first extension going isomorphically to that of L on restriction.

In the singularity category the map J₀L→M is invertible by
the same presentation, and induction by Ra is fully faithful
there by the adjunction with a(−), since Ra,aR are free
on their H sides. By §3 it follows that the ordinary-to-singular
comparison for M is an isomorphism, so I_R(M,M)=0.

Let D_t=D(e_t R) be the corresponding injective. For an
R-module Y consider the natural map

    Y → D_t ⊗ e_t Y,             y ↦ (b ↦ b y),      b∈e_t R.

Let m:M→D_t be this map on M using e_t M=k. Define the
complex of R–R bimodules Ψ as the fiber of

    R ⊕ (M⊗e_t R) → D_t⊗e_t R,

using the natural map at R minus m⊗1. All terms are projective
on the right. In (1) with the pair M,M the ordinary calculation
is the fiber of E⊕E→k at the level of cohomology. The map is
difference on scalars, since O_R(M,D_t) has just k in
degree zero. Therefore

    H*O_Ψ = k in degree zero and k² in degree one only.            (6)

The generator in degree zero projects to the two identity maps.
Precomposing with the first extension of M gives (v,v).
Applying the functor to that extension and postcomposing gives
(v,0), since evaluation at t takes extensions to split sequences
of vector spaces. These actions give a basis.

All required bounds hold for Ψ. The three ordinary left
coefficients tested from M are R,M,D_t, giving bounded
regular, self and injective tests, and the right sides are
projective. On reversing and applying to M the identity
summand gives M. The other terms are R e_t tensored with

    Mʳ⊗ᴸ_R M,                  D_tʳ⊗ᴸ_R M.

Both are bounded, the second by duality from O_R(M,R e_t).
Thus (3) holds too.

## 6. Assembly

Use

    A=B=B₀⊗R,          X=Y=N⊠M,             U=Π⊠Ψ.

This has 2·2·4=16 simple types on either side and nonsingular
Cartan matrices by the tensor formula. Use the product
involutions. All bounds in (1) and (3) follow by external
products. O_A(X,X) has cohomology E and I_A(X,X) is zero
because I_R(M,M)=0. In particular the two ordinary actions
used in §2 give the full singular diagonal groups.

By (5), I_U=0. Equations (5) and (6) give a line in degree
three of H*Q_U and exactly the two independent actions in
degree four, with nothing higher. The other terms in degrees
zero and one do not affect the cone calculation. Applying
§2 proves the first assertion. For the cellular
assertion it remains to treat characteristic two.

No projective resolution has to be tested up to a guessed
cutoff. In (4) one can take any sufficiently large s. In
particular the argument is an existence proof independent
of a small presentation of the final cellular algebra.

## 7. Characteristic two

We give the details required for the second assertion in
characteristic two. The extra hypothesis we use on an algebra
with involution is an increasing filtration of its radical
by invariant ideals with layers killed on both sides by the
radical, splitting as filtered vector spaces with involution.
That is, there are invariant vector-space complements at
every step. Require these complements to respect the fixed
vertex corners in the sense that they are direct sums of
corner subspaces. The involution may of course interchange
two corners.

Under this hypothesis the sufficient direction of the
[cellular extension argument](2027-01-01-063901-when-a-square-zero-extension-can-be-made-cellular.md)
still holds. In the classification in §2 of that note,
let hᵢ count the size-one Jordan blocks of the involution on
the diagonal corner. All other blocks have size two and are
isomorphic to exchanged pairs of vectors. This count is
additive on direct sums, and for flip on V⊗V it is dim V.
Thus (G,h) has the same addition and cell formulas, and
§§2–4 of that proof give the same construction. In the
last refinement every exchanged pair on a diagonal needs
two fixed singletons to make a cell on 2eᵢ. Each fixed
singleton alone is already a cell.

For lifting bases, the original filtration splits by
hypothesis. All the new filtered tensor squares split
equivariantly as vector spaces, by choosing bases adapted
to the module filtrations and using the same choices
on both sides. Direct sums of these splittings provide
equivariant lifts also when layers are combined. Finally
the vertex idempotents are fixed. This supplies the
Graham–Lehrer basis without averaging. The induction of
the witness in §5 of the cited proof is independent of
characteristic.

Here are filtrations for the algebras used above. List
successive complements from the smallest ideal upward.
For H use k·xy, span{x,y}, then the unit if including
the final semisimple quotient.

* For C use the span of xy, then the two lines of xu and
  its reverse, then span{x,y,vu}, then span{u,v}.
  Indeed v x u=0, xuv=xy, and multiplication of vu
  by a crossing gives r u or v r.
* For R take first ℓHw. Then take Hw and ℓH together
  filtered by the three H layers, then the span of all
  uᵢ,dᵢ, then the two radical layers of H in aRa.
  The relations of §5 put all radical products strictly
  lower.

In each list the given subspaces are invariant and the
successive partial sums are ideals. Tensor products retain
the property by taking total filtration degree, including
the semisimple quotients as the last terms of the factor
filtrations. Hence A and B have the property.

For Γ use first the ideal P⊗_A Pᵒ. Choose a right-module
decomposition

    P = ⨁ᵢ Eᵢ⊗eᵢ A

compatible with the left vertex spaces. One obtains this
by lifting a corner basis modulo P rad A. Then the ideal
as a vector space with involution is

    ⨁ᵢⱼ Eᵢ⊗ eᵢ A eⱼ ⊗ Eⱼ,

with the two outside factors interchanged and ρ in the
middle. Its bimodule action factors through B on both
sides.

Filter first by the indicated A layers in the middle.
The B-action on P is by matrices of A-maps, so these
filtration spaces are invariant subbimodules. On each
layer only the matrices modulo rad A act, namely the
action on Eᵢ=(P/P rad A)eᵢ on the left and the reversed
action on Eⱼ on the right. Refine by the total radical
filtration of these two B-modules. Taking the same
vector-space splittings on both copies and the invariant
complements in A gives the required invariant lifts in
the ideal, respecting B corners.

Next filter P⊕Pᵒ modulo this ideal, using a radical
filtration on P as a B–A bimodule and the reversed
filtration on Pᵒ. These summands are exchanged so the
lifts can be chosen in pairs. Finish with the filtrations
on A and B. This proves the extra hypothesis on Γ and
completes the characteristic-two case.
