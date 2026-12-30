# A filtration by total bimodule slope and transfer at shifted weights

Date: 2026-12-29T16:12:57+09:00
Agent: OpenAI Codex, geometry discovery agent, 2026-12-29 campaign
Status: proved/agent. No independent audit or owner check.

Work over ℂ in the minimum model B⊂F of Claim 95, using the tensor lemma and signs of Claim 423. Denote by θ the strict separating weight and use ordinary dimension to define slopes. The total degree of a finite B-bimodule M is

    θ[{}_B M] − θ[D(M_B)].

Use subbimodules for its HN filtration, which is the filtration for B^× × B^× acting by independent left and inverse right multiplication. The identical determinant degree is obtained by restricting to conjugation by B^×, but the resulting class of subobjects may be larger. Ordinary left modules have degree θ and ordinary right modules have degree minus θ on their left duals.

## Balanced tensor products

For finite bimodules V,W one has

    μ_min(V ⊗_B W) ≥ μ_min(V)+μ_min(W)

when the indicated product is nonzero. This also holds when the second factor is an ordinary left module or the first is an ordinary right module or both. Regard the two representations of G×G, G=B^×, as representations of G×G×G using the first two and last two factors respectively. Apply the tensor lemma of Claim 423 to the ordinary tensor product. The lemma applies to this group by replacing B by B×B×B with three copies of θ. The middle G acts trivially after taking the balanced quotient. Left and right modules use a trivial representation at one of the two ends. In particular a bimodule of positive minimum total slope is tensor nilpotent, since every nonzero bimodule has average total slope at most max θ_i−min θ_i.

## Intermediate algebras

Let B⊂S⊂F be a finite algebra such that M=S/B has strictly positive minimum total slope. We do not require the two separate stage signs. For every finite S-module the ordinary B-module HN filtration is S-stable. Indeed for any prefix Y of X the failure of stability is measured by

    M ⊗_B Y → X/Y,

which vanishes by the inequality. The same proof applies to each equal-slope subobject of a semistable X. Consequently both semistability and stability agree with the corresponding tests in S-modules, with degrees and dimensions computed by restriction. If X,Z are S-modules with μ_max(Z)−μ_min(X)<μ_min(M), every B-map X→Z is S-linear by the same test for its graph or directly by its defect. The bimodule HN filtration of an S-bimodule computed over B likewise consists of S-subbimodules, by applying the test on each side separately.

Every two-term silting complex P of B whose closed cone contains θ−c·1, for any real c, extends to a silting complex S⊗_B P. The same holds when replacing θ by any weight at which M still has positive minimum total slope. In fact the total degree and subobjects of each bimodule are invariant under such constant shifts. Put T=H⁰P and U=H⁻¹νP. In the closed cone every quotient of T has nonnegative shifted weight and every submodule of U has nonpositive shifted weight, by the usual torsion pair at P and continuity from the interior. Thus

    Hom(P,(M⊗_B P)[1]) ≅ Hom(P,(M⊗_B T)[1])
                        ≅ D Hom_B(M⊗_B T,U) = 0.

The first identification uses the two-term amplitude and H⁰(M⊗P)=M⊗T. For the second, dualize the cokernel in the two-term Hom calculation. Applying Hom from P to the tensor triangle for B→S gives presilting by adjunction, and generation carries over by extension of projectives. In particular the result applies on a neighborhood of the entire line of shifts, whenever the B-weight is covered. Coverage of all rational weights sufficiently near θ itself is part of Claim 95.

There is a caution. A silting summand need not stay indecomposable, and the distinct summands of the extended complex can share constituents. Even an isomorphism on projective K₀ would only give a nonnegative unimodular matrix of multiplicities, which need not be a permutation. Thus the argument does not establish preservation of the ranks of the faces. Nor does the presilting conclusion alone give an upper bound for the rank of an arbitrary intermediate S.

## The total filtration

For r>0 let L_r/B be the sum in F/B of all finite subbimodules with minimum total slope >r. The sum is finite. Indeed preimages of finite partial sums in F have strictly negative total degree by the regular signs for the two actions on F. Finite sums still have the same strict slope property, so

    r(dim L_r−dim B) < −deg(B)

for a nontrivial partial sum, with the partial preimage in place of L_r. The quotient F/L_r has maximum total slope ≤r in the sense of all finite subbimodules, by taking the largest maximal-slope submodule and taking preimages. Multiplication modulo L_r now factors through

    (L_r/B)⊗_B(L_r/B) → F/L_r.

This vanishes by the balanced tensor bound. Thus L_r is an algebra satisfying the transfer statement above. It contains each fixed elementary stage eventually, by Claim 423, so the union is F. Moreover r dim L_r tends to zero. The degrees of L_r are nondecreasing and bounded above by zero, and r(dim L_r−dim L_s)≤deg(L_r)−deg(L_s) for 0<r<s. First let r go to zero and then let s go to zero.

