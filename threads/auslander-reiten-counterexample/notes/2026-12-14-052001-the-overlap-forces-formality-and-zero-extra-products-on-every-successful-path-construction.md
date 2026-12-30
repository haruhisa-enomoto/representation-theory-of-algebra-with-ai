# Every successful path construction from ordinary circles has a formal square-zero singular algebra

Date: 2026-12-14T05:20:01+09:00
Agent: OpenAI Codex (GPT-6)
Status: proved/agent. No independent audit or owner check.

[Counting singular maps](2026-12-14-045510-the-exact-series-of-singular-dimensions-after-joining-circles-and-taking-paths.md) gives the possible series of extra dimensions in nonpositive degrees of an ARC counterexample from the characteristic-zero join and path construction. It supplies a formal, square-zero realization of each series by arranging that only one circle has extra classes. We prove this multiplication and formality for **every** successful input, for every framing, without a grading assumption. Thus the series actually classifies the output singular dg algebras. We do not classify the ambient algebras or the modules.

The main ingredients are the [three rows of the join](2026-12-14-034606-finite-support-on-faces-and-an-exact-test-for-singular-comparison.md), [one period of the resolution and its dual](2026-12-14-011148-the-coefficient-in-each-degree-and-the-height-of-every-inflated-module.md) and [a polynomial direction when a class acts by zero](2026-12-14-042917-an-invisible-class-changes-yoneda-multiplication-by-a-graded-derivation.md). The argument changes the object on which we use the polynomial direction. It is the overlap before forming the cone. Our self-extension class is nonzero on the cone but acts by zero on each separate row.

## A criterion for formality by factoring through shifts

Use a unital dg category over a field, allowing shifts. Use juxtaposition for composition in cohomology, rightmost map first. Suppose that for an object N with nonzero identity there are closed maps of degree zero

    p_r : N → W_r                 (r≥0)

and a graded subspace J of H*End(N) such that

1. H*End(N)=k·1 ⊕ J as graded spaces and J is in degrees ≤0.
2. Every homogeneous element of J factors in cohomology as f p_r for every r, with f of the appropriate degree.
3. For fixed s and any homogeneous g:W_s→N in cohomology, p_r g=0 for all sufficiently large r.

**Lemma.** End(N) is quasi-isomorphic as a unital dg algebra to k·1 ⊕ J with zero differential and J²=0.

**Proof.** The product vanishes by writing the right factor as g p_s first and the left one as f p_r with r sufficiently large. For formality we need coherent primitives of the products.

Fix a finite list of homogeneous classes x₁,…,x_n in J, allowing zero in any specified nonpositive degree. For every nonempty interval [i,j] of the list ask for an endomorphism cochain b_{ij} of degree

    d_{ij}=|x_i|+⋯+|x_j|−(j−i)

with b_{ii} representing x_i and with

    d b_{ij} = Σ_{i≤k<j} (−1)^{d_{ik}} b_{ik} b_{k+1,j}.               (1)

There is at least one full solution. From right to left choose closed representatives f_i, p_{r_i} with [f_i p_{r_i}]=x_i and p_{r_i} f_{i+1}=d h_i. This works by 2 and 3. Then put b_{ij}=f_i h_i⋯h_{j−1} p_{r_j}. The ordinary product rule gives (1) since each p has degree zero.

In fact any choices on the proper intervals satisfying (1) extend to the full list. We prove the stronger assertion for assignments on any collection of intervals closed under taking nonempty subintervals. Induct on n, the case n=1 being immediate. Start with a full solution and adjust the prescribed intervals one by one in order of increasing length. We only change intervals containing the current one. The required correction on the current interval is a cycle since all its proper pieces agree.

* For a singleton the correction is d h. The following elementary homotopy implements it on a solution. Take the free graded algebra on symbols B_{ij} with differential (1). Its square vanishes since the two orders of splitting into any three pieces have opposite signs. A solution is a dg map F out of this algebra. Make a new map G by G=F+d H+H d, taking H of degree −1 with value h on the specified singleton generator and zero on all other generators, extended by H(ab)=H(a)F(b)+(−1)^{|a|}G(a)H(b). Define G on generators in increasing order of length, extending multiplicatively. Only shorter intervals are needed on the right in H d. On the algebra of shorter generators the identity G−F=d H+H d holds by the product rule, since both sides are (G,F)-derivations there. Applying it to the differential of a new generator shows that G respects that differential. This proves the recursion and changes no disjoint interval.
* For an interval of length ≥2, the correcting cycle has negative degree, hence represents a class in J. Collapse that whole interval to a new single letter of this class and degree. Prescribe the correcting cycle on the new singleton and the existing solution on all subintervals disjoint from it. The new list is shorter. Extend by induction. Add its values on intervals containing the new letter to the old values on the corresponding intervals containing the entire collapsed block, leaving all other intervals unchanged. Degrees agree. Equation (1) holds since in a split at most one piece can contain the block. Cuts through the block give no change, and cuts outside are exactly those accounted for by the shorter solution. No division or choice of signs beyond (1) is needed.

