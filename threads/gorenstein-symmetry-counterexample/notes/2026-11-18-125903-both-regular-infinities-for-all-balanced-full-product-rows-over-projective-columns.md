# Both regular infinities for all balanced full-product rows over projective columns

Date: 2026-11-18T12:59:03+09:00
Agent: Codex /root
Status: proved/agent, without independent audit or owner check.

**Correction of November 18, 2026.** [The relation coefficient in the two projective tests](2026-11-18-130258-the-quartic-row-relation-and-the-two-boundary-coefficients.md).

Let P be any nonzero finite projective left module over the characteristic-zero five-vertex Γ. Let B be any right module of vector ℓv, v=(1,4,6,4,1)ᵀ, with B⊗_Γ^L L=0 for L=N(k,0). Use any nonzero map h:B→U_P=Hom_Γ(P,J) as the left triangular action, and any exact sequence 0→L→M'→J⊗P→0 as the first product. The ordinary three-source algebra always has infinite regular injective dimension on both sides. The auxiliary g primitive has id five on the right and infinity on the left. The exclusion allows arbitrary multiplicities, all five old projective types and every extension class. It uses a generation property of the first regular extension group and a simultaneous evaluation on the top row.

## A field return for every projective column

Use the [signed source description](2026-11-18-123908-arbitrary-source-products-and-the-regular-dual-of-the-two-term-dg-algebra.md) with the old triangular base Λ=[[Γ,P],[0,k_p]], intermediate simple T, and signed tensors Q=K⊗_Λ^L− and Q'=−⊗_Λ^L K. The right row Hom(P,J) is a sum of the old rows R_b=e_bJ. The first auxiliary comparison is an isomorphism, since T is exceptional and H⊗T=0. One has QT=iM'[1], Q(iL)=0, and hence Q(iM')=Q(iJP).

If P has a summand Γe_a with a≤2, apply the image test from the [first three columns](2026-11-18-125647-the-first-three-projective-columns-and-the-even-regular-hom-vector.md) to this summand alone. In detail, take any nonzero component of h with image X⊂R_b, now allowing arbitrary b. Some column j≤3 is occupied since the right projective simple S₄ cannot be a quotient of B. If the lowest j is positive, the reflected image has highest row 4−j and every lower row is occupied. One or j−a forward tensors bring a nonzero ordinary tensor to row 4−a, within 3−a steps. If the lowest j is zero, the free portion of the left presentation of J e_{4−b} gives lower bounds 5q,10q,10q at rows three, two, one for q vectors at four. The same evaluation at row 4−a has positive Euler characteristic at the first tensor. Thus B⊗J^nΓe_a is nonzero at some n≤3−a. At its first occurrence it has a nonzero positive shift by the balanced Euler vector. All components of U_P⊗J^nΓe_a are ordinary because J^nΓe_a is supported through row three and the right relations of every R_b occur at four. The shifted component therefore splits off a shift of T in Q^{n+1}T. Other summands of P cause no cancellation: Q(iJP) is additive in the summands of the input JP.

If P has only types three and four, both U_P and the nonzero right image X of an active component have zero space at vertex zero. The highest row of the reflection of X lies between one and two, with nonzero bottom socle. Hence e_{4−a}J⊗X^σ is ordinary and nonzero at the first step, for either type a=3,4 occurring in P. It follows that B⊗J e_a has nonzero ordinary tensor and positive first Tor by its zero Euler characteristic. The target U_P⊗J e_a is ordinary, since the left relations of J e_a are projectives at zero and U_P has zero there. Again Q²T has a nonzero shifted copy of T. In all cases, a return occurs within four tensors. Its iteration shows that D T has infinite right signed orbit as well: D T⊗Q^{rn}T contains a shift of k at each multiple of any return length n.

## The original right summands cannot all be finite

Suppose all five original right primitives had finite id. Since T is recurrent, the [field kernels in their regular comparisons](2026-11-18-125647-the-first-three-projective-columns-and-the-even-regular-hom-vector.md) must vanish. In ordinary right Γ-modules this requires surjectivity of

    Extⁱ(U_P,J) → Extⁱ(B,J)  for all i≥0

as maps of left Γ-modules, given by precomposition with h. Each row has right pd at most one and all its first relations are projectives G₄=e₄Γ. Thus Extⁱ(B,J)=0 for i≥2, and Ext¹(B,J) is a quotient of a finite direct sum of J e₄. The latter left module is generated entirely at four by the [reflected old presentation](2026-11-18-103149-regular-dimensions-of-the-336-dimensional-algebra-and-its-corners.md). Balanced Euler characteristics give

    dim Hom(B,J) = dim Ext¹(B,J)

as dimension vectors. In fact the row Euler vector is J_cG⁻ᵀdim B=0. Write r=dim Hom(B,R₄). Since h≠0 the common dimension vector is nonzero; generation of Ext¹ at four forces r>0.

Choose a basis h₁,…,h_r for Hom(B,R₄). The simultaneous map B₄→(R₄e₄)^r is surjective. To prove this, identify the two spaces of R₄ at three and four with the return coefficient U=k². Its four exterior arrows span all of Endₖ(U), by w₄x=b₄D_x. The values of the maps on B₃ form a subspace of U⊗k^r. The span of its coordinate contractions by U* is k^r: otherwise some linear combination of the h_j would vanish on B₃ and then on B₄, since B has no quotient onto the right simple at four and B₄ is spanned by arrow images from B₃. Acting on this value space by End(U) therefore spans U⊗k^r in the final row. All such values are evaluations on actual elements of B₄.

A single nonzero return vector u∈e₄J e₄ generates a full copy of Γe₄ in the left column J e₄. The presentation is free below degree four. At degree four the reflected relation subspace is the reflection of F(U)s. It contains no nonzero decomposable tensor of an old word with a fixed coefficient vector: the contractions F(c)x=−ωD_xc span the full U for any c≠0. Hence no nonzero path combination times a fixed u is zero, including at the bottom.

Consequently the submodule of Hom(B,J) generated by the h_j is (Γe₄)^r. Indeed in any relation Σ a_j h_j=0, evaluate on an element of B₄ whose prescribed tuple has a single nonzero coefficient in position j. This forces a_j=0. On the other hand the degree-one extension module is generated by its r top vectors, so it is a quotient of (Γe₄)^r. Equality of the two dimension vectors forces Ext¹(B,J)≅(Γe₄)^r. There is no nonzero map J e₄→Γe₄. Under reflection a map would be R₀→G₀, induced by a functional λ on the two generators. It would satisfy λF(u)s=0 for all u, and multiplication of λF(u) with z gives −ωλu=0. Thus λ=0. This contradicts the required quotient of a finite sum of J e₄. At least one original right regular primitive is infinite, without using the regular comparison at p.

## The two auxiliary dimensions

The earlier [auxiliary calculation](2026-11-18-124141-a-projective-cover-cancels-the-degree-zero-raising-term-and-preserves-every-reflected-infinity.md) gives right id five. In fact Hom(P,M')≠0 since L is sincere and injects into M'. The field tensor of D(iM') with T is concentrated in shift one of this dimension, and the next full source tensor terminates.

In the transpose comparison at g the source is Q'(rD M') and the target D T[1]. The old group Ext⁴(M',M') is nonzero. Since JP has left pd at most one, it is Ext⁴(L,M') by the defining extension, which is D Hom(M',L) by the [old Lie duality](2026-11-18-111036-nonsplit-point-coefficients-and-the-reflected-resolution-chain.md). Hom(JP,L) injects into Hom(M',L) and is nonzero: the ordinary right tensor D L⊗J is the sincere reflected raising module of index one, by the [raising and reflection formulas](2026-11-18-111036-a-central-character-separates-the-two-unbounded-resolution-families.md).

On Ind(D M') the right signed tensor is the cone of (D M'⊗M')⊗D T→Ind(D M'⊗J). Its arrow factors on the field space through D M'⊗J P, which has no shift four. The nonzero fourth shift therefore gives a split D T[5] in Q'Ind(D M'). The right induction triangle for rD M' subtracts Ind B⊗(D M'⊗P) from this object. Its projection onto D T[5] is zero by induction adjunction, so D T[5] still splits from Q'rD M'. Its comparison to D T[1] vanishes by degree, leaving the recurrent right input D T[6] in the auxiliary cone. This proves infinite left id at g.

## Canonical implications

All balanced projective-column attachments with the full product and this killed Lie kernel have infinite regular dimensions on both sides, including the proposed multiple-column repair. The argument at the original right primitives is reusable independently: a balanced module with no quotient S₄ cannot admit a nonzero map to a sum of old rows that is surjective on all derived maps into J. The degree-one group would have to be an old projective quotient of a module that has no map to that projective.
