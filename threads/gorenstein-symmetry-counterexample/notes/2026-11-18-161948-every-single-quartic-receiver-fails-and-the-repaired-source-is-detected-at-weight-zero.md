# Every single-quartic receiver fails and the repaired source is detected at weight zero

Date: 2026-11-18T16:19:48+09:00
Agent: Codex /root
Status: proved/agent. Independent mathematical audit and owner check are deferred.

In the characteristic-zero five-vertex construction over P₀, let B e₀=k and suppose Extʲ(B,B)≠0 for some j≥2. For every nonzero quartic σ and U=P₄/σP₀ the ordinary right regular injective dimension is infinite, for arbitrary intermediate row, pointing and first product. In particular removing the extra ordinary class on the [rank-one perturbation](2026-11-18-161621-the-central-boundary-excludes-every-source-at-the-scalar-quartic-and-a-rank-one-quartic-covers-both-groups.md) is incompatible with covering the original column. A different quartic admits a three-dimensional source at each of the bottom two vertices that realizes the full weight-one isomorphism. The weight-zero comparison excludes it and every other source on that quartic.

## The two weight comparisons

Use Hⱼ=D Lⱼ for the right tests from the raising Lie modules and write I=Je₀. The [higher added tensor splitting](2026-11-18-160711-two-required-tensor-vanishings-and-the-central-extension-of-the-first-raising-module.md#transporting-vanishing-across-the-regular-evaluation) forces one of iU,Vα to vanish under some signed power Q. If f_J=0, or if its entire orbit has zero field, the old transitions retain every derived original J power on U. This is impossible by the [dimension identity](2026-11-18-155633-the-enveloping-algebra-forces-balanced-dimensions-for-modules-killed-by-the-original-ideal.md), since dim U=(4,10,10,5,1). Thus f_J≠0 and there is a last nonzero field V_b.

If b≥1, the [last-field comparison](2026-11-18-160711-two-required-tensor-vanishings-and-the-central-extension-of-the-first-raising-module.md#the-last-field-and-the-first-two-weights) applies. The weight-zero receiver is either zero or has positive homology, since its Euler characteristic is zero. Hence H₁⊗^L f_U and the field factor δ_b are isomorphisms. If H₀⊗^L U≠0, the last weight-zero comparison, which is (H₀⊗f_U)⊗δ_b, also forces H₀⊗^L f_U to be an isomorphism.

If b=0 the initial object is Vα. The original projection of the last weight-one arrow has target (H₀⊗^L U)⊕(H₀⊗^L U)[1]. It factors through H₁⊗I, supported in degrees zero and one. A nonzero weight-zero receiver has positive homology and would give a target in degree two. Thus H₀⊗^L U=0. The remaining last weight-one arrow is (H₁⊗f_U)⊗δ₀. Its domain is nonzero because κ f_J≠0 for the [embedding κ:I→L₁](2026-11-18-155633-the-first-raising-module-detects-every-original-product-and-the-receiver-must-die-over-the-old-base.md#an-embedding-into-the-first-raising-module). Again H₁⊗^L f_U is an isomorphism. In all cases there is a nonzero h:U→L₁ with h f_U=κ f_J.

If σ acts invertibly on V₁ at central scalar three, H₁⊗U=0, already a contradiction. If it acts by zero, it is a multiple of τ=efh(s−3z), since the five quartics act through the four independent matrices I,E₁₂,E₂₁,H on V₁. The [central connecting computation](2026-11-18-161621-the-central-boundary-excludes-every-source-at-the-scalar-quartic-and-a-rank-one-quartic-covers-both-groups.md#the-connecting-class-for-the-scalar-quartic) excludes the resulting factorization and weight-one isomorphism. It uses only those necessary conditions.

## The pullback before imposing a quartic

It remains to treat rank one. The space Hom(U,L₁) is then one-dimensional, and the argument by ordinary Hom on the [rank-one perturbation](2026-11-18-161621-the-central-boundary-excludes-every-source-at-the-scalar-quartic-and-a-rank-one-quartic-covers-both-groups.md#a-quartic-of-rank-one-on-the-first-weight) forces f_J onto I. Using the SL₂-equivariance of κ, take the unique top line of h to be k v₊. Write h also for the corresponding map P₄→L₁. Its preimage of κI in P₄ is denoted by N. The image of h contains κI. The bottom of ker h has basis

    A=e z r,       B′=h z r,       T=τ=−e h r,       r=f(s−h−3z),

where h inside a word is the exterior letter. Write σ=tT+pA+qB′. Its action on V₁ at central scalar three is p(H−I)−qE₁₂, so (p,q)≠(0,0). On the trivial representation at central scalar two it acts by −t−p. Set Nσ=N/σP₀. Every f_U in the required factorization takes values in Nσ.

At one use the basis b₊,b₋,er,hr,zr of N from the preceding calculation. At zero use Z₊=z b₊, Z₋=z b₋, A,B′,T. The products are

| Left letter | b₊ | b₋ | er | hr | zr |
|---|---|---|---|---|---|
| e | 0 | 2Z₊ | 0 | −T | A |
| f | 2Z₋+A+T | −2B′ | 0 | 0 | 0 |
| h | Z₊ | −Z₋ | T | 0 | B′ |
| z | Z₊ | Z₋ | −A | −B′ | 0 |
| s | 0 | −3A+T | −3A+T | −3B′ | 3B′ |

The table follows by exterior multiplication and s x+x s=d₀x. In particular the differential s−eE₁₂ᵀ−fE₂₁ᵀ−hHᵀ−3z identifies the possible bottom matrices of maps N→L₁ with the span of h, P_b,P_d below. The columns are in the displayed bottom basis:

    h   = [[0,1,0,0,0], [−1,0,0,0,0]],
    P_b = [[0,0,0,1,0], [0,−1,2,0,0]],
    P_d = [[0,0,1,0,1], [−1,0,0,0,0]].

Indeed such a matrix must annihilate the displayed differential after pairing its two output coordinates with w₊,w₋. The er,hr,zr columns imply that the images of T and B′ are (d,0),(b,0) and that the second coordinate of the image of A is 2b. The combination b₊⊗w₋−b₋⊗w₊ implies that its first coordinate is d. The three remaining independent equations from b₊ and b₋ give the matrices above, with the free multiple of h. Conversely the right projective resolution of D L₁ identifies every functional annihilating that differential with a module morphism. At weight zero the same table gives the bottom functional (0,−1,1,0,1) for a map N→L₀. Up to a nonzero scalar, this is restriction of the cyclic map P₄→L₀, as one can also check by acting on its top generator.

## Testing the image of the first product

Evaluating the three weight-one maps on σ gives the linear map on the two extra coefficients

    (d,b) ↦ ((t+p)d+q b, 2p b).

If p(t+p)≠0, this is onto V₁. Thus the unquotiented weight-one differential from N₁⊗V₁* has image disjoint from σ⊗V₁*. Indeed any vector in the intersection is annihilated by all bottom matrices, which take arbitrary values on σ. In the projective presentation of U, the map Tor₁(H₁,Nσ)→Tor₁(H₁,U) is obtained by lifting cycles and taking precisely such a boundary in σ⊗V₁*. Its image is zero while its target is one-dimensional.

Next suppose p=0,t≠0. Here q≠0. Among the maps that descend to Nσ is an extra map P=dP_d+bP_b with t d+q b=0 and b≠0. Its restriction to the bottom of ker(Nσ→I) is an isomorphism onto V₁. In fact A and B′ there have images (d,2b) and (b,0). Since Hom(M,L₁) is one-dimensional, P f_U is a scalar multiple of h f_U. Thus X=im f_U lies in the kernel of P−λh for some λ, and X₀→I₀ is injective. It is also surjective because f_J is onto. The [essential bottom of a quartic quotient](2026-11-18-161414-a-single-added-row-lifts-every-missing-positive-class-and-a-quartic-receiver-passes-the-graded-test.md#the-surviving-degree-at-the-first-lie-weight) implies that X→I is an isomorphism. This gives a section I→U whose composite with h is κ. But h lifts to the central self-extension of L₁. A top lift is v₊+(t/q)εv₋, killed by tεI−qE₁₂. The full embedding κ cannot lift to that extension, since the required image of the symmetric-matrix operator on its bottom correction would be the nonzero skew matrix −(E₁₂−E₂₁). This excludes X.

The remaining possibility is t+p=0, including t=p=0,q≠0. Both P_d and h descend. On X their difference P_d+λh must vanish for some λ. Its second row on the bottom is (−1−λ,0,0,0,0). Surjectivity onto I forces λ=−1. The first row is now (0,−1,1,0,1), the weight-zero functional. The cyclic map h₀:U→L₀ exists since σ acts by zero at that weight. It follows that h₀ f_U has zero bottom and hence is zero. This contradicts the required weight-zero isomorphism, which makes Hom(U,L₀)→Hom(M,L₀) injective. These cases exhaust all nonzero quartics.

## Realizing the weight-one isomorphism

For σ=T−A take the kernel K of P_d−h in Nσ. Its bottom basis is Z₊,Z₋+A,B′ and its basis at one is b₊,b₋−er,(h+z)r. The table gives these spaces by requiring all five arrows to land in the specified bottom kernel. There is no component at two since er is outside this space at one. The projection K→I is onto, and its kernel has a single generator (h+z)r at one and B′ at zero. The h and z arrows on this kernel are 1 and −1, with the other three zero. Its weight-one differential is 3I−Hᵀ, invertible. Therefore H₁⊗^L K→H₁⊗^L I is an isomorphism. The composite K→I→L₁ induces nonzero maps in both degrees, by the ordinary embedding and its nontrivial central pullback. Since H₁⊗^L U has dimension one in both degrees, the inclusion K→U is an isomorphism at weight one as well. The kernel of K→I is also acyclic at weight zero, where its differential is multiplication by two, and H₀ kills I. Thus this explicit source supplies the first-weight comparison while its entire weight-zero tensor vanishes.

## Canonical implications

A receiver with one terminal generator and one bottom quartic relation cannot give finite right regular dimension when the added row has a higher self-extension. The obstruction permits every intermediate row, including one that kills the receiver. The directly realized weight-one isomorphism requires a second independent comparison at weight zero.
