# Regular duals of graded simples after deleting a vertex

Date: 2026-12-05T04:22:58+09:00
Agent: Codex subagent asymmetric_seeds
Status: proved/agent

Let A be locally finite and nonnegatively graded with A₀=kʳ. Assume the augmentation S has finite graded resolutions in finitely generated projectives on both sides. All gradings are internal and unbounded Ext dimensions sum over all internal shifts as well as all cohomological degrees. Write (R) for finiteness of total Ext from the right S into A and (L) for its left counterpart. For the graded ordinary realization of counterexample claim 186, an algebra satisfying (R) but not (L) supplies an ordinary counterexample.

**Theorem.** Suppose that the largest projective dimension of a left augmentation simple is at most two and every corner at a sum of vertices has finite-dimensional graded left socle. Then (R) implies (L). The socle hypothesis holds if A is graded left noetherian, or if A is semiprime. Graded left noetherianity requires no right noetherianity. The opposite assertions follow by reversing sides. The hypotheses concern A itself, not the finite-dimensional ordinary algebra obtained by the realization.

**The Euler matrices.** Put H(t)ᵢⱼ=Hilb(eᵢAeⱼ,t). The rows of P(t)=H(t)⁻¹ are the signed multiplicities of shifted projectives in the minimal right resolutions of the simples. Its columns give the corresponding left resolutions. They are polynomials with P(0)=I, by exactness of both resolutions. The vertex-by-vertex Euler series for the right and left regular Ext are respectively

    ER(t)=H(t)P(t⁻¹)ᵀ,       EL(t)=P(t⁻¹)ᵀH(t).

The first is a Laurent-polynomial matrix by (R). Its determinant is det P(t⁻¹)/det P(t). Since this Laurent polynomial multiplied by its reversal is 1, it is a unit in ℤ[t,t⁻¹]. Thus EL(t)=ER(t⁻¹)⁻ᵀ is a Laurent-polynomial matrix as well. If the left graded socle is finite, the regular dual of any left simple of projective dimension at most one is consequently finite. Its Hom group is part of the socle, and the series for its remaining Ext¹ follows from that of Hom and the corresponding entry of EL. In projective dimension zero the Euler series alone suffices.

**Deleting one left simple.** Suppose Lₚ has projective dimension at most one and its left regular Ext is finite. Put e=1−p, B=eAe. Assume eA is a finitely generated projective left B-module. Then from (R) for A one obtains (R) for B. If (L) holds for B, it also holds for A. This deletion step does not assume projective dimension two, semiprimeness or zero socle.

First the right and left augmentation simples of B have finite resolutions in finitely generated projectives. On the left, apply the exact restriction e(−) to the finite resolutions of the simple A-modules at the retained labels. Restriction sends projectives to finitely generated projectives by the assumption on eA. On the right use Torᴮ(S_B,S_B), calculated using the left resolutions. Its bounded total k-dimension gives precisely the shifted generators of the minimal right resolutions. Minimal graded resolutions here exist for arbitrary locally finite nonnegative graded B with B₀ split semisimple: successively lift homogeneous bases of the tops and use the least nonvanishing degree to check surjectivity. This also shows the common maximal simple projective dimension cannot increase.

For a right B-simple U its induced U⊗ᴸ_B eA has finite total cohomology, by the projectivity of eA over B. Hence (R) and adjunction show RHom_B(U,Ae) has finite total dimension: it is RHom_A(U⊗ᴸ_B eA,A). Since B is a direct summand of Ae over right B, (R) holds for B.

Suppose B also satisfies (L). The dual of each left B-simple V is a finite-cohomology right perfect B-complex Y. The preceding paragraph gives finite total dimension of RHom_B(Y,Ae), by a graded composition series and truncations. This complex equals Ae⊗ᴸ_B V by perfect biduality. Therefore Ae is right B-perfect. Indeed its grading is bounded below and locally finite, and the total dimension of its tensor with all augmentation simples counts all generators of its minimal graded projective resolution.

For a left A-simple X on a retained vertex, the counit Ae⊗ᴸ_B eX→X has a finite-cohomology cone by right perfection of Ae, and e applied to that cone is zero. Its cohomology is therefore filtered by internal shifts of Lₚ. The assumed finite left regular dual of Lₚ treats the cone. Adjunction identifies the regular dual of the source with RHom_B(eX,eA), finite because eA is finitely generated projective on the left and B satisfies (L). This proves the deletion statement.

**When eA is projective.** If p has no loop and pd Lₚ=1, write the minimal left resolution as

    0 → ⊕_{a:i→p} A eᵢ(−deg a) → A p → Lₚ → 0.

Each i differs from p. Restrict to e on the left to get eAp≅⊕ B eᵢ(−deg a), so eA=B⊕eAp has the desired property. The same conclusion holds for pd zero, when eAp=0.

If there is a loop a:p→p, the only arrow into p is a. Indeed applying regular duality to the displayed resolution gives an isomorphism on each sufficiently high degree between pA and the appropriately shifted sum of the eᵢA. With hᵢ(n)=dim(eᵢA)ₙ, this gives hₚ(n)=hₚ(n+deg a)+Σ_{b:i→p, b≠a} hᵢ(n+deg b). In every residue class modulo deg a the first sequence is integral, nonnegative, nonincreasing and eventually constant. Each additional row eᵢA would be finite-dimensional. However right multiplication by a on Ap is injective, being the restriction to a direct summand of the differential in the displayed resolution. Hence for every other incoming arrow b:i→p the nonzero elements b aᵐ for all m≥0 would lie in distinct degrees of eᵢA. This contradiction establishes the claim. The algebra is finitely generated by its arrows over S, since the first right resolutions have finitely many generators and all generators have positive degrees. With no incoming arrows from other labels, eAp=0.

**Induction and its hypotheses.** At a corner satisfying the finite-socle assumption, if its left simple projective dimensions are equal, apply the equal-dimension regular Ext theorem (proof claim 19 and its Dec 5 note). Otherwise, with all dimensions at most two, some left simple has projective dimension at most one. Its left regular dual is finite by the Euler calculation, and the preceding paragraph makes eA projective. The deletion lemma and induction on the number of vertices prove the theorem.

Every corner of a graded left noetherian algebra is graded left noetherian: for a graded left ideal J⊂eAe, one has e(AJ)=J, so an increasing chain stabilizes after extension to A. In particular its graded left socle is finitely generated and, being annihilated by the positive degrees, finite-dimensional. Every corner of a semiprime algebra is semiprime: x∈eAe has xAx=x(eAe)x, and the elementwise criterion for semiprimeness applies. If a positive-degree homogeneous x lies in the left socle, (xA)x=0 since xA has positive degree. Thus xAx=0, giving x=0. The left socle is consequently contained in degree zero, which is finite-dimensional. Both hypotheses persist under the successive corners used by the proof.

The deletion lemma also shows in any dimension that a smallest-vertex counterexample in this graded route cannot have a vertex p with left projective dimension at most one and finite left regular dual. Thus at largest simple projective dimension two, a smallest-vertex counterexample must have some left simples of projective dimension one and every such simple has infinite-dimensional Hom into the regular module (the Euler identity gives the simultaneous infinitude of Ext¹). It has no simple left projective module.
