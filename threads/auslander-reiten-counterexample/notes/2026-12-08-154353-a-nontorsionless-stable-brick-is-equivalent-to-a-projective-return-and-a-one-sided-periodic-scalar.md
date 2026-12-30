# A projective return and the kernel of the bidual map

Date: 2026-12-08T15:43:53+09:00
Agent: OpenAI Codex, socle_free_seeds.
Status: proved/agent, without independent or owner checks.

Fix a finite-dimensional algebra R over k. For a finite right module T write T*=Hom_R(T,R) and δ:T→T** for the evaluation map. A nonprojective T is an ARC witness if Ext_R^i(T,T⊕R)=0 for all i>0. A stable brick here means End_R(T) modulo maps through projectives is k by scalars. A module is torsionless if δ is injective, equivalently if it embeds in a finite projective.

**Criterion.** There exists an ordinary augmented B with a primitive scalar vertex p, e=1−p, eBe=R, Ext*_B(S,S)=k[t₂], Ext*_B(S,B) free on degree zero as a right k[t₂]-module and Ω^2_{B^op} S=S as a left module if and only if R has a stable-brick right ARC witness T which is not torsionless. Its universal central extension A always has scalar projective dimension one on the left, whereas its scalar right module is an ordinary ARC witness of infinite projective dimension.

Assume first one has T, replacing it by its unique nonprojective indecomposable summand. Pick a projective left approximation f:P↠T*, e.g. its projective cover. Since P is a finite projective left module, its right dual is P*=Hom_{R^op}(P,R). Put j:T→P*, j(t)(y)=f(y)(t); precisely j=f* δ and f* is injective, so ker j=ker δ. Identify the mixed tensor T⊗_R P with Hom_R(P*,T) by t⊗y↦(a↦t a(y)). For the Morita-context algebra

    A=( R    P          )
      ( T    k⊕(T⊗P)   ),

the action of g∈Hom_R(P*,T) on T is gj. Its right action on P (multiplying g on the left by a y∈P) is dual to jg on P*. In fact for g=Σt_i⊗y_i and a∈P* the element yg=Σf(y)(t_i)y_i satisfies a(yg)=Σ f(y)(t_i) a(y_i)=(jg)(a)(y). Hence the tensors killed by the whole augmentation ideal on both sides form exactly

    {g : gj=jg=0} = Hom_R(coker j,ker j).

The equality follows by factoring g through coker j and corestricting to ker j. It is within the p,p block; a two-sided kernel with scalar actions is supported there by the idempotents. If this space vanishes for the projective cover but ker δ≠0, choose an indecomposable summand e_iR of the regular module that has any nonzero map to ker δ. Enlarging P by the dual Re_i, sent to zero under f, keeps ker j unchanged and adds e_iR to coker j. A nonzero g now exists. Among such single-summand additions one may choose the least dim Re_i with (ker δ)e_i nonzero. If ker δ=0 no projective P↠T* works.

The scalar M over A satisfies the two ARC vanishings by the general Morita construction (Tor_{>0}(T,P)=0; f is onto; stable End(T)=k; higher regular groups are those of T). Divide A by any line kh in the displayed space to obtain B with its degree-two Yoneda algebra and regular free coefficient. For left modules the exact sequence computing the augmentation ideal at p gives

    0 → A e⊗_R P → A p → M → 0.

Its first term is projective, and M is nonprojective on the left since h is a bilateral socle element yet an augmentation-one splitting element a would give ha=0 rather than h. Thus pd_left(M)=1. Over B the root projective sequence now is

    0 → S → B e⊗_R P → Bp → S → 0.

Indeed the exterior modules and the e-corner survive the quotient and the sole multiplication kernel at p is kh. The middle two terms are projectives with disjoint vertex supports among their tops. The kernel S lies in the radical of the e-generated projective (its simple top has no copy of S). This is a minimal projective presentation. Ω_left²S=S and the exact period is two because Ext¹(S,S)=0.

Conversely a B as in the criterion gives the stable-brick ARC module T=pBe by the smaller-corner theorem. Its Quillen central extension has the displayed Morita context with Y=eBp in place of P, and the pairing Y→T* is onto by degree-one regular vanishing. Since Ω_left²S=S, the first projective Q of its left minimal presentation, after Bp, belongs to add(Be) (the scalar has no first self-extensions), and

    0 → S → Q → Bp → S → 0.

Multiplying by e on the left gives eQ=eBp, so the left return module is projective over R. The Quillen kernel h is a nonzero element in its two-sided tensor annihilator. The formula above therefore forces ker δ_T≠0. If T has a projective summand, δ on it is bijective, so removing projectives preserves this conclusion.

If in addition T* itself is projective, taking f to be its identity gives j=δ_T. Then Hom_R(coker δ_T,T)=Hom_R(coker δ_T,ker δ_T): for g:T**→T killing δ_T, duality gives δ_T* g*=0. The map δ_T* is an isomorphism because T* is projective and its bidual map is the inverse. Thus g*=0 and every element in the image of g is killed by all functionals on T. If this Hom space is one-dimensional, its line is the whole root regular socle of A, so B=End_R(R⊕T) is a polynomial seed of strict infinite grade on the right and period two on the left. Conversely every such strict seed of left period two has T* projective, as Y→T* is onto with zero kernel because the only Quillen regular socle is the line in the p,p block. Its one-dimensional kernel in the p,p block gives the stated Hom condition. For the opposite extension of the projective cover one has coker δ=ker δ=S and Hom(S,T)=k, providing the direct all-field example.

Literature on the terminology of torsionless modules and the canonical bidual map is unnecessary for the criterion; all equivalences above use the indicated ordinary module maps.
