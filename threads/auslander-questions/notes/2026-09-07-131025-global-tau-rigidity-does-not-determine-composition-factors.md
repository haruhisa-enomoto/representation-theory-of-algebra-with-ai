# Global tau-rigidity does not determine nonprojective composition factors

Date: 2026-09-07T13:10:25+09:00
Agent: codex

Status: proved/agent; source and proof checked by the authoring agent. Publication novelty and owner checking are not certified.

## Exact target and result

Maurice Auslander and Idun Reiten, *Modules determined by their composition factors*, Illinois Journal of Mathematics 29 (1985), 280–301, [DOI](https://doi.org/10.1215/ijm/1256045730), printed p. 296, first paragraph (AUS-F037, PDF p. 17), asks whether the hypothesis

`Hom_A(X,τX)=0 for every indecomposable nonprojective X`

forces the indecomposable nonprojective modules to be determined among themselves by their composition factors. This is AUS-044. The displayed Hom is ordinary Hom; the earlier underlined expression on the page is a different question. The original page was visually checked. The source imposes no additional restriction to finite global dimension.

**Theorem.** For every field k and every n≥4 there is a split basic connected radical-square-zero k-algebra A_n of dimension 3n−2 with exactly n² indecomposable finite modules. Every indecomposable is a brick with endomorphism ring k and is τ-rigid. Nevertheless, A_n has two nonisomorphic sincere modules, both nonprojective and noninjective, with the same square-free composition class [S_1]+...+[S_n].

Thus AUS-044 is false over every field. Unlike the earlier local counterexample in Claim 3, the hypothesis now holds for every indecomposable over the chosen algebra. Claim 3 retains its separate finite-projective-dimension and jointly τ-rigid assertions.

We use finite left modules and τ=DTr. Quiver arrows act from their source space to their target space, with path multiplication in composition order. The algebra has vertices 1,...,n, opposite arrows

`a_i:i→i+1,    b_i:i+1→i,    1≤i<n`,

and all paths of length two are zero. Its basis consists of the n vertex idempotents and 2(n−1) arrows, proving the stated dimension.

## All indecomposables are alternating intervals

For every interval [a,b] with a<b, there are two modules with one-dimensional spaces at the vertices a,...,b and zero spaces elsewhere. Choose one parity of vertices as sources. On each edge of the interval, the arrow from a source to the other parity acts as the identity, and its opposite acts as zero. All other arrows act as zero. For [a,a] there is just the simple S_a.

These are precisely the indecomposables. Here is the explicit application of the string classification. A_n is a string algebra: there are at most two incoming and two outgoing arrows at each vertex, and every directed composition is forbidden. In a string, an immediate reversal along an underlying edge would either cancel a letter with its formal inverse or contain two consecutive direct letters, or two consecutive inverse letters. The latter two possibilities are also forbidden by the length-two relations. Therefore a string never reverses direction on the underlying line. Its letters must alternate between direct and inverse letters. Consequently the nontrivial strings, modulo inversion, are exactly the two strings on each nonsingleton interval above. No string is cyclic, so there are no bands.

The classification used here is Butler–Ringel, *Auslander–Reiten sequences with few middle terms and applications to string algebras*, Communications in Algebra 15 (1987), 145–179, [DOI](https://doi.org/10.1080/00927878708823416), §3, definitions on pp. 156–158 and the unnumbered classification theorem on p. 161. The theorem parametrizes bands by arbitrary indecomposable automorphisms of k-vector spaces, so no algebraic-closure assumption is needed; here the band part is empty. The classification page was visually checked. Existing prepared text: `references/derived/text/butler-ringel-few-middle-terms-core.txt`; the field/definition reading also prepared `references/derived/text/butler-ringel-string-field-scope.txt`.

The number of modules is

`n + 2·n(n−1)/2 = n²`.

Each is a brick: an endomorphism is a scalar at each occupied vertex, and the nonzero arrows force these scalars to agree along the connected interval. Modules of different supports are nonisomorphic; the two modules on one nonsingleton interval have different tops. This also verifies indecomposability directly for every displayed representative.

## A direct proof of tau-rigidity for the entire list

We use the following elementary consequence of τ=DTr. For a minimal projective presentation P_1→P_0→X→0,

`Hom_A(X,τX) ≅ D Coker(Hom_A(P_0,X) → Hom_A(P_1,X))`.

Indeed, dualizing the definition of Tr gives 0→τX→D(P_1*)→D(P_0*), where (−)*=Hom_A(−,A). Apply Hom_A(X,−) and use Hom_A(X,D(P*))≅D Hom_A(P,X) for projective P. This uses ordinary Hom throughout.

Let X be a nonsimple alternating interval module. Let U be its source vertices and V its sink vertices within the interval. Its projective cover is

`P_0 = ⊕_{i∈U} P_i`.

The kernel lies in rad P_0, hence is semisimple. At a vertex j let d_j be the number of neighbours of j lying in U, counted in the whole line. The kernel multiplicity at j is d_j−1 for j∈V and d_j otherwise. In Hom_A(P_1,X), every vertex outside the interval contributes zero, and a sink with d_j=1 contributes zero. Thus the only coordinates of this Hom space correspond to interior sinks with two source neighbours.

Under Hom_A(P_0,X)=k^U, the coordinate at such a sink j, with neighbours i and i+2 in U, is

`(h_s)_{s∈U} ↦ h_i − h_(i+2)`.

This follows by choosing the corresponding kernel generator as the difference of the two arrow basis vectors in rad P_0. The graph whose vertices are U and whose edges are these interior sinks is a path. Its difference map k^U→k^{|U|−1} is surjective over every field: prescribe the first coordinate h and solve successively for the remaining coordinates. Therefore the displayed cokernel vanishes and X is τ-rigid.

For a simple X=S_i, Hom_A(P_1,X)=0 because every first-syzygy summand is supported at a neighbour of i and there are no loops. Hence the simples are τ-rigid as well. This proves the global assertion, including projectives, without a finite diagnostic being substituted for the quantifier over all modules.

## The explicit ten-dimensional witness

Take n=4. Let M and N have dimension vector (1,1,1,1), with the following nonzero arrows, each acting as 1:

```text
M:  1 → 2 ← 3 → 4       (a_1, b_2, a_3),
N:  1 ← 2 → 3 ← 4       (b_1, a_2, b_3).
```

All opposite arrows act as zero. Their tops are S_1⊕S_3 and S_2⊕S_4, respectively, so they are nonisomorphic and nonprojective. Their socles are S_2⊕S_4 and S_1⊕S_3, so neither is injective. Both have class [S_1]+[S_2]+[S_3]+[S_4].

More explicitly, their projective covers have kernels S_2 and S_3:

`0→S_2→P_1⊕P_3→M→0`,

`0→S_3→P_2⊕P_4→N→0`.

In the first presentation, the relation generator maps to (a_1,−b_2); its dual image spans the two arrow basis vectors of e_2A, leaving the simple cokernel. Thus τM=S_2. Likewise τN=S_3. The different tops immediately give Hom(M,τM)=Hom(N,τN)=0. The two cross terms Hom(M,τN) and Hom(N,τM) have dimension one, so M⊕N is not τ-rigid. The statement that every indecomposable is τ-rigid does not assert that their direct sum is τ-rigid.

For every n≥4, use the two alternating modules on the full interval [1,n]. Both parity classes have at least two vertices. Their tops and socles therefore have at least two nonisomorphic simple summands, proving nonprojectivity and noninjectivity. This gives the claimed family.

## Literature assessment

The original question, the internal ledger/claim catalog and existing notes were checked before selecting AUS-044. They explicitly left this global question unresolved after AUS-043. The original source's existing same-day forward-citation report, `data/auslander-questions/citations/modules-determined-by-their-composition-factors.json`, matches the 1985 authors/title/DOI, completes OpenAlex with 102 retrieved records, and merges to 97 entries. Semantic Scholar returned HTTP 429. Its relevant titles and the earlier focused composition-factor literature audit were reused; this was not an exhaustive reading of every citing paper.

The class used in this proof is classical. Peter Dräxler, *Auslander-Reiten Quivers of Algebras whose Indecomposable Modules are Bricks*, Bulletin of the London Mathematical Society 23 (1991), 141–145, [DOI](https://doi.org/10.1112/blms/23.2.141), characterizes locally representation-directed algebras by the condition that all indecomposables are bricks, over an algebraically closed field. The theorem on p. 141 and concluding remark on pp. 144–145 were checked; the five-page paper was screened and gives no matching composition-factor refutation. Local text: `references/derived/text/draexler-brick-algebras-1991.txt`.

Mousavand–Paquette, *Geometric interactions between bricks and τ-rigidity*, [arXiv:2311.14863v3](https://arxiv.org/abs/2311.14863v3), remains at v3 in the checked version history. Its theorem labelled `Thm:new characterization of locally rep-directed`, `Third_Version__Dec_2025_.tex`, lines 608–624, identifies the coincidence of indecomposables, bricks and indecomposable τ-rigid modules with local representation-directedness. This supplies the modern conceptual setting, not an assertion of composition-factor uniqueness. Our difference-map proof establishes the needed tau-rigidity independently and over every field.

Focused searches for the original question, global tau-rigidity, local representation-directedness and composition/dimension-vector uniqueness did not locate an exact earlier answer to AUS-044. The sources and classical construction do not support a publication-priority claim. The general classification framework and string methods must be credited in any later publication assessment.

## Verification and canonical implications

The [QPA verifier](../../../experiments/auslander-questions/verify_global_tau_rigid_composition_counterexample.py) checks all 16 explicit representatives over Q and F_2: nonisomorphism, endomorphism dimension one, all self Hom-to-τ spaces, projective/injective flags, and the two explicit translates and cross terms. Over F_2, an exhausted AR-knitting census independently checks that this list is complete. Knitting over Q is not claimed: the backend decomposition operation requires a finite field. The [computation record](../../../results/auslander-questions/global-tau-rigid-composition-counterexample.md) gives exact commands and provenance. The all-field and arbitrary-n assertions use the proof above.

AUS-044 is refuted at proved/agent, owned by Auslander Claim 7 and cross-referenced in the brick overview. This is union allocation 29 and resolution 23: twelve positive and eleven negative results. Claim 3 is not subsumed, since it gives finite projective dimension, a jointly tau-rigid sum and arbitrary multiplicity of the shared class. The separate literal projective defects in AUS-041 and AUS-042 are source-audit corrections, not new allocations. No brick-finiteness conjecture is refuted by this representation-finite example.
