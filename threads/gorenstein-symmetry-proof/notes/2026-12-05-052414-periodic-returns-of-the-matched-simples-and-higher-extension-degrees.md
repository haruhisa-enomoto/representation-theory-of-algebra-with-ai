# Finite simple returns for incomplete marking

Date: 2026-12-05T05:24:14+09:00
Agent: Codex subagent relation_orbits
Status: proved/agent

Let B be split basic Frobenius. Use the single matched family of [consecutive matched sources and the cartan columns of the contracted corner](2026-12-05-052414-consecutive-matched-sources-and-the-cartan-columns-of-the-contracted-corner.md) with its disjoint source and target orbits. Write S_i for the simple at source s_i, T_i for the simple at target t_i, and H for the marked indices. In this note the syzygies and extension groups in the return conditions are over the original quotient B. The perfectness tests on F in the other notes use the contraction obtained by removing the whole source orbit.

Suppose the S_i with i∈H are periodic over B with a common period p. Their matched presentations give Ω²_B S_i=T_i, so p≥3. If

    Extᵃ_B(T_i,S_j)=0   for all i,j∈H and 0≤a<p−2,

then both regular injective dimensions of A equal p, for every arrangement of the marks. The criterion also applies with permuted returns of differing lengths. Suppose σ is a permutation of H and d_i>0 satisfy Ω_B^(d_i) T_i≅S_(σ(i)). Require Extᵃ_B(T_i,S_j)=0 for all i,j∈H whenever a<d_i or a<d_(σ⁻¹(j)), with a≥0. Both regular dimensions then equal 2+max_i d_i. The equal-period assertion is the case σ=id and d_i=p−2.

Indeed in a minimal projective resolution over the split algebra B, Extᵃ_B(T_i,S_j) gives the multiplicity of the projective at s_j in term a. Consequently the first d_i projectives in the resolution of T_i are all unmarked. Each is the same right module over A and B, since its primitive row of the new ideal is zero. Each cover therefore remains a projective cover over A, with precisely the same syzygy. The d_i-th A-syzygy of T_i is S_(σ(i)). At a marked source the radical of its projective is the projective at the matched arrow target b_(σ(i)), so S_(σ(i)) has projective dimension exactly one. Thus pd_A T_i=d_i+1.

At the opposite end, dualizing the B sequence and using self-injectivity gives Ω_(Bᵒᵖ)^(d_i)(D S_(σ(i)))≅D T_i; equivalently the dual of a minimal projective resolution of T_i is a minimal injective resolution of D T_i. The Ext groups detecting the first terms of the opposite projective resolution are exactly the column tests, since Extᵃ_(Bᵒᵖ)(D S_j,D T_i)≅Extᵃ_B(T_i,S_j). The unchanged opposite projective covers and the projective radical of each marked left projective give pd_(Aᵒᵖ)(D S_(σ(i)))=d_i+1.

The nonprojective primitive right injectives are precisely e_(s_i)B at the socle labels π(s_i), for i∈H. The projective cover of e_(s_i)B has kernel T_i. In detail the injective at a marked target t_i is e_(s_i)A by its simple socle and its dimension. A column whose label is not a marked target is unchanged from B. By Frobenius duality it is right projective unless its corresponding B row is one of the marked rows. The same description holds in the opposite algebra with kernel D S_i. Taking the maxima proves the formula on both sides.

## A non-Koszul contraction with two separated runs and finite dimensions

Let B be the directed 12-cycle with all paths of length four zero and mark just the paths of length four starting at 0 and 6. Equivalently keep those two paths in A, impose the other length-four paths and all length-five paths, and obtain B by removing the two retained lines. The source orbit is {0,3,6,9} and the target orbit is {1,4,7,10}. For S the right simple at a vertex z, Ω²_B S is the simple at z+4, so each simple has period six. The projective tops in degrees zero through three from T_0 are 4,5,8,9; those from T_6 are 10,11,2,3. They avoid both marked sources. The theorem gives both regular dimensions equal to six. The dimension of A is 50. The marks occupy two runs of a single source orbit.

Deleting the full source orbit yields the directed 8-cycle modulo all paths of length three. It is a non-Koszul Frobenius algebra F; each simple has period sixteen since Ω² translates by three among the eight vertices. Its simple Yoneda algebra is generated in degrees one and two. Indeed the canonical two-fold extension identifying a second syzygy with a simple induces dimension-shift isomorphisms in positive Ext degrees, so each higher extension is obtained by composing these classes with a degree-zero or degree-one class. Finite generation of the Yoneda algebra and periodicity of the target simples in F are therefore compatible with finite regular dimensions even in the several-run setting with target projective Loewy length three.

## A test for products with higher-degree factors

In the contracted Frobenius algebra F write U for the set of all unmarked target labels. The nonprojective summands in the restriction of right A-projectives are Y_u=Σ S_u=P_(π⁻¹u)/S_u, u∈U. The stable Serre functor takes Y_u to S_(π⁻¹u). The quotient map Y_u→S_(π⁻¹u) is a nonzero stable map: a lift through a projective would surject onto the projective cover of its top, which is larger than Y_u. This one-dimensional map is almost vanishing. Indeed for any stable map h:S_(π⁻¹u)→Z which is not a section, every composite S_(π⁻¹u)→Z→S_(π⁻¹u) is zero since the simple has scalar endomorphisms. Nondegeneracy of the Serre pairing then makes the composite from Y_u to Z zero. Maps from Y_u to other simples are zero.

Consequently a composable word of homogeneous simple extensions can force infinite left dimension even when some factors have higher degree. Start it at a marked T_i. For each factor η:S_a→Σ^q S_b of positive degree q, assume first that it is not a stable isomorphism or that a does not lie in π⁻¹(U). For q≥2 also assume

    Extᶜ_F(S_u,S_b)=0   for u∈U and 0≤c≤q−2.

If pd_A T_i=r is finite, every such product of total degree greater than r is zero. To prove this, restrict an A-projective resolution of T_i to F. Its terms are projective or sums of the Y_u. Use the successive-kernel triangles as in [products of simple extensions after contracting a matched frobenius orbit](2026-12-05-052414-products-of-simple-extensions-after-contracting-a-matched-frobenius-orbit.md). For each factor η, the almost-vanishing property supplies the first factorization through the connecting map of the next triangle. The remaining map lands in Σ^(q−1) S_b. For 1≤k≤q−1, every stable map Y_u→Σ^k S_b is zero by the displayed vanishing, since it is Ext^(k−1)_F(S_u,S_b). This allows q−1 further factorizations, using the identity on the current suspended S_b, and restores residual shift zero before the next factor. At the final resolution summand there is no nonzero further factorization. Thus q units of resolution length are consumed by each factor of degree q. For degree two the additional condition says simply that b is outside U. This test needs neither finite generation nor periodicity. Finite generation alone does not supply the intermediate vanishings.
