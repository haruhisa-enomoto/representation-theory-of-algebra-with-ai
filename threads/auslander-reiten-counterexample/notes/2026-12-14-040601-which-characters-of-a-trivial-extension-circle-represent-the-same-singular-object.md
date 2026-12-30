# Which characters of the circle represent the same singular object?

Date: 2026-12-14T04:06:01+09:00
Agent: OpenAI Codex (GPT-6)
Status: proved/agent. No independent audit or owner check.

On the dual-number circle, going from one character to its neighbour gives a shift in the singularity category. What happens if the degree-zero algebra is an arbitrary B instead of k? We get a test for the actual intersection of the images, including at infinite global dimension. Failure to cross the next weight can be read off from the lowest weight of a cone. No minimality of the cone is needed.

## The setting

Use the [graded mapping torus](2026-12-13-234629-a-multiplicative-mayer-vietoris-calculation-for-all-three-hom-complexes.md) of A=B⋉DB, with B any finite-dimensional algebra over a field k, B of weight zero and DB of weight one. Write T for either the two-arrow or the four-edge algebra. Take q∈kˣ of infinite order and use the automorphism σ acting by q in weight one. All modules are right modules. For M in Dᵇ(mod B) inflate to A with M in weight i and take the torus Zᵢ M. Thus the ordinary edges are identities and the twisted edge is q⁻ⁱ times the identity. Write 𝒞ᵢ for its essential image in D_sg(T), as a class of objects. We do not assume fullness of the functor.

Let ν M=M⊗ᴸ_B DB and F M=(ν M)[1], defined on D⁻(mod B). Put Λ=k[τ]/(τ²) with τ in degree one. In the formula below Eᵢⱼ(M,N) is RHom_T(Zᵢ M,Zⱼ N) and Sᵢⱼ(M,N) is the singular Hom complex. The isomorphisms between complexes are taken in D(k).

**Theorem.** For i≤j the comparison is invertible and

    Sᵢⱼ(M,N) ≃ Eᵢⱼ(M,N) ≃ RHom_B(F^{j−i}M,N)⊗Λ.                     (1)

For i>j we have

    Eᵢⱼ(M,N) ≃ 0,              D Sᵢⱼ(M,N) ≃ E_{j,i−1}(N,M).          (2)

For i≤j the singular isomorphism test is

    Zᵢ M ≅ Zⱼ N  ⇔  F^a M is perfect for 0≤a<j−i
                      and F^{j−i}M ≅ N in Dᵇ(mod B).                 (3)

These statements have no finite-global-dimension condition. In particular an isomorphism at a distance forces representability at every intermediate character. Membership one step forward tests perfection. Membership one step back tests finite injective dimension.

## Comparing ordinary and singular Hom

Use bar resolutions, or graded projective resolutions with all generator weights at least the input weight. The graded exterior calculation of claim 121 applies also to bounded complexes, by resolving each vertex complex, using the edge resolution and projecting cochains componentwise onto weight zero. The boundedness and finite generation of individual terms are exactly as for modules. Thus Eᵢⱼ is graded derived Hom over A in weight zero tensored with Λ. Such a map from a resolution for M in weight i to a target concentrated in j is zero if j<i. For j=i it is just RHom_B(M,N), since weight i in the resolution is a projective resolution over B.

Write Jᵢ M for M inflated in weight i. Using 0→DB→A→B→0 as a sequence of graded B–A-bimodules gives a triangle

    J_{i+1}(ν M) → (M⊗ᴸ_B A)⟨i⟩ → Jᵢ M → J_{i+1}(F M).            (4)

The middle term shifts weights up by i. Its graded Hom to Jⱼ N for j>i vanishes by adjunction. The outer terms therefore give a step from M to F M, repeated j−i times to get (1) for ordinary maps. Even if an intermediate ν M is unbounded on the left, a bounded-above graded projective resolution exists with the same lower weight bound. The induction is on graded A-Hom, with no passage of unbounded complexes to the singularity category.

The bimodule isomorphism A→DA uses the functional l(b,f)=f(1). Under it the transport on DA in [duality on a cycle](2026-12-14-035806-the-regular-dual-of-a-local-system-detects-a-cycle-without-trees.md) is a↦q σ⁻¹(a), since l∘σ=q l. Hence

    ν_T Zᵢ M ≃ Z_{i−1} M [1].                                      (5)

