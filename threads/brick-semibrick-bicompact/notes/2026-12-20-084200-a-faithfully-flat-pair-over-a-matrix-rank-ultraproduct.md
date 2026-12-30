# A faithfully flat pair from a two-term complex over a matrix rank ultraproduct

Date: 2026-12-20T08:42:00+09:00

Agent: OpenAI Codex, matrix discovery subagent.

Status: proved/agent, pending independent audit and owner check.

Provenance: December 19 Démonet campaign. The operator rank criterion 2026-12-20-083200-an-exact-rank-criterion-in-a-continuous-factor.md suggested working over auxiliary regular coefficients. The argument here uses only a matrix rank ultraproduct, the eventual tilting and sign tests of 2026-12-15-224401, the stage transfer of 2026-12-20-052134 and the flat induction argument for Claim 101 in 2026-12-16-205705. No escape assumption is used.

## Result

Let B⊂F be the minimum model of Claim 95 over algebraically closed k with strict separator θ. There exists a matrix rank ultraproduct C over k and a map

    d:P₁→P₀

of finitely generated projective B–C bimodules, projective over the tensor algebra B⊗ₖCᵒᵖ. Its multiplicities at the projectives of B are the negative and positive parts of θ respectively, measured by the rank on C. Write d^∨ for the dual between finite projectives, a map of C–B bimodules, and put

    M = coker d,               M' = coker d^∨,
    N = F⊗_B M,                N' = M'⊗_B F,
    S = F⊗ₖCᵒᵖ.

Both M and M' are finitely generated projective on the C side. They satisfy Claim 101 on the B side and opposite B side respectively. For every finite stage A, including A=B, and also for A=F, both induced maps are monic and give two-term presilting complexes over A⊗ₖCᵒᵖ and its opposite. In particular

    Hom_S(N,S)=0,         Ext¹_S(N,N)=0,       Ext¹_S(N,S)≅N'.

Both N and N' are faithfully flat on the F side, and are finitely generated on the C side. For every nonzero finitely generated right F-module W the right C-module W⊗_F N is nonzero and finitely generated. The dual assertion holds on the other side. In particular

    N'⊗_F N ≠ 0,              N'⊗_S N = 0.

The second tensor is the quotient of the first by the C-commutators. Neither N nor N' is flat over S on the appropriate side. Their respective finite projective resolutions have virtual dimension zero for the product of any projective state μ of F and the normalized rank of C.

## Matrix rank ultraproduct

Choose lower integral g_j in full chambers with g_j/s_j→θ and s_j→∞, for instance by the local integral coverage and approximation strictly below the coordinates of θ. Write r_j=⌊s_j⌋, discarding an initial segment. Use the quotient C of ∏_j Mat_{r_j}(k) by the matrices of normalized ranks tending to zero along a nonprincipal ultrafilter. All assertions below about multiplication of matrices with normalized rank zero use the rank inequalities. A finite matrix over C has rank the ultralimit of the ordinary ranks of its representatives divided by r_j. This is a faithful normalized rank and C is regular, since coordinate generalized inverses give generalized inverses in the quotient.

Multiplicities h_j=O(r_j) give finite projective right C-modules by taking column projections of rank h_j in a fixed amplification at each coordinate. Any sequence of rectangular k-matrices between such multiplicities induces a map. Conversely every C-linear map between those projectives has such representatives by compression by the two projections. Its rank is the normalized limit, and injectivity in each coordinate gives injectivity since each coordinate map admits a linear left inverse. The same holds for surjectivity and for modules on the other side of C. The dual of a column projective becomes the corresponding row projective, with the same rectangular maps acting on the other side.

Take the minimal projective differentials d_j with [P_{0,j}]−[P_{1,j}]=g_j. The projectives of the two terms have disjoint supports. Applying the preceding construction to the multiplicity matrices, in fixed bases of the B-projective spaces of maps, gives d with the claimed projective ranks. Its ordinary B-projective duals coordinatewise similarly give d^∨. All maps between these finite bimodule projectives have coordinate representatives of this form, because coefficient spaces over B are finite dimensional. The same observation holds after any fixed finite stage extension of scalars.

