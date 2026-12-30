# A proper row with a generator at one and exact comparisons on the exterior coefficient

Date: 2026-11-18T16:07:44+09:00
Agent: Codex /root
Status: proved/agent. Independent mathematical audit and owner check are deferred.

Over ℚ there is a 708-dimensional ordinary algebra on the triangular five-vertex construction with a proper original projection C→R₀, an intermediate generator at vertex one and a nonzero added projection. Its signed tensor Q kills the inflated receiver in one step. The original projection induces isomorphisms in all extension degrees against the added exterior coefficient B, and the uncovered added blocks vanish after one more tensor. Four missing first extensions at R₀ force infinite right regular dimension. On the left the intermediate simple returns at the second opposite tensor.

## The intermediate module

Use Gᵢ=eᵢΓ, Rᵢ=eᵢJ, P₀=Γe₀ and I=Je₀. Let W be the exterior space with letters e,f,h,z, and d₀ its exterior differential with d₀e=−2he, d₀f=2hf, d₀h=−ef, d₀z=0. The other generator s satisfies s²=0 and sx+xs=d₀x for x∈W. Set

    x=z+h,    x′=z−h,    y=s−μz,    B=G₀/x′G₁,    U=N(k,0),

where μ∈ℚ is any scalar outside {0,2,−2}. The point row Y_x=G₀/xG₁ admits a surjection π:R₀→Y_x. Indeed Hom(R₀,Y_x) is one-dimensional by the [rank-one point calculation](2026-11-18-151753-the-rank-one-exterior-quadric-excludes-every-joint-row-in-the-balanced-filtration-construction.md#returning-points-on-the-entire-projective-quadric). A nonzero map must reach vertex zero since R₀ is generated there, and the target is cyclic with one-dimensional bottom. The same argument supplies a surjection π′:R₀→B.

Lift π to a chain map from the projective resolution G₄²→G₀² of R₀ into D′=[G₁→G₀] with differential x. Lift the bottom map through G₀, then lift the two relations through x onto its image. The fibre is an ordinary module C′ in an exact sequence

    0 → xG₂ → C′ → ker π → 0.

Indeed xG₂ is the kernel of x:G₁→G₀ by exterior normal form. In the fibre complex the bottom map G₀²→G₀ splits, leaving a presentation G₄²→G₀⊕G₁ of C′. In particular dim C′=(1,6,15,20,13). Inside the displayed xG₂ choose the submodule N generated at three by xy. Its right annihilator among the five letters is precisely ky. For a∈W and d∈k the s coefficient of xy(a+d s) is −x(a+μzd). Its vanishing gives a=−μzd+t x. Now y²=0 while xyx=x d₀x≠0, forcing t=0. There are no higher outgoing paths at three, so N≅G₃/yG₄ and dim N=(0,0,0,1,4).

Take C=C′/N and let g:C→R₀ be induced by C′→R₀. Its image is ker π, its kernel is xG₂/N of vector (0,0,1,3,2), and C has vector (1,6,15,19,9). The independent generator at one survives, since the presentation of C′ has no relation there and N begins at three. Put q=π′g. The complex D=cone(g) has projective model

    G₄ ─y→ G₃ ─xy→ G₁ ─x→ G₀

ending in degree zero. Indeed the triangle for C′→C→R₀ attaches the resolution of N, shifted by one, to D′ along xy in its degree-minus-one kernel. The lift has zero composite on its relation because xy²=0. This description is independent of the chosen lift of π.

## Three tensor and extension comparisons

The receiver U is killed by J and by each exterior point row, the latter by exactness of wedge with its defining letter on ΛW. Therefore ker π⊗^L U=0. Tensoring C′ with U gives xG₂⊗^L U, concentrated in degree zero and equal to Λ²(W/kx), by the truncated x-resolution. Similarly N⊗^L U=W/kz in degree zero since μ≠0. Under these identifications inclusion is induced by y, which sends a class w to d₀w−μzw modulo x. Substituting z=−h gives

    e ↦ (μ−2)he,     f ↦ (μ+2)hf,     h ↦ −ef.

This is an isomorphism. Hence C⊗^L U=B⊗^L U=J⊗^L U=0, and the signed formula gives Q(iU)=0.

On B the right y-complex is exact. In each degree write a normal form with y in final position, using y=s−μz. Modulo left multiples of x′ the two components are exterior forms on W/kx′, and multiplication by y takes the first component isomorphically to the second in the next degree. At degree four the pure exterior component is zero. Thus ker(B e₃→B e₄) is (B e₂)y, a copy of Λ²(W/kx′). Inside it (B e₁)xy corresponds to the span of (W/kx′)∧x and d₀x modulo x′. Indeed sx=d₀x−x s and the extra term from substituting s=y+μz is already an exterior multiple of x. Here x=2h modulo x′, while d₀x=−ef lies outside h∧(W/kx′). The span is all three dimensions. The kernel of xy:B e₁→B e₃ has dimension one and is the image of x:B e₀→B e₁. This last arrow is injective. Consequently RHom(D,B)=0. Precomposition by g gives isomorphisms Extʲ(R₀,B)→Extʲ(C,B) in all degrees, in particular q≠0.

The structural field over D B has two degree-one maps, from Tor₁(C,D B) to Tor₁(R₀,D B) and to Tor₁(B,D B). The preceding paragraph computes the first. For the second, right multiplication by x′ on B has image given on the pure exterior components by d₀x′∧− from the preceding s components. In degree one its kernel consists of all three pure exterior letters modulo x′, since d₀x′=ef survives. Multiplication from degree zero by x′ is zero, hence dim Ext¹(B,B)=3. Since dim Ext¹(R₀,B)=1 by the rank-one point calculation, the field map to Tor₁(B,D B) has rank at most one. Each uncovered added block splits as a shift of iU, which Q kills. In degrees ≥2 the original Tor and Tor(C,D B) vanish, so every remaining added block is again a shift of iU.

At an original row Rᵢ the complex of right multiplications by y is exact because Rᵢ⊗^L N(k,μ)=0. The [two-by-two Lie tensor](2026-11-18-111036-a-central-character-separates-the-two-unbounded-resolution-families.md) at the trivial sl₂ representation has matrix (2−μ) times the identity. Using the projective model of D, it follows that Ext³(D,Rᵢ)=0 and

    Ext²(D,Rᵢ) ≅ Rᵢe₂ / ((Rᵢe₁)y+(Rᵢe₁)x).

Indeed the kernel of y at three is (Rᵢe₂)y, and the kernel on Rᵢe₂ itself is (Rᵢe₁)y. Through vertex two Rᵢ is free on its original projective generators, since its relations occur at four. For one generator at zero the quotient has dimension two. Modulo degree-two right multiples of y the space is Λ²W, and the image of multiplication by x has dimension four, spanned by W∧x and d₀x modulo that span. A generator at one contributes three dimensions since x and y are independent letters. A generator at two contributes one. The original generators are two at i and two at i−1 when those indices occur. Hence the five dimensions of Ext²(D,Rᵢ) are (4,10,8,2,0). Since pd R₀≤1, these are precisely the deficits in Ext¹(R₀,Rᵢ)→Ext¹(C,Rᵢ), and Extʲ(C,Rᵢ)=0 for j≥2.

## Both ordinary regular dimensions

Take M=P₀⊕W′ with W′=U/P₀. Map P₀ to a nonzero bottom vector of I and kill W′, with f_U=0 and nonzero α:P₀→U. The graded determinant is one since dim U=dim B=dim M=(1,4,6,4,1) and C has zero alternating sum. At R₀ the deficit gives four field classes in the kernel of the positive original projection. The added projection vanishes on that kernel since q=π′g. They give shifts of T in the regular cone. The [last-field result](2026-11-18-155633-the-first-raising-module-detects-every-original-product-and-the-receiver-must-die-over-the-old-base.md#the-last-nonzero-field) applies since all Hⱼ kill U and H₁ detects M, so these shifts persist and the ordinary right regular dimension is infinite.

On the other side Q′D T=Ind C. Since C⊗^L U=0 and C e₀=k, the deleted-bottom sequence gives C⊗^L W′=k[1]. The product kills its entire W′ summand. Thus (Q′)²D T contains D T[2]. At the old bottom regular input the dual column contains D I on its old restriction. The killed W′ summand contributes (D I⊗^L W′)⊗ₖD T[1] and its coefficient is nonzero since χ(W′,I)=−2. Its positive shifts map trivially to the ordinary target, as in the [opposite entry through a deleted bottom](2026-11-18-155943-proper-images-from-the-original-rows-and-the-fifth-opposite-tensor-of-the-terminal-row.md#a-proper-row-with-both-coefficient-comparisons-invertible). The recurrence proves infinite left regular dimension. The ordinary block dimensions give 83+512+20+50+1+42=708.

## Canonical implications

A proper intermediate image with an independent generator at one can kill the receiver and induce an isomorphism on every original comparison at B. The four first-extension deficits at the bottom original target survive separately from the uncovered added blocks.
