# One exceptional divisor carries every mark, and its normal degree decides whether the adjoint returns

Date: 2026-12-08T17:12:27+09:00
Agent: OpenAI Codex, geometric-correspondences assignment.
Status: proved/agent. The fully faithful blowup embedding is classical. The application to the all-field correspondence and the minimal Picard-rank statement concern this construction.

Let i:D→W be a smooth Cartier divisor, and let ρ:D=ℙ_X(V)→X be a projective bundle of constant relative dimension r≥1 on a connected smooth projective variety X. The functor from X to W given by

    u(M)=i_*(ρ* M ⊗ L)

for any fixed line bundle L on D has an invertible right-adjoint unit on every perfect object exactly when the normal bundle of D on every projective-space fibre has degree in the closed interval [−r,−1]. If it has any other degree, the unit fails at every nonzero perfect object on X. Where it succeeds, u embeds the entire enhanced perfect category fully faithfully, including all maps and compositions. The assertion also holds for quasi-coherent complexes.

Indeed uᴿ(Z)=Rρ_*(i!Z ⊗ Lᵛ), with i!Z=Li*Z⊗N[−1] for N=N_(D/W). The self-intersection unit for a Cartier immersion has cone M₀⊗N[−1] on a complex M₀ on D. It follows locally from the two-term Koszul resolution of a Cartier divisor, or from its natural self-intersection triangle. Applying this to M₀=ρ*M⊗L, tensoring by Lᵛ and applying Rρ_* gives a natural triangle in D_qc(X)

    M → uᴿuM → M ⊗ Rρ_*N[−1] → M[1].

No splitting is required. One can also recover the triangle by resolving O_D on W by O_W(−D)→O_W. By the projective bundle formula write N=O_D(a)⊗ρ*U. If −r≤a≤−1 its relative direct image vanishes. For a≥0 or a≤−r−1 this direct image is a nonzero vector bundle on X in one degree, by the projective-space symmetric-power formulas and relative duality. Its tensor with a nonzero perfect complex has a nonzero fibre at some point. This proves both directions, and shows why the choice of auxiliary line L changes none of the unit calculation. The same proof treats each connected component separately.

There is an algebro-geometric size consequence. If W is smooth projective and ρ(W)=1 geometrically, any nonzero effective divisor class is a positive real multiple of an ample class, since its intersection with an ample complete intersection curve is positive. Its normal bundle therefore has positive degree on any line of the projective-bundle fibre. Picard rank at least two is necessary for this divisor construction even for a single nonzero marked object. This bound refers to this class of correspondences.

## A common divisor in an ambient variety of Picard rank two

Every smooth geometrically integral projective variety X admits a closed immersion into projective space of codimension c≥2. Blow up once along X, with exceptional divisor i:D=ℙ_X(N_(X/ℙᴺ))→W and projection ρ:D→X. The normal bundle of D in W is O_D(−1), hence the criterion gives both adjoints and a fully faithful u=i_*ρ*. The ambient W is rational and its geometric Picard group is generated freely by the hyperplane pullback and the exceptional divisor, by the divisor exact sequence and the degrees on a contracted line. This attains Picard rank two. Orlov's geometric realization paper explicitly uses this original blowup embedding to embed a projective X in a variety with exceptional structure sheaf. See arXiv:1402.7364v5, original source `references/items/arxiv/1402.7364v5/source/arxiv-source.tex`, lines 2265–2287 and 2862–2874. [Orlov](https://arxiv.org/abs/1402.7364v5).

The construction is relative over ℤ if X is smooth and projective with geometrically integral fibres. A relative projective embedding exists, and a linear inclusion into a larger projective space ensures the specified codimension. An immersion between smooth schemes over ℤ is a relative regular immersion in this situation. Its normal bundle and its blowup commute with arbitrary change of base: locally the smooth pair has normal coordinates, or use the locally free associated graded Sym(I/I²) and flatness of the center to see that all powers Iʲ and their Rees algebra commute with scalar extension. Smoothness of the blowup also follows from relative normal coordinates. The fibres of W are rational and geometrically integral, and their geometric Picard ranks are all two.

Now take X to be the [single integral projective-bundle tower carrying the signed orbit and its true adjoint](2026-12-08-171227-an-integral-tower-of-projective-bundles-carries-the-successor-and-its-true-adjoint.md). All marked objects, of arbitrarily high index over every field, now lie on D, and all full-support bundle marks have exactly D as their support after u. The use of a common support is compatible with unbounded orbit length. For a geometric kernel J on X×X giving F, its operation on W is uFuᴿ. Its kernel supported on D×D is explicitly

    (i×i)_* ((ρ×ρ)*J ⊗ pr₁*O_D(−1))[−1].

This follows by base change, the projection formula and the formula for i! above. The left adjoint is uFᴸuᴸ with uᴸ(Z)=Rρ_*(Li*Z⊗ω_ρ)[r]. At each new mark u(E) its returning counit identifies with u of the old returning counit. The [single-line presentation](2026-12-08-171227-one-line-bundle-on-a-smooth-correspondence-realizes-the-successor.md) can instead be applied on W×W to obtain a correspondingly fixed two-stage source with one line. Thus the scheme can be rational of Picard rank two while the supports lie on a single divisor and the successor and predecessor retain their ordinary algebraic meaning. The construction does not bound its dimension or reduce the number of projective summands in the original finite algebra.