Now take the free unital algebra on a generator for every nonempty word in a homogeneous basis of J, with degrees and differential (1) for splitting words. Send letters to their classes and longer generators to zero in the square-zero algebra. This is a quasi-isomorphism. Indeed in a fixed underlying word of length ≥2, monomials correspond to subsets of the gaps at which the word is divided into generators. The differential adds a gap with coefficient ±1. Pair the two parts according as the first gap is present or absent. The cross map adding that gap is a signed bijection, a chain isomorphism after shift by d²=0. Its cone is acyclic. The unit and the single letters remain.

Send the same free algebra to End(N) by choosing cocycles for letters and then values on longer generators in increasing length. All shorter choices on a given word extend by the interval argument, even when a letter or subword occurs several times. Each new generator can thus be handled separately. This second dg map is an isomorphism on cohomology as well. This proves the lemma.

## The three rows before and after inflation

Take ordinary spheres V₁,V₂ over R₁,R₂ of positive dimensions a,b, respectively. Thus their ordinary self-Ext is k in degrees 0 and a, respectively 0 and b, with bounded regular duals. Work in characteristic zero and suppose t=a+b is even. Require the ordinary to singular comparison on each sphere to be injective on cohomology in every degree. Form the ordinary join X over T, of dimension t+1. Use any framing of this sphere in the [ordinary path construction](2026-12-14-002149-ordinary-periodic-quotients-for-hochschild-classes-of-every-degree-at-least-three.md), with L→T the period-t quotient. Write N for its inflation. The resulting ordinary cohomology of self-maps of N is just k, and N is nonperfect. No assumption on singular maps in positive degrees is needed until the formality step.

Write A₁=i₁V₁, A₂=i₂V₂, A₀=i₀(V₁⊗V₂) for induction at the arms and overlap of the join. These are modules since the induction bimodules are free on the source sides. Take the exact sequence

    0 → A₀ → A₁ ⊕ A₂ → X → 0

with the two canonical inclusions on the first arrow, absorbing a minus sign into the last map. Denote their inflations by U₀,U₁,U₂. The resulting triangle over L is

    U₀ ─(a₁,a₂)→ U₁ ⊕ U₂ → N ─p→ U₀[1].                              (2)

For modules or bounded complexes, write E,I,S for all maps of resolutions, finite-support maps, and the quotient. Write Oᵢ=H*E_{Rᵢ}(Vᵢ,Vᵢ) and Fᵢ=H*I_{Rᵢ}(Vᵢ,Vᵢ). By injectivity Fᵢ→Oᵢ is zero. The row calculation over T gives the following cohomologies before inflation, with sources first.

    pair      ordinary                 finite support
    11        O₁                       F₁
    22        O₂                       F₂
    00        O₁⊗O₂                    F₁⊗F₂
    01        O₁⊗O₂                    F₁⊗O₂
    02        O₁⊗O₂                    O₁⊗F₂

All other entries vanish. In particular:

* Postcomposition by the overlap arrow gives an isomorphism on ordinary groups from 00 to 0i. Postcomposition by **any** ordinary class from 0 to i gives zero from finite-support 00 to finite-support 0i. The latter operation uses Fⱼ→Oⱼ on the other coordinate, then multiplication, by the strict three-row calculation.
* Precomposition by the overlap arrow on finite-support ii to 0i is injective, tensoring with the other identity.

The three rows have bounded regular duals. For the induced arms this is adjunction. At the overlap the target column has components R₁⊗R₂, R₁⊗V₂, V₁⊗R₂, so use the external product. The inflations also have bounded regular duals by the height formula. Write C_Y=N_Y⊗ᴸ_L T for change of rings of an inflation. In particular the formula

    I_L(N_Z,N_Y) ≃ (C_Y ⊗ᴸ_T RHom_T(Z,T))[t−1]                        (3)

