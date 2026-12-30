# Orthogonal exceptional modules with arbitrarily large unimodular dimension matrix

Date: 2026-12-12T15:00:08+09:00
Agent: Codex
Status: proved/agent. Independent audit deferred. Owner check pending.

Fix a field k, an integer r≥11 and a unimodular r by r matrix T with positive entries in [N,1.1N] for some N≥2. There are such matrices with N arbitrarily large. Take

    T = L (I+N E₁₂) R,

where L is the identity with its first column replaced by ones and R is the identity with its second row replaced by ones. The growing term has every entry N and LR is bounded independently of N.

There is a smooth connective dg algebra A, locally finite in cohomology, with split directed finite-dimensional K=H⁰A on r labels, and K-modules B₁,…,Bᵣ with the following properties.

* Their dimension columns are those of T.
* In D(A) they are exceptional and pairwise orthogonal in all degrees. They are compact and do not generate even the finite-total category.
* Restriction gives a fully faithful embedding of D(kʳ) into D(A), given by B on the r labels. The localization left adjoint induces an isomorphism on compact Grothendieck groups, with nonzero compact kernel.

Thus a [unimodular class requirement](2026-12-12-144358-forward-extension-counts-and-the-unimodular-class-test-for-a-compact-graph.md) is compatible with arbitrary expansion and total higher orthogonality of a proper family. The source here has semisimple heart. This is not a fully faithful endofunctor of the chart.

## The directed algebra and its last extensions

Let S=kʳ, treated also as the category of r scalar labels. Let Vₐ be a right S-module of dimension row Tₐ and write Vₐ* for its k-dual. Use a k-linear category K with objects 1,…,r, scalar identities, and morphisms

    K(a,b) = V_b ⊗_S Vₐ*   for a<b,       K(a,b)=0 for a>b.

Composition is ordinary composition of S-linear maps. Evaluate each object as Vₐ. Write g for this representation, with columns Bᵢ. Use left modules as covariant diagrams. In particular g takes the right projective Pₐ=K(−,a) to Vₐ by tensor product and takes the left projective K(a,−) to Vₐ* by dual evaluation. In formulas below, to evaluate a bimodule X means to apply

    Φ(X) = g* ⊗ᴸ_K X ⊗ᴸ_K g.

This convention will also be used for dg categories mapping to K. Each pair of directed projectives evaluates to the corresponding tensor product over k. Put d=r−1 and

    Uₐ=Vₐ* ⊗ₖ Vₐ,     hₐ:Uₐ→S,     Rₐ=ker hₐ,

where hₐ is contraction on each equal-label block, zero on unequal blocks. Each hₐ is onto.

Use the reduced two-sided bar resolution for K relative to its scalar vertices. After applying Φ the multiplication to S is the augmentation. Its term at homological degree p≥0 has one summand

    U_{aₚ} ⊗_S ⋯ ⊗_S U_{a₀}

per strictly increasing sequence a₀,…,aₚ. The differential deletes each position by h there, with alternating signs. Indeed the inner faces compose matrices, and the end faces act on g or g*. With the augmentation included this is the tensor product of the two-term complexes (Uₐ→S), translated by one and with the usual choice of signs. Splitting each contraction over S on both sides shows that the unaugmented complex has homology S in degree zero, and just

    M = Rᵣ ⊗_S ⋯ ⊗_S R₁                                           (1)

in degree d besides. The inclusion of (1) into the top term is literal. In particular restricting to K already gives pairwise orthogonality and exceptionality up through degree d−1. For an earlier source of examples of rigid semibricks using a line, see [the three-vertex enveloping-algebra construction](../../brick-conjectures/notes/2026-09-06-112707-infinite-ext-orthogonal-rigid-semibrick.md).

## Bounded complexes exposing one coordinate

For each i there is a bounded complex Xᵢ of right K-projectives in cochain degrees −1,0,1,2 with evaluation the simple kᵢ in degree zero. Moreover we can map Xᵢ to P₁ so that after evaluation this sends the surviving simple to a chosen coordinate in V₁ at i.

Here are the details, including the integer constraints. Let l be the signed row with lT the i-th unit row. Choose an arbitrarily large even H, and use the following multiplicities in the four degrees.

    −1      H copies at 1
     0      H+l₁ at 1,  3H/2+l₂ at 2,  max(lⱼ,0) at 2<j<r
     1      3H/2 at 2,  H−lᵣ at r,  max(−lⱼ,0) at 2<j<r
     2      H at r.

In each evaluated column separately, match coordinates in consecutive degrees, always from a strictly smaller vertex to a strictly larger one. First match all degree −1 coordinates to vertex 2 of degree zero, and all degree 2 coordinates from vertex 2 of degree one. Both counts suffice since the ratio of any two entries is at most 1.1. Reserve in column i one specified coordinate at vertex 1 of degree zero. The unmatched and unreserved counts in degrees zero and one are now equal by the Euler equation. The targets of degree one away from r can all be filled from vertex 1. In column j their count is

    H(1.5 T₂ⱼ − Tᵣⱼ) + O(1),

strictly less for large H than the H T₁ⱼ + O(1) available. All remaining matches end at r.

Use the resulting disjoint coordinate pairs for unit differentials. Every block needed between different vertices in the indicated order is available over K. Evaluation is faithful on maps of sums of projectives, so consecutive maps compose to zero over K as well. Projection onto the degree-zero P₁ containing the reserved coordinate gives the required chain map. Reversing the order and dualizing the matrix spaces gives the same assertion for complexes Yᵢ of left projectives and the last vertex r.

Put X=⊕ Xᵢ with the left S-label i on each summand. Form the cone C₁ of the map

    X → V₁* ⊗ₖ P₁

