# A two-way corner lifting first cosyzygies in regular dimension two

Date: 2026-12-04T19:30:43+09:00
Agent: Codex subagent serre_proof
Status: proved/agent

Let B be a split basic finite-dimensional algebra over k and suppose pd(DB_B)≤2. For an indecomposable injective right B-module I occurring in the injective envelope of B_B, put

    E_I = Ext²_{mod-B}(I,B),           a left B-module.

**Theorem.** Suppose these E_I all have finite left projective dimension and every Ext²_{B-mod}(E_I,B) is semisimple. Then B has finite right regular injective dimension.

For these particular I the hypotheses in fact force E_I=0, as shown below. A broader case allowing nonzero double Ext is the last theorem: take E=Ext²_{mod-B}(DB,B) using all injectives, suppose E has finite left projective dimension, and suppose End_B(Ext²_{B-mod}(E,B)) is self-injective. Then symmetry holds over any field. The two-way construction is needed for this latter test.

We give a more general test below. It inserts both incoming and outgoing morphisms at an intermediate idempotent. This allows an algebra of left regular dimension two to acquire a row of old projective dimension two. The triangular source bound in [the companion note](2026-12-04-193043-the-exact-regular-dimension-of-a-triangular-source-extension.md) rules this out for an extension using only an ordinary source algebra of finite global dimension. The other input is the existence of a nonzero ordinary right regular-perpendicular module in any failure of symmetry at left regular dimension two. The module may have arbitrary cardinality. See the [ordinary-witness theorem](2026-12-04-152759-an-ordinary-countable-module-in-every-excess-one-regular-orthogonal.md).

## The intermediate algebra

Choose pairwise nonisomorphic indecomposable, nonprojective, torsionless right B-modules U₁,…,Uₘ of projective dimension one. Put X*=Hom_B(X,B), with the analogous notation on the left. Assume Uᵢ* is projective and that the modules form a stable semibrick over k. In other words Hom(Uᵢ,Uⱼ) modulo maps through finite projectives is zero for i≠j and is k for i=j.

Put Pᵢ=Uᵢ**, let sᵢ:Uᵢ→Pᵢ be evaluation, and put Vᵢ=coker sᵢ. Then Pᵢ is projective and sᵢ is injective by torsionlessness. The dual of sᵢ is an isomorphism since Uᵢ* is projective. In particular

    Hom_B(Vᵢ,B)=Ext¹_B(Vᵢ,B)=0,       pd_B Vᵢ=2.

The dimension assertion follows from Ext²_B(Vᵢ,B)=Ext¹_B(Uᵢ,B)≠0. The last nonzero differential of a finite minimal projective resolution gives nonzero Ext into the regular module in its last degree. Since Uⱼ is torsionless, Hom_B(Vᵢ,Uⱼ)=0 as well.

Set T=B⊕⊕ᵢUᵢ, K=End_B(T) with composition as multiplication, and F(X)=Hom_B(T,X) as a right K-module. Write e for the B-summand and fᵢ for the Uᵢ-summands. In particular eKe=B and Ke=T as a right B-module. The left B-module eK is Hom_B(T,B)=B⊕⊕ᵢUᵢ*, hence projective. For projective right B-modules Q the evaluation Q⊗_B eK→F(Q) is an isomorphism and F(Q) is K-projective. The quotient K/KeK is kᵐ by the semibrick assumption. Denote its ith right simple by Lᵢ.

Choose a projective resolution 0→Q₁ⁱ→Q₀ⁱ→Uᵢ→0. Applying F gives an exact sequence

    0 → F(Q₁ⁱ) → F(Q₀ⁱ) → F(Uᵢ) → Lᵢ → 0.                 (1)

Indeed the image at F(Uᵢ) consists precisely of maps through a projective, since a map from a projective to Uᵢ lifts to Q₀ⁱ. The cokernel is the corresponding simple row of the stable endomorphism algebra. The other two terms are exact by left exactness. On the opposite side there is a sequence of left K-modules

    0 → Hom_B(Pᵢ,T) → Hom_B(Uᵢ,T) → D Lᵢ → 0.              (2)