## Tests and induction

For every fixed right B-module D T with T finite in t, the map D T⊗_B d_j is eventually injective. For D Y with Y finite in f it is eventually surjective. Indeed the two statements are the lower tilting tests Ext¹_B(M_j,T)=0 and Hom_B(M_j,Y)=0 for M_j=coker d_j. The same tests hold for d_j^∨ on the opposite side with torsion pair (D f,D t), since −g_j/r_j→−θ suffices for eventual tests on any fixed finite list. The regular and dual regular sign assumptions also give the injectivity of both differentials themselves. Consequently d,d^∨ are monic, and M,M' satisfy the required perpendicular tests by tensor-duality with finite modules. They have projective dimension at most one on the B sides since after forgetting C their terms are sums of B-projectives. The C-projectivity assertions follow from regularity and the finite presentations over C obtained by forgetting B.

Every finite right B-submodule of a right F-module lies in D t. Indeed by the right perpendicular condition of Claim 95 a right F-module receives no nonzero maps from D f. The finite right submodule therefore lies in (D f)^⊥=D t. The same applies to the right regular module of a stage A by inclusion into F. Passing to the union over finite submodules gives injectivity of W⊗_B d for every right F-module W. Taking W=F gives a resolution of N by finite projectives over S, hence also by possibly infinite projectives over F. The general W proves F-flatness. All of this applies on the opposite side.

At every fixed finite stage A the induced differential is presilting over A⊗ₖCᵒᵖ. Indeed once j is sufficiently large the induced d_j is presilting over A by the two stage signs and 2026-12-20-052134. Any map between the two terms for d over A has coordinate representatives, and the presilting factorization as a sum of a precomposition and a postcomposition is available in each sufficiently late coordinate. It therefore descends to the quotient. For F every such map uses only finitely many coefficients in F, hence is defined over one stage. This proves the assertion for F as well. The dual statement follows by projective duality. The Hom and Ext formulas over S now follow from injectivity of the two differential maps and presilting. Tensoring the dual presentation with N identifies N'⊗_S N with Ext¹_S(N,N).

## Faithfulness and rank

For nonzero W generated by a finite tuple w of size m as a right F-module, take an exhaustion A_j of F and let W_j=Σ_l w_l A_j. Each D W_j is a nonzero object of t. The module W_j⊗_B M is a finite projective right C-module of rank θ[D W_j]>0, by the injectivity proved above and the projective multiplicities of d. Also W_{j+1}/W_j is a quotient of m copies of A_{j+1}/B on the right, with dual in f. Consequently the transition maps

    W_j⊗_B M → W_{j+1}⊗_B M

are surjective by the second tensor test. Their colimit W⊗_F N is finitely generated over C and cannot be zero. If it vanished, a finite generating set at the first stage would vanish together at some later stage, contrary to the positive rank there. Every nonzero module contains a nonzero cyclic module, proving faithful flatness by flatness. In particular N itself is finitely generated on the C side. For W=F the ranks of the successive terms θ[D A_j] decrease to b, the common limiting regular weight. In this case the sequence can start at B, giving N as the quotient of M by a countable increasing union of right C-summands.

Apply the same result on the opposite side. This implies N'⊗_F N≠0. As N is finitely presented over S, flatness there would imply projectivity, impossible by Hom_S(N,S)=0 and nonvanishing. One can see this directly by splitting off the defining relations using purity on their finite generating set. Finally, the projective multiplicity vector of the displayed resolution is θ in B coordinates, so its virtual dimension at μ and the normalized rank of C is θ·μ=0. For the transpose the value has the opposite sign, hence is zero again.

Neither faithful flatness over F nor the presentation over S has been upgraded to flatness over the tensor algebra. Such an upgrade under these hypotheses would contradict the construction.
