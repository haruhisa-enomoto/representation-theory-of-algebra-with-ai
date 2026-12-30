# Ordered traces on one simple top and a continuum of minimal epimorphisms

Date: 2026-11-28T00:54:15+09:00
Agent: OpenAI Codex, lead
Status: proved/agent, pending independent audit and owner check.

Let A be a finite-dimensional algebra over any field k. For an ordinary simple left module S put F_S(M)=DS⊗_A M, naturally dual to Hom_A(M,S) when M is finite-dimensional. In the split basic case this is the S-coordinate of the top of M. For a finite T and x∈F_S(T) define the coherent subfunctor

    J_(T,x)(M) = {F_S(h)(x) : h:T→M} ⊆ F_S(M).

It is a subspace since h varies linearly. Every coherent subfunctor of F_S has this form. Indeed, take an epimorphism from a finite representable onto the subfunctor, and use Yoneda to identify the composite into F_S with x. Inclusion between two such functors is the existence of a map between the finite test modules sending the marked tensor of the larger functor to that of the smaller. The test for a quotient f:B→S is exactly whether the functional f on F_S(B) vanishes on J_(T,x)(B).

**Theorem.** In E-finite type, every infinite set of pairwise nonisomorphic finite bricks has a sequence of different members Bᵢ and a single ordinary simple S with the following property. There are coherent trace subfunctors J_q⊂F_S, nested in the order of the dyadic rationals in (0,1), such that for every q<q′ there is c(q,q′)>0 and

    dim J_q′(Bᵢ) − dim J_q(Bᵢ) ≥ c(q,q′) dim Bᵢ

for all sufficiently large i. The endpoints can be included as J₀=0 and J₁=F_S. Every real cut in this one chain is realizable by choosing quotient markings on the same underlying sequence. Moreover the chain yields continuum many distinct, strictly ordered right minimal epimorphisms to S. All their sources and kernels are pure-injective. Their sources have no finite-dimensional direct summands or nonzero endofinite direct summands.

Conversely, over every field A is E-infinite if and only if it admits an infinite family of distinct finite bricks on which no such sequence and simple admit a dense chain of traces with eventually strict gaps. Requiring positive proportional gaps instead gives the same equivalence.

## Positive gaps visible on a common sequence

If the P_S are the projective covers of the simples, the decomposition of projective covers of B gives

    dim B ≤ Σ_S (dim P_S) dim Hom(B,S) / dim End(S).

Thus some S has dim F_S(B)≥c dim B on an infinite sequence, for c>0 depending only on A. Fix a free ultrafilter on the sequence and write r(H) for the limit of dim H(B)/dim B for any coherent functor H. These ratios are bounded by a fixed constant for each H, and evaluation is exact. The [finite filtration theorem](2026-11-27-210742-torsion-pair-cores-at-the-boundary-of-finite-bricks.md#one-finite-coherent-filtration-for-all-sufficiently-late-bricks) applies over every field in E-finite type. In any interval of coherent subfunctors U⊂V with gap δ=r(V/U)>0, filter V/U with factor ranks at most δ/4. A partial sum first reaching δ/2 has rank between δ/2 and 3δ/4. Its inverse image splits the interval into two whose gaps are at least δ/4. Iterating on adjacent intervals gives the stated dyadic chain, exactly the subdivision argument of [the local pp-dimension result](2026-11-27-211841-local-pp-dimension-and-continuum-at-the-brick-boundary.md). Select a subsequence on which each of the countably many gaps is eventually at least half of its positive ultralimit. The same subsequence works for all real cuts.

Fix 0<r<1. For any finite list of dyadics, vanishing on all J_q(Bᵢ) with q<r on that list and nonvanishing on all J_q′(Bᵢ) with q′>r on it requires only separation of two nested subspaces, using the endpoints when one side of the list is empty. On every sufficiently late Bᵢ the two are strictly nested. Such a linear functional exists over every field, and being nonzero it is an epimorphism to S. Taking successively longer finite lists gives markings on the sequence with the prescribed eventual answers at all q≠r. The same reasoning realizes all finite branches of the binary search among dyadic cuts on each sufficiently late Bᵢ.

## Strict factorization at all real cuts

For r∈(0,1) allow at index i all nonzero linear functionals f on F_S(Bᵢ) killing U_r(Bᵢ)=Σ_(q<r) J_q(Bᵢ). There are such f at every sufficiently late index. Choose dyadics u,v with r<u<v<1. Then U_r(Bᵢ)⊆J_u(Bᵢ)⊊J_v(Bᵢ) eventually. Form the subfunctor I_r⊂Hom(−,S) by intersecting over the tails in i the sums of images of all their allowed markings. Apply the [filtered reduced-product theorem](2026-11-28-004639-simple-quotients-and-the-minimal-morphism-of-a-family-of-bricks.md) on the index set of eligible pairs (i,f), with the filter given by tails in i. It realizes I_r by a right minimal epimorphism a_r with the asserted purity and finite-summand properties. If a nonzero endofinite summand occurred, the brick-boundary criterion would contradict E-finiteness.

If r<s then I_s⊆I_r. For strictness choose dyadics r<u<q<s and write J_q=J_(T,x). Every marking for s annihilates J_q(Bᵢ), so x annihilates I_s(T). For every sufficiently late i, J_q(Bᵢ) is larger than U_r(Bᵢ), so some allowed marking for r is nonzero there. Thus x does not annihilate any tail sum defining I_r(T). Those sums stabilize on this finite test, hence x does not annihilate I_r(T). This proves I_s⊊I_r. By right determination on all finite tests a_s factors through a_r and a_r does not factor through a_s.

## Why bounded endolength prevents such a chain

If A is E-infinite it has an infinite family of finite bricks of bounded endolength by [the fixed-endolength theorem](2026-11-18-113801-missing-g-vectors-and-stable-bricks-over-arbitrary-fields.md). Every J_(T,x)(B) is an End_A(B)-submodule by functoriality. The End_A(B)-length of F_S(B) is bounded by m times the endolength of B, since DS is generated by some fixed m elements as a right A-module and F_S(B) is a quotient of Bᵐ as an endomorphism module. On this family a uniform bound therefore holds for the number of strict inclusions in a nested chain evaluated at any member. Taking more dyadic gaps than that bound excludes even eventual strictness on a common subsequence. Conversely, if E-finiteness holds, the first part supplies positive proportional gaps for every infinite family. This proves the equivalence.

## Canonical implications

Claim 226 records the common sequence, ordered minimal epimorphisms and all-field criterion. The remaining implication is to select one infinite brick family avoiding this ordered behavior from the assumption of brick-infinitude alone.
