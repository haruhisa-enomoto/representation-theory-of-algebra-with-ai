# FDA23-041. Uniform finiteness for monomial quotients of global dimension at most three

2026-11-21T07:46:39+09:00. Agent proof, independent audit pending.

[Schröer, §13.5, Conjecture 13.36, p. 246](https://www.math.uni-bonn.de/people/schroer/fd-atlas-files/FD_Atlas.pdf#page=246) asks whether, for each fixed finite quiver Q, a uniform bound on the finite global dimensions of **all** admissible quotients KQ/I implies a uniform bound on their vector-space dimensions. [Frozen record](../QUESTIONS.md#fda23-041-finite-global-dimension-bound-forces-finite-dimension-bound). There is no restriction on relation degrees or on the value of the bound on global dimension. We obtain a criterion for this implication and a proof for the entire monomial stratum of global dimension at most 3, for every finite quiver over any field.

**Source checks.** [Happel–Zacharia, §4, Theorem 4.8 and Corollary 4.9 in the authors’ PDF](https://zacharia.expressions.syr.edu/wp-content/uploads/2012/06/Happel-Zacharia-global.pdf) already bound dimensions for quasi-hereditary quotients and consequently for arbitrary quotients of global dimension at most two. Their finite-global-dimension monomial result bounding global dimension *by dimension* has the opposite direction. Their examples with unbounded global dimension and bounded simple count vary the number of arrows. [Orlov, §4, Theorem 4.11 and Example 4.14](https://doi.org/10.4213/rm10139e) likewise uses a varying reverse-arrow space in the long line-chain family; its moduli do not answer this fixed-quiver question. [Claims 18–22](../CLAIMS.md) address specified quivers without the present cutoff on global dimension. [Caranguay-Mainguez–Franco–Reynoso-Mercado–Rizzo (2026)](https://doi.org/10.1007/s00009-026-03126-y) study the unique maximal path hypothesis and homological consequences for special multiserial UMP algebras. Our argument does not assume this hypothesis. No general resolution was located in the targeted literature check. No priority claim is made.

## An order test for arbitrary relations

Use right modules and fix the vertex labels. C has rows [P_i] in the basis of simples, M is the matrix of arrow counts from i to j, and E=C⁻¹ has entries χ(S_i,S_j). Thus C is nonnegative integral and its entry sum is dim A. For any family with fixed number of vertices and finite global dimension (the latter need not be uniformly bounded), the following are equivalent:

1. Dimensions are uniformly bounded.
2. The entries of E are uniformly bounded below.

Indeed, (1) gives finitely many C. For (2), in any sequence with strictly increasing dimensions, Dickson's lemma applied to E translated by a constant matrix yields i<j with E_i≤E_j entrywise. But
```
C_i − C_j = C_i (E_j − E_i) C_j ≥ 0,
```
a contradiction. Dickson's lemma here is just the existence of a coordinatewise nondecreasing subsequence in a sequence of fixed-length nonnegative integer vectors, obtained successively in each coordinate.

In particular a counterexample with g(Q) bounded must have a fixed pair of simple vertices for which the alternating Euler entries tend to minus infinity on a subsequence. Since the degree-one term M is fixed, some odd degree at least three has unbounded simple Ext multiplicities. Merely large relations in Ext² cannot cause the failure. For g(Q)≤2 this recovers the already published bound.

Here is a more flexible version. Suppose that the second syzygies of all simples decompose into modules whose rows of projective Euler coefficients (the alternating sum of projective multiplicities in a finite resolution) are drawn from one fixed **finite** list U. Their multiplicities need not be bounded. Writing N for these nonnegative multiplicities gives
```
E = 1 − M + NU;     (UC)_t = [module of type t] ≥ 0.
```
Discard unused rows, and pass to a subsequence with the same active list; the nonnegativity is only needed there. Comparison N_i≤N_j now gives C_i−C_j=C_i(N_j−N_i)UC_j≥0. This proves uniform boundedness. It uses the actual positivity of the syzygy modules in the algebra being compared, even when their Euler rows have negative coefficients.

## Monomial theorem, all quivers

**Theorem.** For every fixed finite Q there are only finitely many admissible path-generated ideals I with gldim KQ/I≤3. The bound is independent of the field (identify the ideals by lists of paths). In particular the dimension is bounded for all these quotients. The proof uses no bound on the number or lengths of defining relations.

**1. Delete a vertex.** In a monomial algebra the normal paths form a basis. For any positive normal path p ending at v, the map P_v→pA is a projective cover. Its kernel is the direct sum of qA over the prefix-minimal *normal* paths q starting at v with pq=0. This is the disjoint decomposition of the monomial kernel by its first annihilating prefix. Starting with the outgoing arrows in rad P_i gives the complete minimal resolutions of all simples recursively. After deleting a vertex v, a path on the remaining full subquiver is normal exactly when it was normal before. For a remaining path, its minimal annihilating continuations are precisely the old ones avoiding v. Thus a syzygy chain for the deletion is an old chain, and its global dimension cannot increase. This argument allows arbitrarily long path relations.

**2. Bound all projective path ideals’ generating path lengths.** Induct on the number of vertices. The empty quiver is harmless. Every vertex deletion belongs to the already bounded smaller-quiver family by step 1. A positive path p with pA projective has zero kernel in P_v→pA. Every suffix s of p ending at v likewise has zero kernel, because s q=0 implies p q=0. No nontrivial suffix can therefore start at v. Such a closed suffix would act by injective left multiplication on P_v, whereas it belongs to the nilpotent radical and has a zero power. Removing the last arrow of p consequently leaves a normal path entirely in the deletion of v. The lengths of such paths are bounded by the smaller-quiver dimension bound; for instance, all the prefixes of a normal path are linearly independent. There is a common length bound H(Q) on the *actual paths* p in this step, not only on the isomorphism types of pA. If every deletion is zero one can still take H≥1.

**3. Apply the order test.** Each summand qA of Ω²S_i obtained by step 1 has projective dimension ≤1. In
```
0 → ⨁_{r} rA → P_end(q) → qA → 0
```
the kernel is projective, so every nonzero summand rA is projective and is P_end(r). Its generator r has length ≤H by step 2. The r's form a subset of the finite set of paths of length ≤H, without repetitions in this kernel. Hence the projective Euler row of qA is one of the finitely many rows
```
e_end(q) − Σ_{r in T} e_end(r)
```
for subsets T of that finite set. The flexible order test proves uniform dimensional boundedness and closes the vertex induction. Once dim A≤b, every path of length b is zero by radical nilpotence, and an admissible monomial ideal is determined by its normal paths of length <b. There are only finitely many lists. The language and the resolution in step 1 are field-independent.

In particular the same dimension bound holds for any family of nonmonomial algebras on Q admitting a monomial initial ideal whose quotient has global dimension ≤3: normal monomials give equal dimensions. This does not assert the existence of such an initial ideal for an arbitrary algebra of global dimension three.

## A nonmonomial extension and localization of a possible counterexample

For a family on Q of global dimension at most three it suffices to have two uniform bounds: (i) dim A/Ae_vA for every vertex v, and (ii) the top length of **each indecomposable summand** of Ω²S_i. Neither the number of summands nor the lengths of those modules are prescribed. No path-basis assumption is needed.

To prove it, fix e=e_v, T=eAe, with radical eJ(A)e. If dim A/AeA≤b and there are a arrows ending at v, then Ae needs at most 1+ab right T-generators. Indeed modulo Ae·rad T it is spanned by e and by representatives from A/AeA times the last arrow into v. Replacing a coefficient by an element of AeA before that arrow changes the product by an element of Ae·rad T. Nakayama's lemma gives the assertion, and multiplication by e_i gives the same bound on e_iAe. Pick 0≠z in T with (rad T)z=0, for instance in its last nonzero radical layer. If P_v^r injects into a sum of m indecomposable projectives, evaluate on the r copies of z. The images are independent, but in each target P_i they land in (e_iAe)z, of dimension at most 1+ab. Thus r≤m(1+ab). Each summand X in (ii) has pd≤1; the kernel of its bounded-size projective cover is projective, and this injection bounds each of its projective multiplicities. Its Euler row therefore belongs to a fixed finite list, proving the extension by the order test.

There is also a useful consequence of the **original** antecedent g(Q)<∞. For a loopless Q, g cannot increase on deleting a vertex. In fact every finite-global-dimension algebra B on the deletion occurs as a homological quotient of a finite-global-dimension algebra A on Q: retain the relations of B and kill every positive path from the added vertex v back to v. A path traverses v at most once. More precisely paths through v factor uniquely into an incoming segment and an outgoing segment, with the B-relations acting separately on the two segments; segment spaces are copies of Be_i or e_jB indexed by the incident arrows, plus the trivial segment at v. Consequently Ae_v⊗_k e_vA→Ae_vA is an isomorphism and e_vAe_v=k. These normal forms also prove finite dimensionality and admissibility; all sufficiently long paths are zero, as B has nilpotent radical. This ideal is projective on both sides. From 0→Ae_vA→A→B→0, higher Tor_A(B,B) vanishes (in degree one use the tensor factorization and e_vB=0), so derived restriction is fully faithful and gldim B≤gldim A. Conversely, pd_A B≤1, hence every inflated B-simple has pd_A≤gldim B+1; rad P_v is inflated from B, giving pd_A S_v≤gldim B+2. Thus A has finite global dimension as required. A loop admits no finite-global-dimension admissible quotient by the no-loop theorem in this split setting.

It follows that for a vertex-minimal quiver violating FDA23-041 every proper full subquiver has finite g and finite d. For any infinite family on that quiver all *finite-global-dimension* vertex deletions have bounded dimension. In particular, if the family already has global dimension at most three, then either there are unbounded dimensions of deletions of **infinite** global dimension, or the top lengths in (ii) above are unbounded. A failure of both alternatives would prove boundedness. For monomial algebras both alternatives are impossible by the resolution proof.

## An effective bound without an a priori relation-length cutoff

The proof even supplies a terminating (generally expensive) way to compute a bound for a given Q. For each subset of active Euler rows from step 3 introduce the matrices N,C as variables. Require N,C≥0, (1−M+NU)C=1, UC≥0, and each row of UC to have sum ≥1. Actual data meet these constraints. With any subset of coordinates of N fixed as nonnegative integers, there is a finite integer h such that no *real* feasible point has all remaining coordinates ≥h. Otherwise choose an infinite componentwise nondecreasing sequence with all free coordinates tending to infinity. The comparison identity keeps C bounded above by its first value. But
```
N (UC) = 1 − (1−M)C
```
then stays bounded while the row-sum constraint on UC bounds every entry of N by the corresponding row sum on the left. Contradiction. Find such an h by successively testing real polynomial feasibility (quantifier elimination). Branch on a free coordinate and its value in {0,...,h−1}; these finitely many branches cover every integral N. Depth is bounded by the number of coordinates. With all coordinates fixed, invert 1−M+NU if possible. This gives a finite computable list containing all actual Cartan matrices. Empty active set means E=1−M directly. Start with vertex deletions recursively to find H, and use the resulting bound if actual ideal lists are wanted. The symbolic proof does not require performing this enumeration.

## Why the argument does not close the general statement

At monomial global dimension four the summands of Ω²S_i can have projective dimension two. The first annihilators of their generators then give path ideals of projective dimension one. Step 2 bounds lengths of projective generators and step 3 bounds the *types* of these next path ideals, but neither bounds their multiplicity in a kernel. That multiplicity occurs with a negative sign in the Euler row of Ω², so Dickson comparison of the last-stage types alone is insufficient. In fact at a vertex-minimal failure of a uniform bound in the monomial degree-four stratum, the short **path lists** for projective annihilators of pd-one path ideals are finite, on both sides. If the multiplicities of all pd-one types in each kernel were bounded, then the remaining projective children would have bounded multiplicity automatically (their generating paths have bounded length). All Ω² summands would then again have a finite list of Euler rows, a contradiction. Consequently along a subsequence one and the same finite list of short projective annihilator generators, with fixed source and endpoint for the pd-one paths, must occur for arbitrarily many different prefix-incomparable generators of a *single* annihilator. The same obstruction is necessary for the opposite algebras, on a further subsequence. The unbounded number is a multiplicity within one kernel, not just the total number of relations across different kernels. With arbitrary relations the monomial direct-sum and vertex-deletion arguments themselves are unavailable.

For a numerical falsification of a shortcut, take n≥5, M=[[0,3],[3,0]], C=[[n,n−1],[n+1,n]]. Then det C=1, dim recorded by C is 4n, and C⁻¹=1−M+B₂−B₃ for nonnegative B₂=(n−1)1 and B₃=[[0,n−4],[n−2,0]]. The candidate syzygy dimensions C−1, MC−(C−1), B₃C are nonnegative. Thus formal degree-three Betti signs and intermediate dimension positivity alone do not force a bound. These matrices are not asserted to be realizable. In particular the monomial two-vertex case was already excluded by Claim 18.

**再開点。** 一般形では、固定箙と一様な有限大域次元のもとで単純間 Euler 形式の負の部分を抑えれば十分であり、これは必要条件でもある。次に扱うべき最初の境界は、モノミアルの大域次元 4 における、pd 1 の同じ型の主経路イデアルが一つの最小右零化イデアルに現れる重複度である。小さい頂点削除の次元上界を仮定した帰納段階で、この重複度を一様に抑えれば上の証明がそのまま一段延びる。非モノミアルでは、第 2 シジジーの分解因子の射影 Euler 行を有限集合に入れる別の機構が要る。FDA23-041 全体の証明・反例は得ていない。
