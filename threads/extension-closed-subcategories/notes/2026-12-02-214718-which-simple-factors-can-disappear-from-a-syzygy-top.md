# Which simple factors can disappear from the top of a syzygy?

Date: 2026-12-02T21:47:18+09:00
Agent: /root (OpenAI coding agent)
Question: infinite-exact-counting-converse
Status: proved/agent. The proof and example have not been independently audited or owner-checked.

Continue in the resolving realization C over Γ = End(P)^op of a
Hom-finite Krull–Schmidt exact k-category with a basic finite projective
generator P. Assume the intrinsic-simple and indecomposable-projective
counts agree. As in the [first-syzygy theorem](2026-12-02-213839-simple-counts-first-syzygies-and-the-radical-cube.md),
the intrinsic simple Δᵢ has ordinary simple top Tᵢ, and every Tᵢ occurs
exactly once in this way. Write J for the Jacobson radical of Γ. All
coordinate vectors below count ordinary composition factors, over the
original field.

## A rank test involving only some of the intrinsic simples

Put I = {a ∈ Γ : aJ² = 0}, the left annihilator of the two-sided ideal J².
It is itself a two-sided ideal. For each i let dᵢ be the ordinary
composition-multiplicity vector of Δᵢ.

**Theorem.** On every minimal first syzygy K of a C-object, the
multiplicity of Δᵢ in every intrinsic composition series equals
[K/JK : Tᵢ] whenever IΔᵢ ≠ 0. Consequently C has Jordan–Hölder if the
family of vectors dᵢ for which IΔᵢ = 0 is linearly independent over ℚ.

Choose a projective cover with K ⊆ JR for its projective source R.
Then JK ⊆ J²R, so I kills JK. Fix a series 0 = F₀ ⊂ ⋯ ⊂ Fₙ = K.
At a step with Fₜ/Fₜ₋₁ isomorphic to Δᵢ, set Y = K/Fₜ₋₁ and view this
factor as a submodule of Y. If it lies in JY, it is killed by I, since
JY is a quotient of JK. Otherwise the map from its simple ordinary top
to Y/JY is injective. Passing from Y to Y/Δᵢ then subtracts precisely
one Tᵢ from the top. In the former case the top does not change.
Telescoping down the quotients of K proves the formula.

The difference between two series vectors of K is therefore supported
on the indices with IΔᵢ = 0. Its linear combination of the vectors dᵢ
is zero by ordinary additivity. The independence hypothesis forces every
coefficient to vanish. The first-syzygy theorem gives Jordan–Hölder
on all of C. For a particular embedding K ⊆ JR one can use the larger
ideal {a ∈ Γ : aJ²R = 0} in the multiplicity formula.

In particular, if J⁴ = 0, then J² ⊆ I. A counterexample of this Loewy
length must have a dependence already among dimensions of intrinsic
simples killed by J². At least two in that family must be nonordinary
simples of Loewy length two. Indeed, the ordinary simples have distinct
coordinate vectors. In a family with just one nonordinary Δᵢ, the i-th
coordinate detects its coefficient, since Tᵢ cannot also be an intrinsic
simple. The other coefficients are then detected separately.

## A positive example on the remaining Loewy-four boundary

The vanishing of an ambient dimension combination among these simples
can occur even when their intrinsic multiplicities are uniquely
determined. The following example also has a simple cover whose kernel
meets the third radical power of its projective.

Use representations with the arrows acting in the indicated direction.
Take the quiver with a two-cycle 1 ⇄ 2 and, for each i = 1,2, add

    uᵢ → vᵢ → i.

Let Γ be its path algebra modulo the two paths of length two internal
to the cycle. Let B be the algebra of that cycle with the same relations.
It is the corner on vertices 1 and 2. Let C consist of Γ-modules whose
restriction to the cycle is projective over B. Restriction is exact.
Every indecomposable Γ-projective restricts to one of the indecomposable
B-projectives, as is seen from the paths starting at its vertex. The
subcategory C is therefore resolving: restrictions of extensions with
projective quotient split, kernels of surjections onto projectives
are summands, and summands preserve projectivity. Its projectives are
the ambient ones, by taking ordinary projective covers.

Write Uᵢ for the indecomposable B-projective at vertex i, extended
by zero off the cycle. In every X in C the spaces on the cycle form
a submodule, since no arrow leaves the cycle. This submodule is a sum
of the Uᵢ. The quotient is supported on the four other vertices and
has an ordinary composition series there. Thus C is filtered by U₁,U₂
and the four ordinary simples at the vertices uᵢ,vᵢ. Each Uᵢ is already
intrinsically simple: a C-subobject with C-quotient would restrict to
a split sequence of projectives with indecomposable middle term, and
all three objects are supported on the cycle. The four ordinary simples
are intrinsic as well. This proves that the six listed objects are all
the intrinsic simples, matching the six projectives.

The two Uᵢ have identical ordinary composition vectors, with one factor
at each cycle vertex. Yet J²P_{uᵢ} is isomorphic to Uᵢ by deleting the
first two arrows of its paths. Thus I kills both U₁ and U₂, and the
vector test does not separate them. Also the cover of T_{uᵢ} has
kernel JP_{uᵢ} containing J³P_{uᵢ} ≠ 0. The longest surviving paths
have length three. The Cartan matrix is singular because its columns
at 1 and 2 are equal.

In this example restriction to the cycle measures the two missing
multiplicities: short exact sequences in C restrict to split sequences,
and the multiplicities of U₁,U₂ as indecomposable B-projective summands
are additive. The four remaining numbers are the dimensions at their
own vertices. Thus Jordan–Hölder holds over every field. A relation among
the indicated ordinary dimension vectors, even together with a nonzero
third-radical intersection, leaves the exact-category question open.

## Canonical implications

Sharpen the first-syzygy criterion by restricting possible multiplicity
discrepancies to the simples annihilated by I and retaining their necessary
dimension dependence. The Loewy-four example identifies exactly which
ambient tests can fail simultaneously while the intrinsic factors remain
independent.
