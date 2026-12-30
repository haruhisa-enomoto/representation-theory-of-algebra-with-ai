# Forgetting the arrows of the finite sphere, then inverting the loop

Date: 2026-12-16T18:27:12+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

Take the finite directed category of [the fixed three-sphere](2026-12-16-175250-a-fixed-three-sphere-parameter-acting-on-all-the-comparison-squares.md) and its category algebra Q. We use the notation of [the periodic calculation](2026-12-16-181817-the-singularity-functor-of-the-degree-three-operation-is-twisted-periodic-cohomology.md). In particular q is the constant line, P=Qe for a fixed vertex e, A is the ordinary model of the degree-three operation, I is inflation at the top, and U=I P. Let k be a field or ℤ. Write per for the thick subcategory on the free generator. All idempotent completions below can be made at the end.

There is a diagram of Verdier quotients

    per Q      ───────→       per k[u]     ───────→   per k[u,u⁻¹],       |u|=−2.
    P_x                            k[u]                   k[u,u⁻¹]
    q                               k                        0                (1)

In the first quotient invert every category arrow between vertex projectives. In the second kill q. The composite sends a perfect complex X to the perfect dual of

    ( C_X[u,u⁻¹], d+u w· ),             C_X=Hom_Q(X,r),                    (2)

where r resolves q, and w is the square-zero endomorphism of degree three representing its orientation. The first quotient uses ordinary polynomials in the **same** formula. Over a field the composite agrees, up to an equivalence of targets, with the passage

    per Q → Dᵇ(mod A) → D_sg(A)

by I. The loop u corresponds to an inverse period. Thus the only relations imposed on the sphere diagrams by passing to singularities are inverting the arrows and killing the constant line. In particular the perfect inputs X whose inflations are perfect over A form exactly

    thick( cones of category arrows, q ).                                  (3)

The directed coefficients of the [infinite family](2026-12-16-181957-the-infinite-exceptional-family-has-exact-period-two-at-infinity.md) may be kept throughout. The result concerns the sphere factor before adding the first triangular block.

## 1. A local replacement of a point

