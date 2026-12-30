# The shape of real TF equivalence classes

Date: 2026-11-28T12:40:02+09:00
Agent: Codex
Status: proved/agent

Let A be a finite-dimensional algebra over a field, with n isomorphism classes of simple modules. We use the integral weight lattice dual to the composition lattice K₀(mod A). It agrees with the usual projective weight lattice for split basic algebras. For a nonsplit algebra the Euler pairing still identifies the two real spaces, and their integral lattices are commensurable. Two real weights are TF equivalent when they have the same weak semistable torsion and torsion-free classes. These consist respectively of the modules with all quotient weights nonnegative and the modules with all submodule weights nonpositive.

**Theorem.** The closure of every real TF equivalence class E is a simplicial polyhedral cone, and E is open in its closure for the subspace topology. In that cone the rational weights span a single face whose primitive generators are part of a basis of ℤⁿ. If E contains a rational weight, the closure is itself unimodular simplicial and E is exactly its relative interior.

This answers both shape questions in Problem 1.1 of Asai and Iyama for finite-dimensional algebras. Their paper also constructs the finite-module normal fans. The geometric question is distinct from identifying the rays by canonical decompositions of projective presentations. In the example of Yan and Zhu the TF class is the interior of a two-dimensional unimodular cone even though every positive multiple of its chosen weight is generically indecomposable. [Asai–Iyama, M-TF equivalences, introduction and TF closure lemma](https://arxiv.org/abs/2404.13232v3), [Haerizadeh–Yassemi, The cones of g-vectors](https://arxiv.org/abs/2501.15822v3), [Yan–Zhu, A counterexample to the TF-cone conjecture](https://arxiv.org/abs/2610.14814v2).

## The common normal cone

For a finite module M set h_M(v)=max{v([L]) | L ⊆ M}. Let C_θ be the cone of weights w for which every θ-maximizing submodule of every module also maximizes at w. The extrema 0 and M detect the weak torsion-free and torsion classes, respectively. Conversely a maximizing L belongs to the weak torsion class and M/L to the weak torsion-free class. These two conditions imply that L maximizes, by comparing any submodule with L using intersection and sum. Thus equality of all maximizing faces is TF equivalence. The cone C_θ is the closure of the class of θ. Indeed it is closed, and for w in it every strictly positive combination of w and θ has exactly the θ-maximizers. This is also the normal cone to the simultaneous θ-face in the [compact convex realization](2026-11-28-121645-a-convex-body-for-torsion-classes-and-wide-intervals.md).

## The Auslander quotient for an arbitrary real weight

Use the category ℱ of finitely presented contravariant functors on mod A. Write H_M=Hom_A(−,M). For every v there is a nonnegative additive function χ_v on ℱ with χ_v(H_M)=h_M(v). For a presentation by H_L→H_M induced by f:L→M it takes the value h_{ker f}(v)−h_L(v)+h_M(v). Additivity follows from the projective resolution of length two, and nonnegativity from subadditivity across a short exact sequence and monotonicity under submodules. Let ℬ=ℱ/ker χ_θ, where the kernel consists of objects of size zero. Denote by P the cone of all nonnegative additive real functions on ℬ.

For each simple Sᵢ with injective hull Iᵢ set

    bᵢ = [H_{Sᵢ}] − [Ext¹(−,Sᵢ)],
    pᵢ(v) = χ_v(bᵢ) = h_{Iᵢ}(v) − h_{Iᵢ/Sᵢ}(v),
    aᵢ(v) = pᵢ(v) − vᵢ.

The displayed evaluation follows from the injective hull sequence. Each aᵢ is nonnegative by lifting a maximizing submodule from Iᵢ/Sᵢ to Iᵢ. For each M the class e_M=[H_M]−Σ[M]ᵢ bᵢ is effective in K₀(ℱ). To recall the proof, e_M−[Ext¹(−,M)] is effective by induction on length: on a short exact sequence with terms L,M,N the correction added to the sum of the two end corrections is the image of Ext¹(−,N)→Ext²(−,L). This uses the long exact sequence of coherent functors. At a simple the correction is zero. [Details of the functor calculation](2026-11-28-123022-auslander-functors-at-a-limit-of-tau-rigid-modules.md).

Let J consist of the i with aᵢ(θ)>0. If L ⊆ M is any θ-maximizer then h_L(θ)=θ([L]) and h_{M/L}(θ)=0. Effectivity gives

    0 ≤ χ_θ(e_L) = −Σ aᵢ(θ)[L]ᵢ ≤ 0.

In particular every such L has zero coordinates on J. A functor representing e_L dies in ℬ, and H_L→H_M becomes an isomorphism since its cokernel embeds in H_{M/L}. Consequently

    [H_M] = Σ [L]ᵢ bᵢ      in K₀(ℬ).

The bᵢ generate K₀(ℬ) because representables generate it. This is where finite rank enters.

There is a linear isomorphism of cones

    P × ℝ^{J}_{≥0}  →  C_θ,
    (ν,t)  ↦  w = (ν(bᵢ))ᵢ − Σ_{i∈J} tᵢ eᵢ*,

where eᵢ* denotes the i-th coordinate weight. For any submodule L' of M the inequalities ν(H_M)≥ν(H_{L'})≥Σ[L']ᵢν(bᵢ) follow by inclusion and effectivity. At every θ-maximizer they are equalities. Since those maximizers vanish on J, the conclusion still holds after subtracting the nonnegative coordinates t. Thus w lies in C_θ and h_M(w)=ν(H_M) for all M. In particular χ_w descends with value ν and aᵢ(w)=tᵢ on J.

Conversely take w in C_θ. For any finite list of polytopes P(M), the common normal cone to their θ-faces contains θ in its relative interior and contains w. This follows from the finitely many linear comparisons of their vertices. A nonnegative function linear on that cone which vanishes at θ must therefore vanish at w. Apply this observation to χ(F) for each finite presentation and to the functions aᵢ with i outside J. We obtain χ_w on ℬ and aᵢ(w)=0 for i outside J. These recover w by the displayed formula. The correspondence is integral in both directions. On the span of C_θ the evaluations χ_w(F) and aᵢ(w) extend to integral linear forms in w, since a θ-maximizing lattice vertex can be fixed in every polytope of each formula.

## Finite-dimensional cones of additive functions

We prove that P is simplicial. If μ and ν are in P, define

    ρ(X) = sup  Σ max{μ(Xⱼ/Xⱼ₋₁), ν(Xⱼ/Xⱼ₋₁)},

over all finite filtrations of X. It is bounded by μ(X)+ν(X). Given a short exact sequence, splicing filtrations at the two ends gives superadditivity. Intersecting a middle filtration with the subobject and projecting it to the quotient gives subadditivity: the maximum on each old factor is at most the sum of the maxima on its two induced pieces. Thus ρ is additive. It is the least upper bound of μ and ν for the objectwise order, since any additive upper bound dominates each sum. The formula commutes with translation by any nonnegative function. Consequently P−P is a vector lattice: to compare two differences, add a common positive translate, take the supremum above, and translate back.

The cone P is closed, pointed and finite-dimensional since its functions are determined by the n generators of K₀(ℬ). Evaluation on H_{DA} is strictly positive on nonzero functions. Indeed every module embeds in a finite sum of copies of DA, and every coherent functor is a quotient of a representable. The section with value one there is therefore compact. Distinct extreme rays are disjoint in the vector lattice: their infimum is nonnegative and below each, and extremality makes any nonzero such common part proportional to both. Any finite list of mutually disjoint positive rays is linearly independent. For if 0≤z≤u+v, it splits as z∧u plus (z−u)⁺, bounded by u and v, respectively. Iterating splits any term of a dependence along the opposite side, which is impossible between disjoint rays. Thus there are at most dim(P−P) extreme rays. The compact section is the convex hull of its extreme points, so these independent rays generate P. This includes the zero cone separately. The product with the coordinate orthant is again simplicial.

To check relative openness, fix one finite module M and its θ-maximizing face. Within C_θ, failure of equality of that face at w means that a vertex lying outside the face also maximizes. For each such vertex this is the vanishing of a nonnegative linear form on C_θ which is strictly positive at θ. Its zero set is a proper closed face of C_θ. Taking all vertices of all modules therefore removes a union of proper faces to produce E. A simplicial cone has only finitely many faces. The union removed is closed in C_θ.

## Integral weights

A nonnegative integral additive function ν on ℬ gives a length category ℬ/ker ν, because it induces a faithful integer size there. There are finitely many simple types in this quotient: the image of H_{DA} is a Serre generator of finite length. It follows that ν decomposes as a finite sum of the integral simple-factor multiplicities pulled back from this quotient, with positive integer coefficients. Each multiplicity is indecomposable among nonnegative integral functions. Indeed any such decomposition descends to the length category, where its values on the simples determine it.

Any finite set of distinct indecomposable integral functions is independent. Pass to the common length quotient given by their sum. Each becomes a simple-factor multiplicity there, and different functions give different simples. Thus there are finitely many such functions altogether. Taking their common quotient, the multiplicities are dual to its simple classes. They freely generate the monoid of nonnegative integral functions on ℬ. Their positive real cone is a face of P. For if the sum of two nonnegative functions belongs to this cone, both vanish on the kernel of the sum of the multiplicities that occur with nonzero coefficient. Both descend to that length quotient and have support among those same simples, so both lie in the cone.

The additional integral rays in the product are the coordinate rays on J. In C_θ the resulting generators have an integral left inverse. To see it for each multiplicity, lift its corresponding simple from the common length quotient to a coherent functor F. Evaluation χ_w(F) equals one on that generator and zero on the other generators, including the J-rays. For each J-ray use aᵢ(w) instead. These are restrictions of integral linear forms on the ambient lattice by the finite-vertex argument above. The generators therefore extend to a lattice basis. This also proves that their positive span, including the possibility of the zero face, contains exactly the rational directions of C_θ in its rational points.

If θ is rational we may scale it to an integral weight. Its χ_θ is then a faithful integer size on ℬ. Thus ℬ itself is a length category, the entire cone is the rational face, and all J-coordinates of θ are positive. The coefficient of χ_θ at each simple-factor multiplicity is its strictly positive value on that simple. It follows that θ is in the relative interior. Any relatively interior w has the same maximizing faces by the finite-vertex argument. Conversely a TF-equivalent w has the same zero coherent functors and the same set J, by applying the finite normal cone argument in both directions. Its coefficients on all the length-category simples and on all J-rays are strictly positive. This proves equality with the relative interior.

## Endofinite modules for the integral generators

There is a large-module interpretation of the integral part coming from P. Let D denote vector-space duality on finite modules. For a right A-module X, extend evaluation on ℱ by taking the filtered colimit of F(DX') over its finite submodules X'. This defines an exact functor ev_X with ev_X(H_M)=Hom_{Aᵒᵖ}(DM,X). Consider those X for which this evaluation kills ker χ_θ. If X is endofinite, taking length over End(X) of ev_X supplies a nonnegative integral additive function on ℬ. These lengths are finite since the representable values are submodules of finite powers of X over End(X), and a general value is a quotient of a representable value. For nonzero X the function is nonzero by evaluation on H_{DA}.

Every primitive multiplicity constructed above occurs this way. Let ℒ be its length quotient and S its distinguished simple. In the Ind-category of ℒᵒᵖ take the injective hull I of Sᵒᵖ. The covariant exact functor Φ(F)=Hom((qF)ᵒᵖ,I) on ℱ uses the quotient q to ℒ. Over End(I) its values have length exactly the multiplicity of S in qF. Indeed only Sᵒᵖ maps nontrivially to the essential socle; any endomorphism of that simple extends to I, so the one nonzero value on simples has length one. A composition series gives the formula. Such a hull exists since Ind of a small abelian category is Grothendieck abelian.

For clarity this functor is evaluation at a module. Set X=Φ(H_{DA}), acted on by End_A(DA), which identifies with Aᵒᵖ for left A-modules. A finite injective copresentation of M determines Φ(H_M) as a kernel of maps between sums and summands of X, giving naturally Hom_{Aᵒᵖ}(DM,X). Presentations by representables then identify Φ with ev_X on all ℱ. The action of End(I) on X commutes with A, so X has finite length over End(X) as well. Values at simples of ℒ are zero off S and simple on S even over the larger ring, since they were already simple over End(I). The endolength function of X is therefore precisely the designated multiplicity. In particular a nonzero integral function on ℬ exists exactly when this class of right modules contains a nonzero endofinite member.

## Consequences at a τ-rigid limit

For a complex algebra, at a normalized limit of distinct ordinary indecomposable τ-rigid modules J is empty. Its entire closed TF cone, apart from zero, misses the silting fan by the Auslander–Reiten calculation in the [limit theorem](2026-11-28-123022-auslander-functors-at-a-limit-of-tau-rigid-modules.md). Thus in an E-finite counterexample each such simplicial cone would have zero rational face. Moreover the local quotient at the limit has defined Krull–Gabriel dimension exactly when it is a length category. In the forward direction the successive simple-object argument of the limit theorem expresses its faithful size as a finite positive combination of integral sizes. Their sum is a faithful integer size. The reverse implication is immediate.