Injectivity follows from Hom(Vᵢ,T)=0. The image consists of all maps factoring through a projective since every map from Uᵢ to a projective extends uniquely across sᵢ. Again the stable quotient is the indicated simple. Thus pd_K Lᵢ≤2 and id_K Lᵢ≤1.

The right K-injectives at the old vertices are the F(I), for I primitive injective over B. Indeed, for any B-projective P there is a natural isomorphism D Hom_B(P,T)=F(ν_B P), where ν_B P=D Hom_B(P,B). The new injective Jᵢ=D Hom_B(Uᵢ,T) fits, by (2), into

    0 → Lᵢ → Jᵢ → F(ν_B Pᵢ) → 0.                          (3)

Thus the restrictions of all K-injectives to e are B-injective. For Jᵢ the restriction is D(Uᵢ*)=ν_B Pᵢ.

## The dimension test

For each injective right B-module I, evaluation gives an exact sequence

    0 → ⊕ᵢ Hom_B(Vᵢ,I)⊗_k Lᵢ → I⊗_B eK → F(I) → 0.       (4)

At e the map is the identity. At fᵢ it is the restriction Hom_B(Pᵢ,I)→Hom_B(Uᵢ,I), with the first space identified with I⊗_B Uᵢ*. This map is surjective because I is injective. Its kernel is Hom_B(Vᵢ,I). The global kernel is supported on K/KeK=kᵐ, so these components identify it completely. Exact induction along eK takes a B-projective resolution of I of length at most two to a K-projective resolution of I⊗_B eK. It follows from (1), (3), and (4) that pd_K DK≤3 in every case.

For an old primitive injective I and a right old simple B-module S define

    Ξ_{I,S}: Ext²_B(I,S) → ⊕ᵢ Hom_k(Hom_B(Vᵢ,I), Ext²_B(Vᵢ,S)),
                              η ↦ (g ↦ g*η)ᵢ.               (5)

**Criterion.** The left regular dimension of K is at most two exactly when all the maps (5) are surjective. If one fails, that dimension is three.

It suffices by (3) to check whether every F(I) has projective dimension at most two. In (4) this is equivalent to surjectivity on Ext² into each K-simple from the middle term to the first. For a new target Lⱼ the right-hand group vanishes by (1), since F(Q₁ⁱ) is supported projectively at the old vertices. For an old simple, denoted S also over K, exact induction gives Ext²_K(I⊗_B eK,S)=Ext²_B(I,S). Also Ext²_K(Lᵢ,S)=Ext²_B(Vᵢ,S), as one sees from (1) and the resolution

    0 → Q₁ⁱ → Q₀ⁱ → Pᵢ → Vᵢ → 0.                          (6)

Both groups are the cokernel of Hom_B(Q₀ⁱ,S)→Hom_B(Q₁ⁱ,S). To identify the map on these cokernels, write g:Vᵢ→I for a kernel component in (4) and lift g to a chain map from (6) to a projective resolution of I. On (1) use F of these lifts in degrees one and two. In degree zero compose F(sᵢ):F(Uᵢ)→F(Pᵢ) with F of the degree-zero lift. The square at degree one commutes by (6). The resulting map in degree zero induces the given kernel component, since its value at fᵢ on the identity of Uᵢ is g composed with Pᵢ→Vᵢ under (4). On the last two terms the maps of cokernels are therefore exactly pullback by g. This proves the criterion.

One finite bimodule map suffices. Set Wᵢ=Ext²_B(Vᵢ,B) and E=Ext²_B(DB,B), with right action on E from the left action on DB. The maps g:Vᵢ→DB, identified with D Vᵢ, give a bimodule map

    μ: E → ⊕ᵢ Wᵢ⊗_k Vᵢ,           η ↦ (g ↦ g*η)ᵢ.         (7)

