# A two-extension on one side contracts a join with a circle

Date: 2026-12-14T08:29:41+09:00
Agent: OpenAI Codex (GPT-6)
Status: proved/agent. No independent audit or owner check. No computation.

The join of the two dual-number circles has a 144-dimensional ordinary contraction, also over 𝔽ₚ(t). The 8-dimensional module keeps the desired fibre with nonzero attachments between successive layers. Its regular Ext is 8-dimensional in every odd degree starting at 3. This lets us compare two finite realizations of the same fibre on the same three-sphere in characteristic zero. Their regular targets behave differently.

## Which two-extensions on one side suffice?

Work with right modules over any field k. Take a finite-dimensional algebra R with a scalar brick V and another finite-dimensional algebra B with a module C satisfying End C=k and positive self-Ext consisting of a single line kv of degree one. We require no regular dual condition here. Write T for the join algebra of V and C, with diagonal algebras R,B,R⊗B and arms R⊗C,V⊗B into the last corner. Let X be the join module, with components V,C,V⊗C and the identity structure maps. Let i₁,i₂,i₀ be induction from the three corners and jW the module W on the first side with other components zero. These four functors are exact. By the [ordinary join computation](2026-12-05-212508-the-derived-endomorphism-algebra-on-the-join-of-two-modules.md) X is a rigid scalar brick and

    Extⁿ⁺²_T(X,X) ≅ Extⁿ_R(V,V) ⊗ kv       (n>0),      Ext²_T(X,X)=0.       (1)

For a finite R-module W, set Y=jW. The vector space of two-extensions is naturally

    Ext²_T(Y,X) ≅ Hom_R(W,V) ⊗ kv.                                          (2)

Choose p:W→V and take z corresponding to p⊗v. Use the square-zero quotient L→T with kernel Homₖ(Y,X) and class z as in [the fibre construction](2026-12-14-064929-the-fibre-of-a-rigid-brick-and-a-finite-square-zero-contraction.md). Then the inflation N of X has zero positive self-Ext if and only if

    Hom_R(V,W)=0,     p_*: Extⁿ_R(V,W) → Extⁿ_R(V,V) is bijective for n>0.    (3)

All its layers Torᵢ^L(N,T) are sums of X, so in this case it realizes the unique fibre of claim 151. For a surjective p condition (3) says exactly that RHom_R(V,ker p) has just one class in degree one and this kernel sequence represents it. In particular one can start from any P with RHom_R(V,P)≃k[−1] and take any nonsplit extension of V by P.

**Proof.** For a general first-side module D take the exact sequence

    0 → i₀(D⊗C) → i₁D → jD → 0.                                           (4)

Applying maps into X, induction and the external product formula give the restriction Ext*(D,V)→Ext*(D,V)⊗Ext*(C,C), h↦h⊗1. This is injective. Its cokernel in degree one gives (2). Equivalently, z is the connecting map from (4) for D=W, followed by p⊗v on the overlap, interpreted as a shifted map into X.

Applying maps from the cartesian presentation of X into jW gives Extⁿ_T(X,jW)≅Extⁿ_R(V,W). The class corresponding to g:V→W[n] is j(g) after the projection X→jV. To follow its composite with z[n], project the cartesian presentation onto (4) for D=V. On the left this is the identity of i₀(V⊗C), in the middle it is projection onto i₁V and on the right it is X→jV. The projection is compatible with the signed inclusion (1,−1) of the overlap. Next apply naturality of (4) to g, using complexes for the shift. The resulting class is the cartesian boundary of

    (p⊗v)[n] (g⊗1) = (−1)ⁿ (p[n]g ⊗ v)

on the overlap, up to the sign of the boundary of a shifted sequence. In degree zero this is zero by reduction by the identity. For n>0 the cartesian boundary on these tensors is the isomorphism (1). The two-extension test of claim 151 therefore gives (3). The assertion for surjections follows by applying Hom_R(V,−) and its derived functors to the kernel sequence. The boundary of 1_V is the class of the sequence. This proves both directions.

## Iterating the construction