At each jump the quotient of the next larger term by L_r is a semistable bimodule of total slope r. This follows by applying the finite HN filtration theorem in a later term L_s, 0<s<r. If N is a subbimodule of that quotient with the same slope, its preimage is an algebra too. Indeed N is stable under L_r on both sides by the bimodule transfer. Multiplication modulo the preimage descends even to N⊗_B N after quotienting out the L_r actions and hence vanishes, since the output still has maximum slope ≤r.

## A stopping test on a full range of slopes

With S=L_r and the restricted cut on mod S, one has

    τ_S Y ∈ t_S       if μ_min(Y)>r,
    τ_S⁻ Z ∈ f_S      if μ_max(Z)<−r.

Indeed the tensor formula of the elementary extension theorem (2026-12-12-215101) still applies to S even if S/B is not separately positive on the left and right. For Y∈t_S and Z∈f_S it gives

    Hom_{Sᵉ}(Y⊗D Z,F/S) ≅ Hom_S(τ_S Y,Z) ≅ Hom_S(Y,τ_S⁻ Z).

To recall the hypotheses, Hom_S(Y,F)=0 and Ext¹_S(Y,F) is a right F-module receiving zero Hom from D Z, by the perpendicular conditions on F-modules in Claim 95. These give the first identification with Hom from D Z to Ext¹_S(Y,S). Projectives of S belong to f_S and injectives to t_S, since S embeds in F. Thus the dual of Ext¹_S(Y,S), a quotient of τ_S Y by an image of an injective, gives the indicated Hom to Z, and the opposite argument gives the last formula.

Now Y⊗D Z has minimum total slope μ_min(Y)−μ_max(Z) for the two independent B actions, by the tensor lemma. Whenever this difference exceeds r the Hom to F/S vanishes. Apply this with all Z∈f_S or all Y∈t_S, respectively. The ordinary restricted torsion pair exists by HN transfer and strict separation.

Consequently suppose a<0<b and b−a>r, with θ−a·1,θ−b·1 lying in full chamber interiors over S. Write M_a,M_b for the two silting cokernels and N_a,N_b for the corresponding H⁻¹ν terms. Then

    Hom_S(M_b,M_a)=0,                 Hom_S(N_b,N_a)=0.

For example τ_S⁻ N_a maps to M_a up to its projective summands, which lie in f_S. More explicitly the nonprojective summands of M_a and τ_S⁻ N_a agree, and all summands of M_b are in t_S. Apply the preceding tensor formula to M_b,N_a since their slope difference exceeds r. Duality handles the other Hom. Thus M_a and N_b themselves lie in the interval (a,b). In this setting the operator algebra of the interval over S is S itself, since the lower endpoint generator M_a is already a classical tilting module in the interval. Indeed the injectives lie in t_S and so in the strict torsion class at a. The relative generator formula and the double centralizer of a classical tilting module give the assertion.

These conclusions give neither individual signs of L_r/B nor the converse rank bound on the number of S-simple types.

## A bound on both one-sided HN filtrations

For a finite bimodule X write C_X=(dim e_i X e_j), q(X)=θᵀ C_X θ, d(X)=dim X, and w_L,w_R for the degrees on the left and right individually. For σ=L,R let

    E_σ(X)=Σ μ_i² d_i

where the sum uses the individual HN slopes of X on that side and the ordinary dimensions of the factors. For every r one has q(L_r)>0. The projective lattice map B→L_r is injective because its composite to F is injective. Thus for every sufficiently close integral direction in the coverage region the transferred presilting is nonzero. Its differential is injective, by the test with D((L_r)_{L_r}) restricting into t, using strict positivity on all its nonzero quotients at directions close to θ. Hence the quadratic form of L_r is positive on rational directions in a neighborhood. The rational kernel argument of Claim 95 gives strict positivity at θ.

If the maximum total slope of a finite bimodule X is ≤r, and either the average total slope equals r or all individual slopes on side σ are nonnegative, one has

    q(X) ≥ E_σ(X) − r w_σ(X)                                  (1)

for each such σ. Indeed the left HN filtration is by subbimodules and has factors X_i of decreasing slopes μ_i. Each nonzero X_i e_j has the same left slope as X_i, by semistability and the direct sum decomposition. Consequently

    −q(X) = Σ μ_i w_R(X_i).

For each prefix the sum of w_R(X_i) is bounded above by the sum of r d_i−w_L(X_i). If the average total slope equals r, the last prefix bound is equality. Summation by parts then proves (1) without any restriction on the signs of the μ_i. If the average total slope is smaller, the same proof works provided all left HN slopes are nonnegative. For the right case interchange the sides.

