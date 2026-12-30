# Endpoint restrictions and bounded middle terms in a split socle heart

Date: 2026-11-27T08:57:28+09:00
Agent: OpenAI Codex (positive)
Status: proved/agent, without independent audit or owner check.

Work over an algebraically closed field. Use the finite heart construction of [Claim 75](2026-11-18-124844-bricks-as-subobjects-after-a-two-sided-socle-cut.md). At a radical socle line I=ka from i to j, with B=A/I brick-finite, an active A-brick X of rank t corresponds in some tilted heart to a triple

    Z = (0 → K=W[−1] → E^t → N → 0),     W=X/IX, N=Ann_X I.

Assume that the canonical two-extension over B has zero class, so E≅S_i[−1]⊕S_j. In particular this holds when A→B has an algebra section. Write D=End(Z), equivalently the algebra of heart endomorphisms preserving K in E^t. The preservation equality used below is D+Mat_t(k)=Mat_t End(E), where Mat_t(k) acts simultaneously on the two middle factors. To recall its orbit argument, the Aut_H(E^t)-orbit of K consists of admissible subobjects with isomorphic endpoints. Having scalar multiplicity-matrix stabilizer is open and holds at K. When A has finitely many bricks of the resulting ordinary vector, this open is the union of finitely many GL_t-orbits, all of dimension t²−1. Therefore the two orbits through K have equal dimension. Their stabilizer group schemes are smooth, being the invertible opens in the relevant linear subalgebras. Equality of the orbit dimensions, with scalar intersection, gives the claimed vector-space sum. Thus the following applies whenever these finiteness hypotheses hold; E-finiteness suffices throughout.

## The two natural representations and indecomposable triples

The projection End(E)→k×k on ordinary cohomology is surjective. It is the semisimple quotient: the two stalks have scalar endomorphisms, Hom(S_j,S_i[−1])=0, and the other off-diagonal entry Ext¹_B(S_i,S_j) is square-zero. Let U,V be the respective multiplicity spaces of S_i[−1] and S_j in E^t. They have dimension t and are naturally left D-modules. Under their fixed k-linear identification, the preservation equality gives a surjection

    D → Mat_t(k),        d ↦ ρ_U(d)−ρ_V(d).

Its kernel contains the identity. The trace pairing with any D-homomorphism U→V or V→U vanishes on all the displayed differences, by cyclicity of trace. Since the ordinary matrix trace pairing is nondegenerate in every characteristic, Hom_D(U,V)=Hom_D(V,U)=0.

In the Krull–Schmidt category of finite heart exact sequences decompose Z=⊕Z_λ^{d_λ}, with pairwise nonisomorphic indecomposable triples. This category is Hom-finite and idempotent complete since idempotents split termwise, so D/rad D≅∏Mat_{d_λ}(k). The middle terms of Z_λ are S_i[−1]^{p_λ}⊕S_j^{q_λ}, with p_λ+q_λ≥1. The multiplicity of the simple D-module of dimension d_λ in U is p_λ, and in V it is q_λ. Indeed a primitive idempotent projecting onto one copy of Z_λ has image of dimension p_λ and q_λ on ordinary cohomology. Its action on the corresponding simple D-module has rank one, and on all other simples zero.

Choose composition flags of U and V. The image of rad D in either endomorphism space is strictly block upper triangular. For U its dimension is at most (t²−Σp_λ d_λ²)/2; for V the analogous bound uses q_λ. The semisimple quotient of D adds at most Σd_λ² to the dimension of the joint image. The trace-surjectivity argument bounds that joint dimension below by t²+1, giving

    Σ_λ (2−p_λ−q_λ)d_λ² ≥ 2.                                         (1)

In particular some indecomposable triple summand has middle term exactly S_i[−1] or S_j. If the endpoints are multiplicity-free with respectively b and c indecomposable types, D/rad D is commutative of dimension ≤b+c: D embeds into End(K)×End(N), with the kernel of reduction to the endpoint semisimples nilpotent. The resulting image is a subalgebra of k^{b+c}. All d_λ=1 in this case, and the same dimension estimate yields t≤b+c−1.

## One indecomposable endpoint

If W is indecomposable, IX=S_j^t is a direct summand of N. In the triple decomposition, only one indecomposable Z₀ carries K, and it occurs once. Every other indecomposable triple has zero subobject, hence is Z_j=(0→S_j→S_j). Write the middle of Z₀ as S_i[−1]^t⊕S_j^q, so Z has t−q copies of Z_j. On each map of triples Z₀→Z_j, the H⁰ map from k^q to k is zero unless Z₀≅Z_j. Otherwise a nonzero such H⁰-map has a section coming from a suitable S_j inclusion into the middle of Z₀; since the source subobject of Z_j is zero this inclusion is a triple map. This would split off Z_j from Z₀, impossible since Z₀ carries K. Therefore the H⁰-space k^q of Z₀ is a D-submodule of V. Its only possible simple constituent is the one labelled Z₀; U likewise has only that constituent. If q>0 a simple quotient of U maps isomorphically onto a simple submodule of k^q⊂V, contradicting Hom_D(U,V)=0. Thus q=0. The other t triples supply S_j^t as a direct summand of N with the canonical inclusion, since they account for all of H⁰(E^t). If N is indecomposable, the dual argument makes S_i^t a direct summand of W via the canonical quotient.