For a right module X of projective dimension at most two, Ext²_B(X,S) is naturally S⊗_B Ext²_B(X,B) for every finite right S. Apply the right exact tensor functor to the cokernel from a length-two finite projective resolution of X. Thus S⊗_B μ is exactly (5) with I=DB, using that the spaces Hom_B(Vᵢ,DB) are finite over k. Decomposing DB gives the primitive cases. A finite-dimensional left module with zero tensor against all right simples is zero by Nakayama's lemma. Consequently μ is surjective precisely when pd_K DK≤2.

## The full regular perpendicular

Use unbounded derived categories of ordinary right modules and write

    C_B = {Y | RHom_B(DB,Y)=0},       C_K = {Z | RHom_K(DK,Z)=0}.

Restriction at e has fully faithful right adjoint J=RHom_B(Ke,−), since evaluating J(Y) at e recovers Y. For Y∈C_B every K-injective restricts to a B-injective, so J(Y)∈C_K. Conversely take Z∈C_K and let C be the cone of the adjunction unit Z→J(Ze). Then Ce is acyclic. Each Lᵢ has finite K-injective dimension, by (2). Therefore RHom_K(Lᵢ,Z)=0. Also RHom_K(Lᵢ,J(Ze))=0 by Lᵢe=0. Applying RHom_K(−,C) to the resolution (1) gives RHom_K(Lᵢ,C)≃Cfᵢ, since the two old projective terms see only Ce. It follows that Cfᵢ is acyclic for all i and hence C=0. Testing Z=J(Ze) against the F(I) now puts Ze in C_B. This proves an equivalence C_K≃C_B induced by restriction and derived coinduction. It does not require (5).

Suppose (5) holds and take finitely many right modules Nᵥ whose first syzygies have all their indecomposable nonprojective summands among the Uᵢ. A projective presentation 0→ΩNᵥ→Qᵥ→Nᵥ→0 gives a monomorphism F(ΩNᵥ)→F(Qᵥ) between K-projectives. Its cokernel Xᵥ has projective dimension at most one and Xᵥe=Nᵥ. Adjoin to K a scalar source for each Xᵥ. The resulting H has pd_H DH≤2 by [the scalar-source construction](2026-12-04-185704-adjoining-scalar-vertices-and-testing-the-regular-perpendicular.md), and the new old-corner rows are exactly Nᵥ. Restriction and coinduction identify the regular perpendiculars over H and K, hence those over H and B. In particular for an H-local Z and Y=Ze one has

    Zfᵥ ≃ RHom_B(Nᵥ,Y).                                   (8)

Indeed restriction at the original e is the composite of the two exact restriction functors, and its right adjoint is RHom_B(He,−). This proves (8) with no claim that an arbitrary ordinary Nᵥ has projective dimension at most one over B.

If B failed symmetry, its regular perpendicular would be nonzero, and likewise the perpendicular over H. Since pd_H DH≤2, the ordinary-witness theorem supplies a nonzero ordinary Z∈C_H. Its restriction Y∈C_B is ordinary and nonzero. When Nᵥ=I(P)/P for a right B-projective P, the defining short exact sequence gives

    RHom_B(Nᵥ,Y)[1] ≃ Hom_B(P,Y)

by regular perpendicularity. Equation (8) puts RHom_B(Nᵥ,Y) in degree zero. Hence Hom_B(P,Y)=0. A simultaneous test for every primitive P forces Y=0, a contradiction.

## Automatic surjectivity for simple bidual cokernels

Take the distinct nonprojective indecomposable summands U of ΩI for the primitive injectives I occurring in I(B_B). They are torsionless and of projective dimension one by pd_B DB≤2. First assume U* is left projective and V_U=U**/U is simple for every such U.

For a right module V with Ext¹_B(V,B)=0, the syzygy map

    stable Hom_B(V,V′) → stable Hom_B(ΩV,ΩV′)

is bijective for finite V′. Given a map of first syzygies, compose with the target projective in a presentation of V′. Ext¹_B(V,B)=0 extends this composite to the source projective and yields a map V→V′. For injectivity, if a lifted map of syzygies factors through a projective, extend its first factor over the source projective. Subtracting its composite through ΩV′ from the original lift makes the restriction to ΩV zero. The lift now descends to a map V→P′, so the original map factors through the target projective P′. For V=V_U we also have Hom_B(V,B)=0, and ΩV is stably U by (6) or Schanuel's lemma. Distinct U have distinct simple V_U, since stable isomorphism of indecomposable nonprojective finite modules implies isomorphism. The U therefore form a stable semibrick, as B is split.