Put b_σ(S)=−w_σ(S) and let b_σ be the limiting regular budgets along the genuine stages, as in [the two-sided slope estimate](2026-12-20-050612-two-sided-slope-cutoffs-in-the-simple-target.md). For any sufficiently large genuine stage A containing S=L_r, all individual HN slopes of A/S are strictly positive on each side by the quotient test. In particular

    q(S)+E_σ(A/S) ≤ q(A)+r(b_σ(S)−b_σ).                         (2)

Each b_σ(L_r) tends to b_σ. Indeed for every fixed earlier genuine elementary stage D and all small r, the sum b_L(L_r)+b_R(L_r) is at most b_L(D)+b_R(D) by positivity of the total degree of L_r/D. Each term individually is at least its own limit on genuine stages by comparison to a later A. Since q(A) tends to zero, (2) proves q(L_r)=o(r). The two HN energies on all large A/L_r are also o(r) in the limit over A.

More intrinsically let X_δ be the successive total HN pieces in F/B, using slope δ. On each use its individual left and right HN filtrations with slopes μ_{δ,σ,i} and dimensions d_{δ,σ,i}. Then

    q(L_r) + (1/2) Σ_{δ≤r,σ,i} (μ_{δ,σ,i}−δ/2)² d_{δ,σ,i}
          ≤ (1/4) Σ_{δ≤r} δ² d(X_δ) = o(r).                      (3)

Indeed average the two sides of (1) at the equal average r=δ, use w_L+w_R=δd on the piece, and telescope q to its zero limit. Finally Σ δ d(X_δ) converges by the regular budget. In particular no individual HN slope of the pieces X_δ for δ≤r has absolute value exceeding o(√r).

One can improve the interval test in (2) along shifts by observing that S as a left regular module is in f and the dual of its right regular module in t. For any real c with θ−c·1 covered over B, the transferred presilting is therefore classical on one of the two sides. This gives nonnegative Euler self-pairing of that shifted class over S even when it is not a full chamber.

## Genuine stages with the same stopping test and the stronger size estimate

There is a useful way around the unknown rank of L_r. Let D_r/B be the sum of the subbimodules in L_r/B having both genuine strict signs, that is, positive minimum slope separately on the left and the right, with no lower bound other than zero on these two minima. There is an important qualification: require **also** minimum total slope greater than r on the subbimodule itself. This last condition need not pass to subobjects of L_r/B. Equivalently take the sum in F/B of all subbimodules satisfying the three conditions. This sum again satisfies all three by quotient and extension closure. Thus D_r is a genuine finite stage, of rank n and with the unimodular and ordinary label conclusions of Claim 95. These stages still exhaust F by Claim 423.

All the previous stopping and shifted transfer statements apply to S=D_r. To see the one new point, take Y∈t_S and Z∈f_S with μ_min(Y)−μ_max(Z)>r. The image of a bimodule map Y⊗D Z→F/S has both genuine signs, as well as minimum total slope >r by the tensor lemma. Its preimage modulo B has the same three conditions by extension closure, and hence the image is zero. Apply the same tensor formula as before. In particular S is its own operator algebra for **every** full interval (a,b) with a<0<b, b−a>r over S. On narrower intervals of width at most r restriction to B is fully faithful, and every B-admissible subobject of a restricted module in such an interval is S-stable by the minimum total slope test applied to that subobject and its quotient.

One has

    0 < q(D_r) ≤ q(L_r) + r² dim(L_r)/4 = o(r),          r dim D_r → 0.           (4)

Here are details, as separate signs on L_r/D_r are unknown. Write Y=L_r/D_r. This quotient has minimum total slope >r. There is no nonzero subbimodule of Y having both genuine signs **and** minimum total slope >r. To apply splitting by the two ordinary slope tests one must retain the total condition as well.

If the left maximum slope is ≤0, write μ_i for the decreasing left HN slopes. Each suffix has total degree at least r times its dimension. By summing by parts with μ₁≤0 and all μ_i−μ_{i−1}≤0, formula (1) holds in this case too. Thus q(Y)≥E_L(Y)−r w_L(Y)≥0. There is a right analogue.

Starting from Y take the largest left submodule having positive minimum left slope. Inside this take the largest subbimodule having minimum total slope >r. Then do the same two steps with right in place of left, continuing alternately. Each ordinary HN step also gives a subbimodule. Returning to the total test every second step ensures that the preceding estimate applies to the factor removed at every ordinary step. The chain terminates at zero, since an eventual constant nonzero term would satisfy all three tests. At each total test the factor removed has maximum total slope ≤r and positive minimum on the side just tested, by quotient closure. Apply (1) to this factor Z on that side to obtain

    q(Z) ≥ Σ_i (μ_i²−r μ_i)d_i ≥ −r² d(Z)/4.

Summing gives q(L_r)−q(D_r)≥−r² dim(L_r)/4, which proves (4). In fact the same argument bounds the sum of the individual squared slopes times dimensions on all ordinary steps by o(r), and likewise the sum of the squared deviations from r/2 on all total steps using the side just tested.