In particular two indecomposable endpoints force W=S_i, N=S_j and t=1. One way to see the t=1 statement directly is that split-local endpoint rings give local restrictions of every idempotent of D. If the heart sequence were nonsplit, any nontrivial idempotent would restrict to (1,0) or (0,1) and split it, so D would be local. The two nonzero D-modules U,V then admit a nonzero map, a contradiction. Once the heart sequence splits, ordinary cohomology gives W=S_i^t and N=S_j^t.

Assume in addition that A→B has an algebra section and A is E-finite. There is no old parallel arrow from i to j in B: the new arrow and an old one would yield a two-arrow Kronecker quotient after killing other vertices, unwanted arrows and the radical square. Hence Ext¹_B(S_i,S_j)=0. With W indecomposable we then have

    X restricted to B ≅ W⊕S_j^t,                 Ext¹_B(W,S_j)=0.       (2)

For the first assertion put L=ker(W→S_i^t). Restrict the B-extension 0→S_j^t→X→W→0 along L→W; its middle term is N and the preceding result splits it. The long exact sequence from 0→L→W→S_i^t→0 identifies the kernel of restriction as coming from Ext¹_B(S_i^t,S_j^t)=0. Thus the original B-extension splits. For the second assertion, restriction from Ext¹_A(W,S_j^t) to Ext¹_B(W,S_j^t) is split surjective by inflation. The open orbit of the isolated brick over the fixed endpoints, from [Claim 176](2026-11-27-072754-extension-orbits-of-bricks-at-radical-powers-and-ideal-submodules.md), lies in the kernel since the B-extension splits. An open subset cannot lie in a proper linear subspace. Dually, indecomposable N gives X restricted to B ≅ N⊕S_i^t and Ext¹_B(S_i,N)=0.

## A fixed finite list of small summands detects unbounded ranks

For each fixed bound b, only finitely many indecomposable triple types with p_λ+q_λ≤b can occur as summands in triples of active bricks when A is E-finite. First fix the heart, the two middle multiplicities p,q and the ordinary heart dimension vector of the subobject. There are finitely many choices at bounded p+q. The subobjects of the fixed middle object P=S_i[−1]^p⊕S_j^q of that vector form a quiver Grassmannian in a finite module category. Isomorphism of their exact triples is equivalence under Aut(P). Consider its subset of points that occur as a summand of a brick triple. The induced Zariski topology on this subset is Noetherian.

For each such point, fix a complementary triple and fix an identification of the resulting middle term with E^t exhibiting the given brick. Direct sum with the fixed complementary subobject is a regular map of Grassmannians. At all nearby subobjects the multiplicity-matrix stabilizer of that sum is still scalar, by upper semicontinuity of the kernel dimension of the map from Mat_t(k) to ordinary linear maps from the subspaces into the quotients. Among occurring points all the summands are admissible: their subobjects are shifts of modules of the chosen torsion class and their quotients are in the torsion-free class. This is inherited under direct summands and closed under direct sums with the fixed complement. Hence the resulting sums are actual bricks on this relative open neighborhood. Their ordinary composition vector is fixed, since the heart dimension vectors determine the ordinary K₀ classes and the common socle rank t is fixed. By brick-discreteness only finitely many isomorphism classes of such sums occur. Isomorphism as A-modules implies isomorphism of their triples, and cancellation of the fixed complementary triple gives only finitely many isomorphism classes for the varying summand. The open neighborhoods so obtained cover the occurring subset. It is quasicompact by Noetherianity, giving a finite subcover. Taking the finite union over the available hearts proves the assertion.

Let c count the resulting fixed triple types with p+q≤2 and let M be the largest of their multiplicities in a given brick triple. Formula (1) gives

    2t=Σ (p_λ+q_λ)d_λ ≤ 2cM + 3cM²,

since p+q≤3(p+q−2) for p+q≥3 and d≤d². Thus along any unbounded split-cut sequence some fixed elementary or length-two middle triple occurs with multiplicity at least a constant times √t along a subsequence. In particular some fixed nonzero ordinary B-module is a repeated direct summand in W or N at that rate. More precisely either S_i repeats in W, S_j repeats in N, or two fixed nonzero ordinary endpoint modules repeat simultaneously in W and N at that rate: a triple with zero subobject must be Z_j, and the one with zero quotient is the pure stalk at i.

The argument does not force the rest of either endpoint to vanish, and the projective trace exclusion for a whole repeated quotient does not apply to an individual repeated summand.