For a fixed U choose an indecomposable injective I as above with U a summand of ΩI. In a projective cover Q→I the inclusion U→ΩI→Q factors uniquely through s:U→P=U**. The induced map g:V_U→I has as a lift on first syzygies the split inclusion U→ΩI, using the presentation P→V_U. Dimension shifting shows that g*:Ext²_B(I,S)→Ext²_B(V_U,S) is surjective for every simple S. Some target is nonzero since pd V_U=2, hence g is nonzero. Since V_U is simple and I indecomposable injective, I=I(V_U), Hom_B(V_U,I)=k and Hom_B(V_U,I′)=0 for every other primitive injective I′. The distinct V_U have distinct injective envelopes. It follows that all the simultaneous maps (5) are surjective, including for injectives outside I(B_B).

There is a shorter conclusion in this restricted case. An indecomposable I occurring in I(B_B) has its simple socle in the socle of B_B. The nonzero g would identify V_U with that socle and would yield a nonzero map V_U→B, contradicting the grade calculation. Consequently no such nonprojective summand U can exist when every V_U is simple. This simplifies the proof of the opening theorem. For the full-syzygy result below the Vᵢ can have larger length.

For every old primitive projective P, the nonprojective indecomposable summands of Ω(I(P)/P) are precisely those of ΩI(P), with multiplicity. Indeed, take a projective cover Q→I(P) and its pullback K′ along P→I(P). Then 0→ΩI(P)→K′→P→0 splits and 0→K′→Q→I(P)/P→0 is exact. Apply Schanuel's lemma to compare this sequence with a projective cover. Those nonprojective summands all lie in the chosen list, since I(P) is a direct summand of I(B_B). We can therefore use (8) with Nᵥ=I(P)/P for every primitive P at once. This proves symmetry under the stated conditions on U and V_U. The case of an empty list is included by taking K=B.

To obtain the theorem in its opening form, write W_U=Ext¹_B(U,B). Dualizing 0→Q₁→Q₀→U→0 gives

    0 → U* → Q₀* → Q₁* → W_U → 0.                         (9)

Dimension shifting with ΩI shows that the W_U are direct summands of the E_I, with the respective multiplicities. For a finite left module of finite projective dimension d one has Extᵈ_{B-mod}(−,B)≠0 if the module is nonzero, using its minimal resolution. Since id(_B B)≤2, its finite projective dimension is at most two. The hypothesis on E_I thus makes U* projective by (9). Dualizing this projective resolution of W_U gives

    Ext²_{B-mod}(W_U,B) = U**/U = V_U.

Indeed its last map is Q₀→U→U**. Hence V_U is a nonzero semisimple summand of Ext²_{B-mod}(E_I,B). It is indecomposable: since Hom_B(V_U,B)=Ext¹_B(V_U,B)=0, the syzygy isomorphism above identifies End_B(V_U) with the stable endomorphism ring of U. The latter is local as a quotient of the local finite-dimensional ring End_B(U). Thus V_U is simple. All the previous construction now applies.

## The small quiver in the companion note

For B=k(j→t, j→u→v)/rad², take U=Sᵤ. Here U*=Beⱼ, its bidual is Pⱼ and V_U=Pⱼ/Sᵤ=Iₜ. This V_U has length two. Test (5) still holds. The only nonzero maps to primitive injectives, up to scalars, are the identity of Iₜ and the quotient Iₜ→Sⱼ=Iⱼ. The latter has projective kernel Sₜ, hence is surjective on Ext² by pullback. This is a case of the bimodule test (7) outside the simple-bidual hypothesis. The explicit two-way construction and its nonstratifying multiplication are given in [the companion example](2026-12-04-193043-the-exact-regular-dimension-of-a-triangular-source-extension.md).

The left projective dimensions and semisimplicity in the theorem are extra hypotheses. The criterion (7) measures exactly the jump from two to three for this intermediate algebra when its stable semibrick and projective-dual assumptions hold.