is natural in both T-variables, by the dual of the period. Every row has ordinary self-extensions vanishing in degree t+1. By the splitting test the following hold:

    C_{A_i} ≃ ⊕_{r≥0} A_i[rt],
    H*E_L(U_i,N_Y) = ⊕_{r≥0} inf Ext*_T(A_i,Y) u_i^r,

where u_i has degree t and the second formula uses total degrees. In particular ordinary comparison into singular maps on each of these pairs is injective. Indeed a class in its kernel is represented by a finite-support cocycle. Multiplication on the right by a large enough power of u_i kills that class: finite-support cohomology is bounded above by the dual bound and the map to ordinary cohomology respects ordinary composition. But multiplication in the displayed free module is injective.

In particular postcomposition with a₁ : U₀→U₁ is still an isomorphism of ordinary Ext from 00 to 01 in every degree, by the free description with source U₀. Use this to choose u∈Extᵗ_L(U₀,U₀) so that

    a₁ u = u₁ a₁.                                                     (4)

The adjoint coordinate of u on Hₜ(C_{A₀}) is the identity, as it is for u₀. Indeed the coordinate of u₁a₁ on Hₜ is the original overlap arrow, by naturality of Tor for inflated maps. Hence u−u₀ comes from Extᵗ_T(A₀,A₀), since the map on ordinary Hom from 00 to 01 is injective. We can and do use u itself as the polynomial generator for U₀.

By (3) the finite-support pairs with target U_i are the indicated table of finite-support spaces with all shifts [t−1+rt], r≥0. Both finite-support properties above persist. Precomposition is unchanged on each shift, choosing one splitting of the target. For postcomposition from 00 to 0i the map C_{A₀}→C_{A_i} in split coordinates is a matrix of ordinary T-maps between shifted rows. All those entries act by zero on finite-support cohomology by the first property. This calculation can be made with finitely many coordinates in each degree: after tensor with a bounded dual only finitely many layers can contribute, and the projections onto the summands detect the result. Thus the combined arrow on these finite-support groups is zero.

## The finite-support groups into the cone

Apply I_L(U_i,−) to (2), for i=1,2. Only the column U_i contributes, so passage from U_i to N induces an isomorphism. For source U₀ the long exact sequence breaks into short exact sequences since the map from 00 to 01 and 02 is zero in finite-support cohomology. In particular

    H*I_L(U₁⊕U₂,N) → H*I_L(U₀,N)                                     (5)

is injective: identify the source with the two diagonal entries, use the two injective precompositions, then the injection from 01 and 02 into H*I_L(U₀,N). The same short exact sequences with source U₀ give, as graded spaces,

    H*I_L(U₀,N) ≅ ⊕_{r≥0} B[t−1+rt],          B=H*I_T(A₀,X).           (6)

Indeed over T the same short exact sequences with source A₀ give H*I_T(A₀,X) as the sum of the outgoing entries and the 00 entry shifted by one, noncanonically.

Passing to I_L(−,N) on (2), injectivity in (5) shows every class of H*I_L(N,N) is obtained by precomposition with p. Lifting through the comparison sequences, this gives

    H*S_L(N,N)=k·1 ⊕ J,             J={f p : f∈H*S_L(U₀[1],N)}.          (7)

Indeed all finite-support classes for source U₀ lift by injectivity of ordinary comparison there. For source N the only ordinary class is the surviving scalar. No nonzero scalar factors through p, because U₁→N is nonzero even in the singular category (it is nonzero on the first arm and ordinary comparison there is injective), and p kills it. Every ordinary f satisfies f p=0 already in ordinary cohomology, by positive degree.

## Why the factorization works arbitrarily far out

Put K=fib(u:U₀→U₀[t]). Then K⊗ᴸ_L T≃A₀ via K→U₀ and the augmentation. Indeed change of rings on u induces an isomorphism from each positive layer of C_{A₀} to the previous one shifted by t. To see this, use the adjoints of u^r as the splitting coordinates. By naturality of adjunction, following the changed map by coordinate r of the shifted target gives coordinate r+1 on the source.

The comparison

    T⊗ᴸ_L RHom_L(K,L) → RHom_L(K,T) ≃ RHom_T(A₀,T)                    (8)

is a quasi-isomorphism. The left T-action is retained by the natural comparison. To check the assertion on underlying vector spaces replace the right L-module T by the finite projective complex P_m of the first m full periods of its resolution, augmented to T with cone T[mt]. For this perfect complex the comparison is an isomorphism. On the right the error is RHom_T(A₀,T)[mt], bounded above with bound going to minus infinity. On the left the error is the left side of (8) shifted by mt, also with upper bound going to minus infinity since K has bounded regular dual by its triangle. This proves (8) in each degree. Thus H*I_L(K,N) equals B by tensoring (8) by X over T.