Use the possibly unbounded derived category of all Q-modules. A complex is local if each arrow acts by a quasi-isomorphism, equivalently if it is right orthogonal to the cones W of all the indicated arrows between projectives. This is a condition on each cohomology group. All its cohomology diagrams are constant up to isomorphism. Indeed parallel transport on the edges is invariant under the triangles because of composition, and the nerve is connected and simply connected by [the nerve calculation](2026-12-16-181817-the-singularity-functor-of-the-degree-three-operation-is-twisted-periodic-cohomology.md#5-the-cochain-convention). This applies equally to infinite modules.

Use the representatives c:P→r, h:r→P[3] there and w=ch, so hc=0. Form the Q-complex and map

    K=(r⊗k[u],d+u w),                  c:P→K.                              (4)

The element u acts as a chain endomorphism of degree −2. The complex is bounded above and projective termwise. The filtration by powers ≥j of u is finite in every degree with bounds on the degrees of r. Consequently every arrow of Q acts on K by a quasi-isomorphism, since this is true on every associated graded piece. Also the inclusion k[u]→K_e given by c(e) is a quasi-isomorphism of k[u]-modules. These assertions follow either by the filtration or by truncating modulo u^a and letting a grow in each degree.

We claim that c induces isomorphisms of maps into **every** local complex. First test the target q⊗N with N any k-module. Precomposition by c now gives

    Hom_Q(K,q⊗N) → Hom_Q(P,q⊗N).

Filter the source by the largest exponent on which the cochain is supported. This is finite in each degree. The individual pieces have cohomology N in degrees 2j, 2j+3, since the cochain model of the sphere is finite free and split up to homotopy. From the lower copy at j≥1 to the upper copy at j−1 precomposition by w gives the identity up to sign. The class in the lower copy at zero maps by c to the specified value at e. The claim follows. For a bounded local target use truncation triangles. For a bounded below local target, maps in each fixed degree from the bounded above sources are unchanged by sufficiently high truncation, by the t-structure. For arbitrary targets take the homotopy inverse limit of their lower truncations. These recover the target because products of modules are exact and the cohomology towers are eventually constant in each degree. Derived maps into them preserve that limit.

This proves the claim. In particular the multiplication map

    k[u] → End_Q(K)

is a dg quasi-isomorphism, since evaluation on c gives the inclusion k[u]→K_e above. The negative grading of u comes here from a local replacement of a vertex, independently of the positive grading of ordinary Ext.

## 2. Computing the finite quotient

Here are details of the passage to perfects. For a bounded complex Y of finite projective Q-modules start with Y₀=Y. At step a take the cone of a map to Yₐ from a finite sum of shifts of members of W, hitting generators of all the graded maps from W to Yₐ. This is possible because W is finite and each of the complexes of maps has finitely generated bounded cohomology over k. The maps Yₐ→Yₐ₊₁ have cones in thick(W). Put Y∞=hocolim Yₐ. Then Y∞ is local by compactness of W and the fact that each step kills the maps in question. It computes the local replacement, since mapping into any local complex induces isomorphisms at each step and hence also from the homotopy colimit. This also proves uniqueness. In particular P∞≃K compatibly with c.

For X perfect there are natural identifications

    Hom_(per Q/thick(W))(X,Y[n]) = colimₐ Hom_Q(X,Yₐ[n]) = Hom_Q(X,Y∞[n]),

where these Hom groups are derived. For the first equality, given a denominator Y→Z with cone in thick(W), the map Y→Y∞ extends uniquely in the derived category across that denominator. Since Z is compact the extension occurs at a finite step, and since Y is compact the required agreement occurs after further steps. The same argument proves uniqueness of the resulting colimit class, or one can map each element on the right back by inverting Y→Yₐ in the quotient. This proves the formula including its compatibility with composition by local replacement.

All vertex projectives become isomorphic. The functor

    X ↦ Hom_Q(X,K) = ( C_X[u],d+u w· )                                     (5)

on perfect complexes, contravariant to per k[u], kills W. It takes P to a free module of rank one up to quasi-isomorphism, so all its values are perfect. On graded endomorphisms of P in the quotient it is an isomorphism. Indeed the local replacement computation identifies these with the graded endomorphisms of K, and (5) then gives precomposition on maps into K. These are regular multiplications on the free module by §1. This proves full faithfulness by finite cones and summands and density up to summands. Applying the perfect dual over k[u] gives the first covariant functor of (1).

For q take the resolution r. In (5) the class w acts from the lower copy of the sphere in column j to the upper copy in column j+1 by an isomorphism, leaving the **upper** copy in column zero. More precisely the survivor is in degree three, so the contravariant image is k[−3]. The covariant image is k because the perfect dual of k is k[−3] over k[u], as seen by taking the cone of u:k[u][2]→k[u]. This also identifies the triangle P[2]→P→q→P[3] in the first quotient, up to choices of generators and maps.

Inverting u on perfect k[u]-modules has kernel thick(k) and gives the second equivalence up to summands. Indeed multiplication by u has cone built from k on all perfect modules. Conversely, if a perfect module vanishes on inverting u then some power of u kills its identity in the derived category, by compactness or a finite cell computation. It is therefore a summand of a shift of the cone of that power. The mapping groups of the quotient are computed by localizing the ordinary mapping groups: one can take the powers as cofinal denominators, since maps from every object of thick(k) are killed by some power. These computations also apply in the original quotient before completion. Every object of the thick subcategory on k in the completion is a summand of an object built from k by shifts and cones, so denominators can be enlarged by a complementary summand of their cone. Equivalently, compute the two successive Verdier quotients by their universal properties after idempotent completion. This proves the kernel statement for (2).

## 3. Passing to the actual singularity category

Work over a field. By [the computation of maps into U](2026-12-16-181817-the-singularity-functor-of-the-degree-three-operation-is-twisted-periodic-cohomology.md#3-the-periodic-map), maps from I X into U in the singularity category are (2) on cohomology. In particular the image of I X is zero exactly when (2) is acyclic, since U generates up to summands. This proves (3) and gives an induced functor from the final quotient in (1). It sends P to U. The invertible class u in degree −2 must go to an invertible class, a nonzero multiple of the inverse period. Thus it induces an isomorphism on the entire graded algebra of maps of the generator. This proves the equivalence, including compatibility with the composite functor. There is no need to choose a comparison of period signs for this statement.

For the version with a finite split directed L as in the infinite family take the tensors of W, P and q with the regular L-module. The condition for locality remains the same on the underlying Q-complex. The local replacement of P⊠L is K⊠L, by the free L adjunction. The same arguments give the two perfect categories for L[u] and L[u,u⁻¹], using the opposite ring after contravariant Hom and returning to left modules by perfect duality. In the last comparison the degree-zero maps on the L factor are preserved by the external action, and u still acts invertibly. This again proves full faithfulness on the generator.

In particular the left adjoint Gᴸ for the family has a geometric meaning even for its nonconstant inputs. Apply it to a complex on the comparison fork, then invert the arrows of the sphere. Its maps to the free generator are given by (5) with the L factor, equivalently by maps on the fork into the pullback of the local replacement (4). Thus the singular images in the family are obtained by one further localization. We do not invert arrows in the pinned coefficient L.