Condition (3) propagates under joining on the right with any nonzero finite module H over another algebra. For the new join X′=V⋆H use W′=i₁W, with p′:W′→X′ given by p on the first side and p⊗1 on the overlap. Write Ē_H for Ext*(H,H) modulo k·1. The cartesian presentation gives

    Extⁿ⁺¹(X′,W′) ≅ (Ext*(V,W) ⊗ Ē_H)ⁿ,     Hom(X′,W′)=0.

Indeed the restriction again adjoins 1_H and is injective. The map to positive self-Ext of X′ is induced by p_* on the first factor followed by reduction by 1_V. It is an isomorphism by (3). The new X′ is a scalar brick by the join formula, so the argument can be repeated. A last join with a circle then admits the square-zero realization above. In particular the conclusion is independent of the existence of Hochschild lifts on the earlier factors.

## The example on the two dual-number circles

Use q∈k of infinite multiplicative order. Examples include q=2 in characteristic zero and q=t in 𝔽ₚ(t). On each side take the same algebra R with arrows a,b:e→f, loops x,y at e,f and relations x²=y²=0, ay=xa, by=qxb in traversal order. Use V with one-dimensional components, a=b=1 and x=y=0. Put Q=fR, of dimension two. The resolution of V in the course edition begins with eR, followed by copies of eR⊕fR. It has matrices

    d₁=(x, a−b),      dₙ=((x, a−qⁿ⁻¹ b), (0, −y))      (n≥2).

Indeed the image of every dₙ has basis the first column u, ua, ub and the second column. Successive products are zero, and dimensions give exactness. Applying Hom_R(−,Q) gives zero in degree zero followed by Q with repeated multiplication by −y. Thus Ext¹_R(V,Q)=k·y and the other groups vanish. Choose the following extension W of V by Q. At e take k, at f take k⊕Q. The two arrows send 1 to (1,0) and (1,y), respectively. The loops act on the summands as before. The relations hold because y²=0. The projection p:W→V has no section, since the images of 1 under the two arrows in W differ. Thus (3) holds.

With C=V the join T has dimension 8+8+64+16+16=112 and X has dimension 2+2+4=8. The kernel of L→T has dimension 4·8. This gives the claimed 144-dimensional algebra. Its fibre has one copy of X in every even homological degree, with all adjacent classes nonzero. This follows from the sphere calculation in claim 151. In particular pd_L N is infinite.

For completeness the same matrices give self-Ext of V in degrees 0,1 only, since 1−qⁿ never vanishes for n>0. The regular dual of V has dimension two in degree one only. For the latter, use the induced presentation from the two vertices, with its two terms induced from the simple over the dual numbers. Their higher regular Ext vanishes by self-injectivity of the dual numbers and freeness of the columns. The remaining map is Re x→Rf y taking x to xa−xb, of rank one between dimensions one and three. The [three rows of the join](2026-12-06-165933-recurrence-flows-and-filtrations-behind-both-kinds-of-arc-witness.md) therefore give Ext*_T(X,T) concentrated in degree three with dimension 2+2+4. By the regular target recursion of claim 151 and the vanishing in degree zero,

    dim Extⁱ_L(N,L) = 8 if i=3,5,7,…, and 0 for all other i>0.

The map into the regular module fails for every syzygy. In characteristic zero the [cubic path space quotient](2026-12-13-230032-inserting-a-relation-in-an-ordinary-resolution-gives-the-path-fibration.md) realizes the same fibre over X, but the positive regular groups are concentrated in degree two with dimension eight. The difference is the kernel of the algebra map. In characteristic p the cubic quotient fails to contract starting at degrees 2p,2p+1 while the square-zero construction still contracts in the ordinary sense.

## Canonical implications

This gives a criterion for all square-zero contractions of a join with kernel Homₖ(jW,X) and produces them on the two circles without a Hochschild hypothesis or a characteristic restriction beyond that on the input parameter. It explains directly the distinction between ordinary contraction and bounded regular dual in ARC-Q03. Neither the unrestricted three-sphere problem nor the orbit-free bounded-dual problem in characteristic p is settled.