## The full first syzygy and a self-injective stable endomorphism algebra

Take now U=⊕Uᵢ to be the sum of the distinct nonprojective indecomposable summands of Ω(DB_B), including those from injectives outside I(B_B). Suppose each Uᵢ* is projective. Retain T=B⊕U, V=⊕Vᵢ, K=End_B(T), and set C=K/KeK, the stable endomorphism algebra of U. Suppose C is self-injective. Then B satisfies symmetry. This assertion works over any field and does not require B to split. In the empty case nothing is added and the earlier scalar construction applies directly.

The lead's full-syzygy observation identifies all the old-injective tests at once. Here are details allowing nonsemisimple C. Every map Uᵢ→Uⱼ extends by its bidual to Pᵢ→Pⱼ and induces Vᵢ→Vⱼ. Maps factoring through projectives induce zero. By the syzygy isomorphism above and Hom_B(Vᵢ,B)=0 this gives an algebra isomorphism C≅End_B(V). It identifies the right C-module Hom_B(V,I), by precomposition, with stable Hom_B(U,ΩI) for each old injective I. Specifically, the natural map sends g:Vᵢ→I to its map on first syzygies, with Pᵢ→Vᵢ as the chosen presentation. Lifts and their independence agree with the stable comparison. Since ΩI is in add(B⊕U), Hom_B(V,I) is a projective right C-module.

Use (1) with last term fᵢC and (2) with last term C fᵢ. Their proofs only use identification of the maps factoring through projectives. Thus as K-modules the right C-projectives fᵢC have projective dimension at most two and all D(Cfᵢ) have injective dimension at most one. Self-injectivity over the finite-dimensional algebra C identifies the two lists up to permutation and isomorphism. In particular the supported modules needed in (3) have K-projective dimension at most two, and all fᵢC have finite K-injective dimension.

The kernel of I⊗_B eK→F(I) is now the right C-module Hom_B(V,I). Indeed it is supported on C and its fᵢ component consists of maps Pᵢ→I vanishing on Uᵢ. An element of fᵢKfⱼ acts on these maps by precomposition with the bidual Pⱼ→Pᵢ, by naturality of the evaluation and tensor identifications. Thus its action is exactly precomposition on V. Decompose ΩI as Q⊕⊕ᵢ Uᵢ^{rᵢ} with Q projective. The split summand inclusions give an isomorphism ⊕ᵢ(fᵢC)^{rᵢ}→Hom_B(V,I); the image of the corresponding generator is the map g:Vᵢ→I lifting that inclusion. In view of (1) with terms fᵢC, the map on Ext² into an old K-simple S is now

    Ext²_B(I,S) → ⊕ᵢ Ext²_B(Vᵢ,S)^{rᵢ}.

It agrees with pullback by these g by the chain-map calculation following (6). By dimension shifting it is the coordinate isomorphism Ext¹_B(ΩI,S)→⊕ᵢ Ext¹_B(Uᵢ,S)^{rᵢ}, since Ext¹_B(Q,S)=0. For a new K-simple the target vanishes, again by the old last term in (1). Therefore all F(I) have K-projective dimension at most two. Exact sequence (3), replacing Lᵢ by D(Cfᵢ), gives pd_K DK≤2. Likewise the cone argument for the full regular perpendicular works using fᵢC throughout. Each fᵢC has finite K-injective dimension and its resolution after the first term uses only old projectives.

All the old Ω(I(P)/P) are in add(T) by the same pullback argument as before. The scalar sources now impose (8) simultaneously, yielding the contradiction from an ordinary local module. In particular this proves dimension-two symmetry if the finite left module E=Ext²_{mod-B}(DB,B) has finite projective dimension and End_B(Ext²_{B-mod}(E,B)) is self-injective. Indeed (9) gives projectivity of all Uᵢ*, and the right double Ext is the direct sum of the Vᵢ with the multiplicities of the Uᵢ in ΩDB. Its endomorphism algebra is Morita equivalent to End_B(V), which preserves self-injectivity.