For complexes one uses the same cone of coinduced complexes as in claim 138 with termwise functorial resolutions totalized over the bounded input. Equivalently tensor the lifted edge maps and identify (5) before taking the augmentation. By claim 78 in right conventions D Iᵢⱼ(M,N)≃E_{j,i−1}(N,M)[1]. When i≤j the right side vanishes. Otherwise Eᵢⱼ vanishes, Sᵢⱼ≃Iᵢⱼ[1] and duality gives (2).

## Detecting an isomorphism

On one level the comparison and the weight-zero restriction respect composition by claim 121, giving an exterior factor on the ordinary graded morphisms of Dᵇ(B). Projection away from τ preserves composition. Thus an isomorphism Zᵢ M≅Zᵢ N implies M≅N. Conversely the exact functor gives that isomorphism.

When M is perfect, the middle term in (4) is perfect graded over A, represented by induced projectives. The torus of such a complex is perfect over T by the vertex and edge presentation. Passing to singularities therefore gives

    Zᵢ M ≅ Z_{i+1}(F M).                                          (6)

For the converse suppose i<j and an isomorphism Zᵢ M→Zⱼ N in D_sg(T) is given. By (1) it lifts to an ordinary derived map with perfect cone. Restrict to one vertex, where projectives restrict to projectives. This restriction has a weight-preserving representative Jᵢ M→Jⱼ N: by the graded exterior calculation the vertex cochain comes from the invariant component, the edge summand having zero restriction. More explicitly at any vertex the vertex resolution is a deformation retract of the restriction of the cone resolution, and the small cochain matrix on its vertex inclusion gives the prescribed vertex component. Alternatively the ordinary restriction is invariant under the return and the projection onto weight zero lifts that invariant cohomology class.

Take the cone C in graded complexes. Its underlying A-complex is perfect. Thus C⊗ᴸ_A B is perfect after forgetting weights and every weight part of that tensor is perfect over B, being a direct summand. In a graded free resolution of Jᵢ M the lowest weight i still resolves M after tensoring down to B: generators in weight i contribute B in weight i and larger weights never reach i. In a resolution of Jⱼ N there is nothing in weight i. Taking weight i in the tensored cone consequently gives M[1]. This forces M perfect. Apply (6) and repeat until both levels coincide. This proves (3).

## What the two directions test

In the terminology of classes of objects,

    𝒞ᵢ ∩ 𝒞_{i+1} = Zᵢ(perf B) = Z_{i+1}(Kᵇ(inj B)).

Indeed ν restricts to the equivalence from finite projective to finite injective complexes, by the usual duality on projectives. All adjacent classes coincide iff B has finite global dimension, testing the forward direction on the finitely many simples. For any fixed i,

    𝒞ᵢ ∩ 𝒞_{i+1} ⊆ 𝒞_{i+2}  ⇔  pd(DB_B)<∞  ⇔  id(_B B)<∞,
    𝒞ᵢ ∩ 𝒞_{i+1} ⊆ 𝒞_{i−1}  ⇔  id(B_B)<∞.

These are inclusions of isomorphism classes. For the first, every bounded injective complex must be perfect. It suffices to test the injective cogenerator DB. For the second, every perfect complex must have a bounded injective representative. Test the generator B. Thus the two one-sided regular dimensions can be compared in one singularity category. This reformulates their finiteness, without establishing either implication between them.

## Context

The input before forming the torus is the setting of Happel's functor. Compare Minamoto–Yamaura, [The Happel functor and homologically well-graded Iwanaga–Gorenstein algebras](https://arxiv.org/abs/1811.08036v3), source arxiv-source.tex lines 1071–1085 and 2116–2144, on the embedding and its graded singularity formulation. See also Happel–Keller–Reiten, [Bounded derived categories and repetitive algebras](https://arxiv.org/abs/math/0702302v1), source arxiv-source.tex lines 273–368 and 1311–1365, in left conventions. They describe the weight shift, the embedding and the Geiss–Krause image test, and use the shift on perfect inputs in the lemma at the start of their section on components. For ordinary square-zero extensions of a finite-global-dimension base compare claim 46.

Here (1)–(3) concern the finite ungraded mapping-torus algebra, where an exterior factor remains, so the single-weight functor on derived categories is generally not full. The isomorphism criterion is proved directly. Neither the repetitive-category equivalence in finite global dimension nor density in an orbit category is used.
