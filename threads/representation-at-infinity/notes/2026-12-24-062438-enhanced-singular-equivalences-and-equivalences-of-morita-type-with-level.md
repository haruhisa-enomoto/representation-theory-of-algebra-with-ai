# Enhanced singular equivalences and equivalences of Morita type with level

Date: 2026-12-24T06:24:38+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let A,B be finite-dimensional algebras over a field k. Use the
natural dg singularity categories 𝒮_A,𝒮_B on finite left modules.
Stable isomorphism means isomorphism modulo projectives.

## 1. The equivalence criterion

**Theorem.** Suppose A/rad A and B/rad B are separable over k.
The following conditions are equivalent.

1. 𝒮_A and 𝒮_B are equivalent in the localization of k-linear
   dg categories at quasi-equivalences.
2. There exist a finite B-A-bimodule U and a finite A-B-bimodule V,
   each projective over each side separately, and an integer l≥0
   such that stably over the respective enveloping algebras

       V⊗_B U ≅ Ω_{Aᵉ}^l A,            U⊗_A V ≅ Ω_{Bᵉ}^l B.            (1)

3. 𝒮_{Aᵒᵖ} and 𝒮_{Bᵒᵖ} are equivalent as in 1.

Condition 2 is [Wang's singular equivalence of Morita type with
level](https://arxiv.org/abs/1410.3140v1), arxiv-source.tex lines
228–243, with finite-dimensional bimodules. We use the same
equations also in finite global dimension. Moreover **any given**
equivalence in 1 is tensor by such a U followed by a shift, as
a quasi-functor.

We use the [bimodule description](2026-12-24-062320-quasi-functors-to-a-singularity-category-are-represented-by-bimodules.md) with the notation
K(B,A) there. For 1 choose inverse quasi-functors and take their
kernels U[m],V[n] with m,n≥0 and the separate projectivities.
Composition is tensor product. The diagonal represents the
identity. Full faithfulness for A,A and B,B gives

    (V⊗_B U)[m+n] ≅ A          in D_sg(Aᵉ),
    (U⊗_A V)[m+n] ≅ B          in D_sg(Bᵉ).

By [maps on tails](2026-12-24-062320-quasi-functors-to-a-singularity-category-are-represented-by-bimodules.md#1-maps-on-tails-of-projective-resolutions),
for some common t≥0 we have stable isomorphisms

    Ω_{Aᵉ}^t(V⊗_B U) ≅ Ω_{Aᵉ}^{t+m+n} A,
    Ω_{Bᵉ}^t(U⊗_A V) ≅ Ω_{Bᵉ}^{t+m+n} B.

Replace U by its t-th syzygy over B⊗Aᵒᵖ. This is still projective
on each side since each defining sequence splits there. Tensoring
the bimodule resolution with V on either side preserves exactness
and gives projective bimodule terms. For example V⊗_B(B⊗ₖ A)
is Aᵉ-projective since V is projective on the left. Thus the same
replacement works in both equations, giving (1) with l=t+m+n.
Compensating by replacing m by m+t keeps the prescribed
quasi-functor.

Conversely (1) gives isomorphisms of the two composites with
the shifts [−l] of the diagonals in the respective singularity
categories of bimodules. The tensor construction in Section 2
of the cited note, valid over any field, gives inverse enhanced
equivalences after shifting one functor by l. Thus 2 implies 1
without separability. The equations are symmetric upon passing
to opposites and interchanging the bimodules, proving the
equivalence with 3.

## 2. Transposition and the growth estimates

More generally the equivalence with K(B,A) gives

    rep(𝒮_A,𝒮_B) ≃ rep(𝒮_{Bᵒᵖ},𝒮_{Aᵒᵖ}).

Indeed turn a B-A-bimodule into an Aᵒᵖ-Bᵒᵖ-bimodule. This
operation preserves morphisms and reverses the order of the
tensor factors, with the graded switch for complexes. For U[m]
on the left the opposite operation on right modules is

    X ↦ (X⊗_B U)[m].

Consequently for enhanced equivalence **both** sides retain all
the [right-hand invariants](2026-12-24-061719-what-the-enhanced-left-singularity-category-remembers-about-all-right-resolutions.md) there, including the eight
tests and growth laws on modules of finite projective dimension.
This assertion compares like sides of A and B. It does not
assert equality between the two sides of one algebra.

Here is a direct module version. Take U,V,l as in (1). For
right B-modules one can take W_X=X⊗_B U in the uniform comparison

    |Ω_B^{n+l+1} X| ≤ C |Ω_A^n W_X|,           |Ω_A^n W_X| ≤ C |Ω_B^n X|.

Indeed an exact functor given by tensoring with U sends projectives
to projectives, and a minimal resolution splits off any projective
resolution up to contractible summands. Thus Ω_A^n W_X is a
summand of (Ω_B^n X)⊗_B U, giving the second estimate. The same
argument on V gives the upper bound for Ω_B^n(W_X⊗_A V) in
terms of Ω_A^n W_X. But W_X⊗_A V is stably Ω_B^l X by (1):
tensor a resolution of the diagonal on the left by X, which
preserves exactness by splitting there and takes free bimodules
to projectives. One further syzygy turns stable isomorphism
into ordinary isomorphism, proving the first estimate by the
linear bound on projective covers. These arguments also apply
to arbitrary modules with cardinal dimensions.

The separability assumption is meaningful for the equivalence
criterion. For L/k as in [the inseparable example](2026-12-24-062320-quasi-functors-to-a-singularity-category-are-represented-by-bimodules.md#6-a-boundary-case),
k and L both have zero singularity categories. Any candidate
in (1) would give a projective L-bimodule on the side tensoring
over k, whereas no bimodule syzygy of the diagonal L is
projective.
