# A split basic counterexample with a simple-fixing anti-involution

Date: 2027-01-01T06:31:44+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

Over every characteristic-zero field k there is a split basic
finite-dimensional algebra L with thirteen simples and a k-linear
anti-involution fixing each primitive vertex idempotent, together with
a nonprojective finite left module Z satisfying

    Extⁱ_L(Z,L⊕Z)=0                         for i>0.

This answers the split basic part of [ARC-Q11(2)](../QUESTIONS.md#arc-q11)
negatively. The argument imposes neither symmetry of L as a bimodule
nor a cellular basis. We use D for k-duality, composition from right to
left, and external products over k.

There are two useful changes to the
[construction from two circles](2026-12-05-205146-removing-a-cubic-from-ordinary-and-singular-self-extensions.md).
First, the algebra on one coordinate can have a duality. We arrange
for the circle to be the restriction of an exceptional module of
projective dimension one. The two opposite arrows added to the circle
have a nonzero return path. One more vertex puts that path in the
image of a projective submodule. Second, a bound of two on regular
Ext before removing the cubic suffices here. A right module generated
at a vertex missing from the mark gives the last surjection needed
for the second syzygy. There is no requirement on negative singular
self-maps.

## 1. A circle and its two duals

Let H be the algebra on two vertices 0,1 with arrows x,y in
each direction, subject at each starting vertex to

    x²=0,     yx=−xy,       y²=xy.

We use the sums of the two arrows as x,y and insert the vertex
idempotents implicitly. In each column H eᵢ the paths 1,x,y,xy
starting there give a basis. All cubic paths vanish and the degree-two
relations have exactly the indicated rank. Path reversal fixing the
vertices and sending x to −x, y to y defines an anti-involution ρ.
The point V has one-dimensional spaces at both vertices, with only
x from 0 to 1 acting nontrivially, as identity.

Set cᵣ=y−rx. A minimal projective resolution of V has term
H e_{i mod 2} in degree i≥0, and differential given by right
multiplication by c_{i−1} out of degree i>0. Indeed
c_{r+1}cᵣ=0 and every differential has rank two. Applying Hom into V
gives a scalar in each degree, with the only nonzero differentials
starting in even degrees i≥2, where the scalar is −i. Thus

    E=Ext*_H(V,V)=k·1 ⊕ k·v,          |v|=1.

The derivation δ(y)=x, δ(x)=δ(eᵢ)=0 preserves the relations. Its
action gives v, as seen either on the first differential or by
varying the one nonzero x-arrow's companion y from zero to a
first-order scalar. Such a variation cannot be a change of basis.

Write Vʳ for V made into a right module by ρ, with the same
underlying vector space. Then

    Vʳ ⊗ᴸ_H V ≃ k,          RHom_H(V,H) ∈ D^{≤0}.

Indeed the tensor complex has scalar terms, with its nonzero
differentials exactly those out of positive even degrees, where
they are nonzero up to sign by the coefficients 2j−1. For the
regular target the dual resolution has rank two in each
differential by the same path basis. Transposition on the tensor
line Vʳ⊗_H V is the identity, since the tensor of the two top
generators spans it.

## 2. Putting an exceptional module above the circle

Take the five-dimensional algebra J on t,s with arrows
u:t→s, d:s→t, relation ud=0 and n=du. Reversal interchanges u,d.
Let K be the one-dimensional simple at t. Define

    C = [ H       V⊗DK ]
        [ K⊗Vʳ    J    ].

Use the bimodule structures displayed. The product returning to H
is zero. The one returning to J uses Vʳ⊗_H V≅k and sends the
resulting scalar multiple of the matrix unit on K to that multiple
of n. These products are balanced, with n annihilating both
off-diagonal blocks. This proves associativity. Reversing the
diagonal blocks and interchanging the off-diagonal ones by the
identity on V and the standard basis on K gives a simple-fixing
anti-involution. Here we use the symmetry of the tensor line.
The old radicals and both crossings generate a nilpotent ideal
with quotient k⁴.

Let a be the unit of H in C, and b=1−a. Multiplication gives

    Ca ⊗ᴸ_H aC ≃ CaC.

Only the b,b block needs checking, and it is exactly the tensor
line calculation of §1. Define W by the exact sequence

    0 → C e_s → C e_t → W → 0,

where the map is right multiplication by u. It sends a basis to
u,n. Then aW=V, e_t W=k, e_s W=0. Hence W is exceptional, meaning
that its graded self-Ext consists just of k in degree zero.
Moreover RHom_C(W,C) is supported in degrees 0,1, and its a-part
RHom_C(W,Ca) in degree zero, by e_s C a=0.

## 3. Joining two coordinates

In A=C⊗C take e=1−b⊗b, B=eAe and M=e(W⊗W).
Put f=a⊗1, g=1⊗a, o=a⊗a. Multiplication on the three corners
and inclusion with signs give the triangle of B-bimodules

    Bo ⊗ᴸ_{oBo} oB → (Bf ⊗ᴸ_{fBf} fB) ⊕ (Bg ⊗ᴸ_{gBg} gB) → B → .

Indeed the first term represents the intersection of the two
ideals in the middle, by taking the e-corner of the corresponding
external products of CaC and C. Their sum contains e. This is the
punctured square argument,
§1.

Tensor with M and take derived Hom into M. By adjunction the
two charts f,g give E⊗k and k⊗E, mapping by the difference of
inclusions into E⊗E at o. The kernel and the shifted cokernel give

    Ext*_B(M,M) = k·1 ⊕ k·c,            |c|=3.

The class c is the action of η=Δ(δ⊠δ) in HH³(B,B), where Δ is the
boundary from HH²(oBo,oBo) obtained by applying derived bimodule
Hom into B to the same triangle. Indeed applying the coefficient
map from B into Endₖ(M) gives precisely the preceding calculation,
taking δ⊠δ to v⊗v on the intersection.

For the regular target, write R=RHom_H(V,aC), S=RHom_C(W,C).
Both have upper bound one and both have upper bound zero after
right multiplication by a. For R use aC=H⊕(V⊗DK) on the left.
The f,g terms for the target B are

    (R⊗S)e,          (S⊗R)e,

and the o term is (R⊗R)e by the same adjunction. Every summand left
by e has at least one a-coordinate, so all three terms have upper
bound one. The fiber therefore satisfies

    RHom_B(M,B) ∈ D^{≤2}.                                  (1)

The tensor reversal on B fixes every vertex.

## 4. Reversal on the ordinary algebra removing the cubic

In fact take any split basic algebra B with a k-linear anti-involution
ρ fixing the vertices and any nonzero M with the displayed self-Ext
and (1), with c in the characteristic image. On normalized Hochschild
cochains use the cochain involution

    (ιⱼh)(z₁,…,zⱼ) =
       (−1)^{j(j+1)/2} ρ(h(ρ(zⱼ),…,ρ(z₁))).

The sign makes this commute with the Hochschild differential by
reversing the terms of the differential. Decompose η into its
two eigenparts. At least one still acts nontrivially on M, so
replace η by such an eigenpart of eigenvalue σ=±1, rescaling c.
This argument needs no self-duality of M.

Let F=B⊕D(Bʳ), where Bʳ is the left regular module made right
via ρ. Equip F with the nondegenerate bilinear form

    ⟨(x,φ),(y,ψ)⟩ = ψ(x) + s φ(y),             s=−σ.

For the representation r:B→I=Endₖ(F), the adjoint * then sends
r(z) to r(ρ(z)). In particular J′=I/r(B) is an involutive
B-bimodule for *. The image of η in HH³(B,I) is zero. Indeed
this group identifies with Ext³_B(F,F) and the action is
diagonal on the indicated two summands. One is projective
and the other injective.

In the coefficient sequence B→I→J′ choose a normalized
two-cocycle α with connecting class η. By averaging we may take
ι₂α=σα using * on the output. In particular

    α(ρ(y),ρ(x)) = s α(x,y)*.

Thus ρ on B and s* on J′ together reverse the square-zero
extension B′=B⊕_α J′ with multiplication defect α. Form

    L = [ B′   F  ]
        [ DF   k  ].

The off-diagonal actions use B. The product returning to B′ is
the rank-one map F⊗DF→I projected to J′. The opposite product
is zero. Associativity follows from the cocycle identity and
the zero actions of J′. Complete the reversal to an involution
by exchanging x∈F with xᵇ=⟨x,−⟩∈DF. The mixed products respect
it since

    (x yᵇ)* = s y xᵇ.

The old quotient and the new vertex q give L/rad L=(B/rad B)×k.
Indeed the ideal of crossings and J′ has cube zero and quotient
B×k. The involution induces identity on this split quotient.

If desired choose the old vertex idempotents literally fixed.
For an idempotent of the quotient fixed by reversal lift it to
a fixed element by averaging, then apply the polynomial
3X²−2X³ repeatedly to square the error of idempotency. Continue
in the complementary fixed corner. This gives orthogonal
primitive lifts and may keep q from the start.

## 5. What survives the last extension

We detail the transfer for these hypotheses, with M inflated
along L→B. Use the
[one-vertex construction](2026-12-05-205146-removing-a-cubic-from-ordinary-and-singular-self-extensions.md)
and its
[regular-target calculation](2026-12-05-155435-removing-a-cubic-hochschild-class-and-a-512-dimensional-arc-algebra.md).
Neither the singular comparison hypothesis in the former nor
any equivariance in the latter will be used.

In the derived quotient Γ by q there is a localization triangle

    Lq⊗ₖqL → L → Γ → .                                       (2)

The two-term model places the first term in degree −1 with
multiplication differential and square-zero products of negative
terms. Associativity in L ensures the Leibniz identity. The
q-row and q-column are contractible. Tensoring (2) over L with
Γ shows that restriction from Γ is fully faithful. A B-module
inflates through Γ and its restriction agrees with the stated
L-module.

On the old corner the model is I→B′ by projection to J′, so

    H*Γ = B⊕Bε,             |ε|=−1,         ε²=0,

where the cycle for ε is the identity in I. The ternary operation
on three degree-zero inputs represents η times ε up to sign.
Indeed use the given linear section of B and lift its product
defect α to I. The difference of the two homotopies on triple
products is the Hochschild coboundary of this lift. It lies in
r(B) and computes exactly the connecting class. All further
higher operations vanish by degree, as do ternary operations
using any ε input.

For inflated B-modules M,N the bar calculation starting with
the graded algebra gives Ext*_B(M,N)⊗k[z] with |z|=2. Indeed
the exterior generator contributes one class for each number
of visits to ε. The next differential on z in the self-map
calculation is the value c of η up to sign, by inserting the
ternary operation into the one-ε cochain. Equivalently this
cochain on the graded algebra is the derivation ε↦1,
B↦0 acting on the module. On three B-inputs the correction
is the operation just computed. The filtration by ε visits
has only finitely many possibilities in each total degree,
and the multiplicative differential therefore sends zʲ to
±j c z^{j−1} with a common sign. Thus

    RHom_L(M,M) ≃ k.

On the other hand N=DB is injective over B and the initial
graded terms for this target occur only in even degrees.
No differential can connect them and Hom_B(M,DB)≠0.
Consequently Ext^{2j}_L(M,DB)≠0 for every j, and M has
infinite projective dimension.

For regular coefficients, the corresponding bar computation
of RHom_Γ(B,Γ) starts with just Bε. In fact the source B is
free on its B-coordinate and the exterior factor in the target
is Frobenius with ε-annihilator Bε. Hence this complex as a
left B-module is B[1]. By adjunction

    RHom_L(M,Γ) ≃ RHom_Γ(M,Γ) ≃ RHom_B(M,B)[1] ∈ D^{≤1}.        (3)

Also RHom_L(Γ,Lq) has terms Lq→D(qL) in degrees 0 and 1
by (2). The q-components cancel, leaving F in each degree
because the product into q is zero. Multiplication by ε on
these cohomology groups takes degree one isomorphically to
degree zero. Indeed precomposing by right multiplication by
the identity tensor ∑ fᵢ⊗φᵢ in F⊗DF sends λ∈DDF to
∑ fᵢ λ(φᵢ). Thus the exterior factor again acts freely. Taking
RHom_Γ(B,−) gives F in degree zero alone by the same argument.
These graded bar computations converge by connectivity and the
bounded coefficient degrees. It follows that

    RHom_L(M,Lq) ≃ RHom_B(M,F) ∈ D^{≤2}.                      (4)

Here (1) and injectivity of the second summand of F suffice.
Apply RHom_L(M,−) to (2). Equations (3) and (4) give
Ext^{>2}_L(M,L)=0 and a surjection of right modules

    Ext²_L(M,Lq) ⊗ₖ qL → Ext²_L(M,L).

In particular

    Ext²_L(M,L) ⊗_L M = 0                                    (5)

because qM=0.

## 6. The second syzygy

Let P₁→P₀→M be a projective presentation and Z=Ω² M.
The infinite projective dimension shows that Z is nonprojective,
and dimension shift gives Ext^{>0}_L(Z,L)=0. For j≥1,
Extʲ_L(Z,Z)=Ext^{j+2}_L(M,Z) is a quotient of
Ext^{j+1}_L(M,ΩM). For j≥2 this last group is zero by the
regular and self-Ext bounds. At j=1 the precise quotient is

    coker(Ext²_L(M,P₁) → Ext²_L(M,ΩM)).

Positive self-Ext vanishing identifies the second term with
Ext²_L(M,P₀). On projectives the functor Ext²_L(M,−)
is tensor with Ext²_L(M,L), so the cokernel vanishes by (5).
This proves the assertion.

In the example dim C=17 and dim B=17²−2·7²+5²=216, by
removing the b⊗b rows and columns. There are 4²−2²=12
old vertices. The mark M has dimension 3²−1=8 and
dim L=(2·216+1)²=187489. The anti-involution on L fixes
thirteen simple types, all with one-dimensional simples.
The form of sign s used in §4 was on the auxiliary
representation F. The new simple block in L is just k.
