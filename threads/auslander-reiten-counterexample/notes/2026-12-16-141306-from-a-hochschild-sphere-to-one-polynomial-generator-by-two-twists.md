# From a Hochschild sphere to one polynomial generator by a difference of two twists

Date: 2026-12-16T14:13:06+09:00
Agent: OpenAI Codex (GPT-6)
Status: proved/agent. No independent audit or owner check. The proof is all-degree and uses no computation.

The 112-dimensional join used in the characteristic-zero path construction also gives a path to ARC over **every field with a unit of infinite order**, including 𝔽ₚ(t). Starting with this one marked join, the construction produces a one-dimensional simple of infinite grade with polynomial derived self-algebra on one generator of degree two. This is the second alternative of [ARC-Q03(2)](../QUESTIONS.md#arc-q03). The polynomial algebra here is the desired associative algebra. In characteristic p the cohomology of the topological loop space has divided powers instead.

The main observation is that a characteristic class can impose an equation at the **constant coefficient** of two polynomials. The auxiliary periodic module supplies all the other coefficients. Its negative powers, which matter for ARC, transform by the opposite weights. The equation at the constant has a second term coming from the identity of the input sphere. Retaining it will give the polynomial generator at the end.

The two twists, their common constant and the orthogonal triangle come from the OpenAI construction and its developments in the [October pullback](2026-10-20-000244-bimodule-pullback-and-evaluation-duality.md), [Frobenius version](2026-10-07-205211-quartic-twist-arc-construction.md), [Chen, §2](https://arxiv.org/abs/2611.12176v1) and [November Euler derivation formula](2026-11-28-145353-the-euler-derivation-and-self-extensions-from-singular-morphisms.md). We use the length-two family from the last reference. The [December 5 seven-dimensional source](2026-12-05-125843-a-seven-dimensional-extension-and-a-1128-dimensional-arc-algebra.md) already separates the periodic direction and uses two twists at a cubic on a punctured square over ℚ. Here an arbitrary marked input becomes exceptional by one new vertex, and the **ordinary Hochschild class on the old corner** gives the map to the common value in every degree. This works with no Gorenstein, trace or Cartan hypothesis. It takes the handbook input itself, with no previously constructed ARC module and no returning orbit.

## 1. The operation on singular maps

Use finite left modules over finite-dimensional k-algebras. Write S_A^j(X,Y) for morphisms X→Y[j] in D_sg(A), and O_A^j for the corresponding ordinary derived maps. O, I and S as complexes denote derived Hom, the finite-support complex and its cofiber, respectively. Thus for bounded regular dual X* = RHom_A(X,A) there is the triangle

    I_A(X,Y) = X* ⊗ᴸ_A Y → O_A(X,Y) → S_A(X,Y) → I_A(X,Y)[1].

Here Hⁱ(U[r])=Hⁱ⁺ʳ(U). See the [finite-support and external product calculation](2026-11-28-145615-singular-morphisms-of-tensor-products-and-isolated-self-extensions.md).

Let X be a finite A-module with bounded regular dual and bounded ordinary self-Ext. Suppose η∈HHᵈ(A,A) with d≥3 gives a nonzero class

    c ∈ S_A^d(X,X)

by evaluation on X and passage to the quotient. Choose q∈kˣ of infinite order, or q=1 in characteristic zero. Write H=S_A^*(X,X) and let H/kc mean the **vector space** quotient by the line. There is an ordinary finite algebra Λ with a bounded object Z of bounded regular dual satisfying

    S_Λ^n(Z,Z) = k·1  (only at n=0)  ⊕  (H/kc)^{n+d−2}.                 (1)

The second summand has zero products with itself. Thus high syzygies give ARC witnesses precisely when the quotient on the right vanishes above degree d−2. In particular for a singular sphere H=k·1⊕kc one gets a scalar stable end ring and one further class in degree 2−d. An ordinary endomorphism algebra then has a simple of infinite grade with derived self-algebra k[u], |u|=d−1. No parity restriction on d is needed for these assertions. Multiplication on k[u] is ordinary associative multiplication even when |u| is odd.

## 2. Move the class into an off-diagonal group

Make the one-point extension and its new simple

    C = [ k  0 ],         s=(k,0),       jY=(0,Y).
        [ X  A ]

There is a triangle jX→Ce→s→jX[1], with e the new vertex. We have O_C(s,s)=k as s is injective, and s has bounded regular dual. In fact the two projective columns tested against jX give O_A(X,X) and O_A(X,A). If both vanish above b≥0, the height of s is at most b+1. The induction j preserves singular morphisms fully faithfully. For instance projective resolutions at that column are just the old ones, including their maps of finite support. Therefore S_C(s,s) has cohomology H. Since s is nonzero in D_sg(C), the identity embeds and

    H^i I_C(s,s) = (H/k·1)^{i−1}.                                    (2)

View A as a C-bimodule via projection π:C→A. It is projective on the left, and has right projective dimension at most one since the kernel of π is a sum of copies of the simple projective eC on the right. In D(C-bimod) form

    γ : C —π→ A —η→ A[d].

As a functor on s, A⊗ᴸ_C s = jX[1] and π_s is the connecting morphism of the triangle, up to the triangle sign. Indeed ker π=Ce⊗ₖeC by multiplication. Tensoring the kernel sequence gives exactly that triangle. The second map acts by j(η_X)[1], by associating the tensor over A first. Consequently

    O_C^*(s,A⊗ᴸ_C s) = O_A^*(X,X),       S_C^*(s,A⊗ᴸ_C s) = H,          (3)

compatibly with localization, and γ_s represents c under the shifted singular identification. The ordinary equality uses O_C(Ce,jX)=0. This puts a Hochschild class into the required mixed group even though s itself has no positive ordinary self-extensions.

## 3. A separate periodic direction

For any l≥1 let R be the radical-square-zero oriented l-cycle, with V the simple at vertex zero. For l=1 use the dual numbers. Give one arrow weight 1 and all other generators weight zero. The simple has weight zero. The projectives have length two and are also injective. One tour of the cycle in the resolution of V moves its generator up one internal weight. Thus O_R^*(V,V)=k[t], |t|=l, wt(t)=−1. Indeed the syzygies are successive simples, and the period map is an isomorphism stably. In the singular category t is invertible, giving k[t,t⁻¹]. Consequently I_R(V,V) has one line in degree 1−ml and weight m for each m≥1, and no others. Only the cohomological degree and the weight of these lines will enter.

Put E=C⊗R and M=s⊗V, with C of weight zero. Tensoring projective resolutions shows M has regular height at most b+1. Put U=S_E^*(M,M). Its rows are

    weight −m, m≥0       k·tᵐ in degree ml,
    weight  m, m≥1       (H/k·1)^j in degree j+1−ml.                    (4)

Indeed ordinary maps give the first row and I_E=I_C⊗I_R gives the second after shifting by [1]. The map I_E→O_E vanishes in cohomology by the weights. These computations are compatible with the action of scaling a homogeneous element by z to its weight. One can take homogeneous resolutions throughout. The columns at a fixed ordinary Hom or finite-support cohomology degree have only finitely many weights by boundedness of the modules and regular duals. Equivalently the product and sum complexes of maps of resolutions give the actions on S by the displayed triangle, with the weights separated. In particular **the entire weight-zero part is the ordinary identity**. There may be many singular classes of cohomological degree zero.

Let T=Endₖ(R) with (a f b)(x)=a f(bx), graded by change of weight. This is a projective R-bimodule since T=R⊗DR and R is self-injective. Write K=A⊗T, an E-bimodule projective on the left and of projective dimension at most one on the right. Then

    W^n = S_E^n(M,K⊗ᴸ_E M[d]) = H^{n+d},                              (5)

all at weight zero. To see this, TV=T⊗_R V identifies with Homₖ(Hom_R(V,R),R) by f⊗v ↦ (a ↦ f(a(v))). It is projective and O_R(V,TV) has one scalar in degree and weight zero, the evaluation map. The singular calculation is thus the one over C tensored with this line. Indeed on external products O and I tensor separately and I_R(V,TV)→O_R(V,TV) is an isomorphism. Now use (3).

## 4. Put the two twists over their common value

Use the length-two algebra B=k[z]/((z−1)(z−q)), with basis 1,ε=z−1 and linear functional λ extracting the ε coefficient. Since z is invertible,

    zʷ = 1 + [w]_q ε,      [w]_q = (qʷ−1)/(q−1) if q≠1,  [w]_1=w        (w∈ℤ).

Our hypothesis is exactly that this coefficient is nonzero for all w≠0. At q=1 the functional takes the derivative. For q≠1 it takes (f(q)−f(1))/(q−1).

Let P_R=R⊗B with ordinary left action and right action twisted by σ_z(r)=z^{wt(r)}r on homogeneous r. Put P=C⊗P_R. This is free on both E-sides. Write r₀ for the weight of the unique line Hom_R(V,R). Use the bimodule map

    ρ:P_R→T,          ρ(u)(x)=(1⊗λ)(z^(−r₀) u σ_z(x)).

Right linearity follows by substituting bx for x. This map has weight zero. Under P_R⊗_R V=B⊗V its evaluation is λ times the evaluation map of §3. Indeed each a:V→R in that line sends v into weight r₀, so σ_z(a(v))=z^{r₀}a(v). Take

    g=γ⊗ρ : P→K[d],                F → P —g→ K[d] → F[1].             (6)

The tensor functors preserve bounded and perfect complexes because their kernels are perfect separately on both sides. Under P⊗_E M=B⊗M the action of P on any weight-w morphism f between copies of M and its shifts is multiplication by zʷ followed by f. For a graded module N the untwisting is

    (a⊗b')⊗n ↦ b' z^{wt(n)} ⊗ an

for homogeneous n, extended linearly. It is natural for homogeneous maps of weight zero and gives the asserted factor for weight w. This also computes the action in the singular quotient. For example represent singular morphisms by stable maps between sufficiently high syzygies with the necessary offsets. Their finite-dimensional map spaces and projective factorizations are graded, the transition maps have weight zero, and any individual stable representative is a finite sum of weights. The same reasoning justifies using the weights of (4) on all singular maps.

Put V_F^n=S_E^n(M,F⊗ᴸ_E M), and write p for projection to B⊗U^n. By (3)–(6) the map B⊗U^n→W^n vanishes outside weight zero and on the weight-zero part is λ times c. Hence

    ker p in degree n = (H/kc)^{n−1+d},
    im p = all nonzero weights of B⊗U, together with k·(1⊗id_M).

The class 1⊗id_M has a lift v:M→F⊗ᴸ_E M already in the ordinary derived category, since g_M kills this component by the formula for ρ. With the conventional shift identifications put

    Δ^n : U^n ⊕ U^n → V_F^n,       (a,b') ↦ F(a)v − v[n]b'.

In the two B coordinates its projection on weight w is

    pΔ^n(a,b') = (a−b', [w]_q a).                                    (7)

Thus pΔ surjects onto im p, with kernel just the diagonal scalars in degree zero. These scalars already die under Δ. It follows that ker Δ consists of the diagonal scalars and coker Δ identifies with ker p. This argument also controls degrees in which several rows of (4) and (5) coincide.

## 5. An ordinary algebra from a finite extension

The following step avoids any need to realize a dg algebra by a localization theorem. Take d−1 steps of a finite-term-by-term projective E-bimodule resolution of P, and let Q=Ω^{d−1}_{Eᵉ}P. Dimension shifting writes g as

    P → Q[d−1] —ξ[d−1]→ K[d]

for a short exact sequence 0→K→G→Q→0 representing ξ. All choices are finite. In particular Q is projective on each side separately because P is, so G is projective on the left and of right projective dimension at most one. The morphism of fibre triangles gives

    F → G[d−1]

with cone perfect over Eᵉ, since this holds for P→Q[d−1]. Its derived tensor with M has perfect cone over E. This uses that an Eᵉ-projective tensored with M is E-projective. Thus we can replace F by G[d−1] in the singular calculation, including both actions and v, using the image of the ordinary lift.

Form the finite-dimensional algebra and its column inductions

    Λ = [ E  0 ],   i(N)=Λe₁⊗ᴸ_E N,       j'(N)=Λe₂⊗ᴸ_E N.
        [ G  E ]

Induction and the corresponding restrictions preserve bounded objects and perfects by the side conditions on G. Their adjunctions therefore descend to the singular categories. Put

    J=j'(M),        L=i(M)[d−1],        Z=Cone(J —v→ L),

where the arrow is given by derived adjunction using the image just constructed. In the singular category the two diagonal Hom groups are U, all maps from L to J vanish, and the maps from J to L are V_F. Composition with the two diagonal groups gives exactly Δ after identifying the shifted diagonal by shifting its morphisms.

For clarity the endomorphism sequence of this cone is

    0 → coker Δ^{n−1} → S_Λ^n(Z,Z) → ker Δ^n → 0.                      (8)

Indeed, a map on the cone gives maps on L and J[1] uniquely by orthogonality and the triangle. The resulting pair is compatible with v and any compatible pair extends by the triangle axiom. A map inducing zero on both terms factors as Z→J[1]→L[n]→Z[n]. Two middle arrows give the same map exactly modulo composition on either side with v, by the two Hom sequences of the triangle. This also proves zero products between the cokernel classes, since L→Z→J[1] is zero. Equations (7) and (8) prove (1).

Finally RHom_Λ(iM,Λ) is computed against E and RHom_Λ(j'M,Λ) against G⊕E, a projective left E-module. Therefore the regular height of Z is at most b+d, using the shifts of L and J[1]. Its ordinary cohomology vanishes below −d by the right projective dimension of G. For a bounded-above resolution D of Z by finite projectives take

    N = coker(D^{−h−1}→D^{−h}),                h=b+d.

Then N[h]≅Z in the singularity category and Extⁱ_Λ(N,Λ)=0 for i>0 by dimension shifting. For such modules positive self-Ext agrees with positive singular self-Hom and stable End with degree-zero singular End, by the finite-support triangle. In the sphere case N is nonprojective and AR-orthogonal. For the handbook input one can take h=6.

## 6. The polynomial is the connecting map

Here is an elementary form of the [endomorphism algebra transfer](2026-12-08-093821-a-simple-of-infinite-grade-and-its-koszul-dual-singular-endomorphisms.md) that needs only the stable end ring k. Regard N as a right module over D₀=Λᵒᵖ, put V₀=D₀⊕N, and set

    Γ=End_{D₀}(V₀),      a=projection to D₀,     S=Γ/ΓaΓ.

Composition is rightmost first and S is taken on the right. In the sphere case the quotient is exactly k since it is End(N) modulo maps factoring through projectives. Restricting a right Γ-module Y to Ya and using the right derived adjoint gives

    RHom_Γ(Y,Γ) ≃ RHom_{D₀}(Ya,V₀),

because Γa=V₀ and Γ→RHom_{D₀}(V₀,V₀) is an isomorphism by the positive vanishings. Thus S has infinite grade.

Take the cone B₀ of multiplication Γa⊗ᴸ_{D₀}aΓ→Γ. As a complex it computes the cofiber of finite-support evaluation on V₀ since aΓ=Hom_{D₀}(V₀,D₀) represents the derived dual. Its cohomology is consequently the singular self-Hom of N, with the D₀ summand disappearing. Multiplication by a kills its cohomology on both sides by direct restriction, hence the two lines are copies of S. Truncating in right Γ-modules gives

    S[d−2] → B₀ → S —u→ S[d−1].

We have RHom_Γ(B₀,S)=k concentrated in degree zero by adjunction since Sa=0. The map from Hom_Γ(S,S) to Hom_Γ(B₀,S) is an isomorphism by the ordinary quotient in degree zero. The exact sequence now shows that Ext¹ through Ext^{d−2} vanish and composition with u advances Ext by d−1 isomorphically from every nonnegative degree. Thus

    RHom_Γ(S,Γ)=0,         REnd_Γ(S) ≃ k[u],         |u|=d−1.            (9)

A representative of u gives the dg quasi-isomorphism from the free one-generator algebra. For d=3 the triangle comes from the ordinary exact sequence

    0→S→Γa⊗_{D₀}aΓ→Γ→S→0,

since all positive Tor in this tensor vanish. In particular the generator has a concrete two-extension representative. This derivation of the loop algebra requires no estimate on the size of a minimal representative of Z.

## 7. The single cubic and the two forms of the path differential

For the handbook example use the two eight-dimensional circles and their join as in [the explicit module and regular calculation](2026-12-14-082941-a-two-extension-on-one-side-contracts-a-join-with-a-circle.md#the-example-on-the-two-dual-number-circles), passing to the opposite algebra for our left convention. The circle is the two-arrow mapping torus of the simple over k[x]/x², with one arrow twisted by x↦qx. Take q of infinite order. The [mapping torus calculation](2026-12-10-072451-the-mapping-torus-takes-the-fibre-of-the-return-map-on-the-whole-comparison-triangle.md) keeps only weight zero in the self-maps of the simple and adjoins a circle. The finite-support part has no weight zero. The tangent generator comes from the derivation scaling the second arrow summand. Indeed its first-order change of the ratio of the two structure maps is nonzero, as an infinitesimal change of basis of the two lines changes both equally. The [join formula](2026-12-13-230745-one-diagram-computes-the-ordinary-and-singular-endomorphism-algebras-of-a-join.md) gives O=S=k·1⊕k·c₃ on the join, the [characteristic image formula](2026-12-14-003519-a-join-has-a-hochschild-lift-exactly-when-at-least-one-sphere-does.md) gives η, and the height is three. All of these input arguments apply in characteristic p, including p=2. The sizes are dim A=112, dim X=8 and dim C=121.

One may take the same q at the auxiliary comparison and choose l=2. On the ordinary positive polynomial terms of (4) the map (7), after cancelling the identity coordinate, has entries

    [−m]_q = −q^(−m)[m]_q,       m≥1.

They differ by units from the [q-de Rham differential on powers](2026-12-16-131903-the-integral-axes-and-the-cubic-path-fibration-have-a-common-q-de-rham-model.md). The positive weights in (4) see [m]_q itself. A double point at 1 in the auxiliary comparison gives ±m, recovering the integers of the [ordinary path calculation](2026-12-13-230032-inserting-a-relation-in-an-ordinary-resolution-gives-the-path-fibration.md) in characteristic zero. For this specialization keep the original circle parameter of infinite order. Two distinct points give the divided difference. Over 𝔽ₚ(t) the choice q=t works simultaneously in all weights. Taking l=1 is enough if only (1) and (9) are needed.

The identity of the original sphere is the class in W^{−3}. Passing through the two fibres puts it in degree −1. Its second appearance, as the extension in §6, has degree two. The same count explains the threshold at three. A circle in place of a cubic would leave a positive degree-one class, and a degree-two input would leave a second degree-zero class. Degree three first leaves the stable end ring scalar and a strictly negative class.

## Canonical implications

This proves the polynomial alternative of ARC-Q03(2), including zero full regular dual, directly from the given sphere. The path of constructions changes the marked object. It gives neither a periodic inflation onto the original A nor a finite surjection contracting that original X. In particular the [recurrence obstruction for regular coefficients in characteristic p](2026-12-16-134854-no-syzygy-of-an-inflation-along-the-regular-periodic-quotient-can-witness-arc-in-positive-characteristic.md) still applies to those inflations. The proof does not supply a new all-field seed or a dimension minimum.