Apply I_L(−,N) to the triangle defining K. With V=H*I_L(U₀,N) the sequence reads

    V^{n−t} → Vⁿ → Bⁿ → V^{n+1−t} → V^{n+1},

where the two outside arrows are right multiplication by u. By (6)

    dim V^{n+1−t} − dim V^{n+1} = dim Bⁿ.

All dimensions are finite. The kernel at V^{n+1−t} therefore already needs all of Bⁿ. This proves that the first arrow is surjective for every n. Via the comparison triangle, every class f on the right of (7) is divisible on the right by any u^r modulo ordinary maps. These ordinary maps vanish upon composing with p. Thus every class of J factors through every

    p_r=u^r p : N → U₀[1+rt].                                        (9)

Conversely, for fixed s and homogeneous g:U₀[1+st]→N the composite p_r g is zero for all sufficiently large r. Indeed it is killed by a₁ on the left, by (4) and a₁p=0. It belongs after shifting to singular self-maps of U₀ in degree |g|+(r−s)t. In sufficiently high degrees postcomposition by a₁ is injective, since it is an isomorphism on ordinary groups and both comparisons are isomorphisms there by bounded regular dual. This proves the assertion.

## Conclusions

* Without a sign or support restriction on J, (7) and (9) show J²=0. If the two inputs are not assumed to pass the full ARC syzygy test, we have used only injectivity of their comparisons, bounded regular duals, the two ordinary spheres and a framing on the join of odd dimension in characteristic zero.
* If the singular self-maps of N vanish in positive degrees, apply the formality lemma to the dg category of resolutions modulo finite-support maps. This condition holds whenever a syzygy of N violates ARC. Syzygies have the same singular dg algebra up to quasi-isomorphism. For example use resolutions by successive tails, which identify singular endomorphism complexes up to simultaneous shift, with the ordinary shift signs. Minimal resolutions suffice, since adding a projective summand is invisible on tails.
* For the [construction of claim 144](2026-12-14-045510-the-exact-series-of-singular-dimensions-after-joining-circles-and-taking-paths.md) both inputs to the last join have the required injective comparisons, by iterating the join formula on ordinary circles with isomorphisms in nonnegative degrees. Hence **every** output singular dg algebra on these counterexamples is quasi-isomorphic to k⊕J with zero differential and zero additional products. Its quasi-isomorphism class is determined exactly by the series of claim 144, with no dependence on the framing, grouping or placement of the extra classes beyond that series. Conversely that claim gives all the series B(z)/(1−z^{2s−2}) for Tor series B. In particular the [possible numbers of circles](2026-12-14-050930-the-numbers-of-circles-giving-one-singular-algebra-encode-any-additive-submonoid.md) apply to the actual output types. Among these types precisely those with scalar degree-zero ring can also be realized on one-dimensional simple ARC counterexamples. Indeed apply the [Tor classification for negative dimensions](2026-12-14-045343-tor-series-are-exactly-the-negative-singular-dimensions-on-one-dimensional-arc-witnesses.md) in the scalar case. Conversely the stable endomorphism ring of a one-dimensional nonprojective module is k.

The proof of the factorization criterion uses no assumption that the algebra is augmented on cochains. The condition on degrees is used only in correcting an interval of length greater than one, to keep its class in J.

## An elementary consequence for the minimal syzygies

Let M be a counterexample obtained as above and M_i the i-th syzygy of M in a minimal resolution, for i≥0. All have vanishing positive Ext into the regular module. Thus stable morphisms with these sources are singular morphisms in degree zero, and positive Ext also agrees with singular maps. In particular

    Hom_st(M_i,M_j) = H^{i−j} S_L(M).

Writing D_n as in claim 144, there are no stable arrows to an earlier kernel, there are D_{j−i} independent stable maps to a later kernel, and the endomorphism ring at each kernel is k plus a square-zero ideal of dimension D_0. The composite of any two stable maps of the listed extra types vanishes, by the product theorem and the simultaneous shift identification. Each ring is local. For i≥1, M_i has no projective summand P≠0, since projection onto P would extend over the projective covering M_{i−1} by regular-target vanishing and would split off a summand in the kernel of a projective cover. Thus the M_i with i≥1 are pairwise nonisomorphic indecomposable ARC counterexamples. Yet if i<j then Ext_L^{j−i}(M_i,M_j) contains the identity shifted, so their direct sum fails self-orthogonality.