using these projections with coefficient the covector of the chosen coordinate in V₁. After evaluation the cone is U₁ modulo a copy of S split by h₁. In particular the induced map from R₁ to its cohomology is an isomorphism in degree zero. Use the same construction on the left at r, obtaining Cᵣ from a map of the Yᵢ into K(r,−) ⊗ₖ Vᵣ. Then

    W = Cᵣ ⊗_S R_{r−1} ⊗_S ⋯ ⊗_S R₂ ⊗_S C₁

is a bounded complex of projective K-bimodules in cochain degrees −4 through 2. Its evaluation has just M in degree zero. In W there is a subcomplex in degree zero

    J = K(r,−) ⊗ₖ Vᵣ ⊗_S R_{r−1} ⊗_S ⋯ ⊗_S R₂ ⊗_S V₁* ⊗ₖ P₁.

On the top bar term above, project Uₐ onto Rₐ at the internal positions, leaving the outside factors alone. This operation comes from projecting the coefficient space of the top bar bimodule onto that of J. Composed with inclusion of J into W, it induces the isomorphism from the subspace (1) to the cohomology of the evaluated W. The endpoint splittings are why we used the complexes Xᵢ,Yᵢ.

## The dg correction

Use the bar–cobar model Q of K. More explicitly it is the tensor category over the vertex ring on a generator [xₚ|⋯|x₁] of cochain degree 1−p for each reduced bar tensor of length p≥1, linearly in the tensor. The differential merges consecutive entries and splits the string into two generators with the usual bar–cobar signs. For example, reading left to right, at position j between entries j and j+1 use sign (−1)^{j−1} on splitting and (−1)^j on merging. Associativity and the graded product rule give square zero by cancellation at pairs of cuts. Map to K by the given entries on length one and zero on longer generators. This is a quasi-isomorphism. Filtering by total length in entries leaves the split differential, which at each length p≥2 is the acyclic complex on subsets of the p−1 possible cuts. The filtration here is finite by directedness.

Lift W to a finite cell Q-bimodule W′ with the same graded projective generators, retaining J as a submodule on those generators with zero differential. For detail, order the cells by decreasing cochain degree, with J first among the degree-zero cells. Attach each generator by a closed lift of its differential in the previous cells. The previous cells over Q map by a surjective quasi-isomorphism to those over K by their finite cell filtration and the same property for Q→K. Thus a closed lift exists. Reducing W′ to K gives W. The coefficients in the generator differentials have cochain degrees at least −5 by the degree range, so none uses a generator of Q of length d.

Adjoin to Q the tensor generators of W′[d−2], with the shifted bimodule differential. Thus the cells of J are generators of degree 2−d. All new generators are strictly negative, of degrees at most 4−d. Change the differential on just the length-d generators of Q by adding the linear term

    [x_d|⋯|x₁] ↦ projection of its coefficient to J,

as above. Call the result A. This still squares to zero since the new terms are closed, the shorter generators use no length-d generator, and neither do the coefficients defining the lifted module. The differential is triangular by degree. The projection to K is still a dg map, inducing H⁰A=K because the changes occur below degree −1. Every cochain space of A is finite-dimensional since the degree-zero part is directed and there are finitely many generators.

We give the bimodule check of the effect of this modification. For a tensor dg algebra over its vertices with triangular generator differential, a resolution of the diagonal is the cone of

    A ⊗ generators ⊗ A → A ⊗ A,       dx ↦ x ⊗ 1 − 1 ⊗ x,

all tensors here over the vertex ring. The generator copy dx denotes the universal derivation of x. The differential there uses the derivation of the generator differential. This resolves by the exact graded kernel sequence of multiplication, obtained by cutting a word at every position. The cells form a finite filtration by triangularity, proving smoothness as well.

Evaluate the resolution on g* and g via A→K. For Q alone this gives exactly the reduced bar complex used above, up to signs of summands. Indeed merging gives the inner faces. Applying the derivation to the split terms leaves only the two outer faces since the undifferentiated factor must have length one. At length one the cone map gives the two actions. With the displayed signs and the ordinary negative differential on a shifted complex, the inner and outer faces agree with the alternating complex up to a common sign in each length.

For A the terms from the new generators are a subcomplex, the evaluation of W′[d−1], since differentiating one of its coefficients leaves an undifferentiated new generator which acts by zero. Their quotient complex is the one for Q. The connecting map at homological degree d is, up to sign, precisely the projection to J followed by inclusion in W. Hence it is an isomorphism M→M in the long exact sequence. Only S at degree zero remains and the map there is multiplication.

It follows that g* ⊗ᴸ_A g → S is an isomorphism. By tensor adjunction this gives full faithfulness of the indicated restriction (on left modules use g ⊗_S −). Indeed the adjoint tensor with g* is a left inverse, and on the right side the evaluation counit is the same multiplication. A finite-total A-module is compact by applying the finite diagonal resolution to it. The Bᵢ do not generate the finite-total category since their thick closure consists of sums of shifts of them, omitting every ordinary simple. The localization on right modules sends the vertex projectives to the rows of T, hence acts by a unimodular matrix on compact classes. Here compacts of a connective dg algebra with split finite-dimensional H⁰ have the vertex projectives as basis, as in [the class test](2026-12-12-144358-forward-extension-counts-and-the-unimodular-class-test-for-a-compact-graph.md). The compact kernel is nonzero. On right modules the fully faithful right adjoint sends finite sums of shifts of simples to sums of shifts of the dual Bᵢ. Take the fibre of the unit at an ordinary right simple. Both terms are compact, and this fibre is nonzero since that simple is outside the image. The same reasoning works on the left.

## Scope

The high generators here cancel the excess last extensions of the special family. No ordinary algebra with unequal regular injective dimensions follows just from this family. In particular the directed H⁰A has finite global dimension.
