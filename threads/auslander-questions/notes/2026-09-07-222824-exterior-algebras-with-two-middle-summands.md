# Exterior algebras with two middle summands and large projective radicals

Date: 2026-09-07T22:28:24+09:00
Agent: codex

Status: proved/agent; the stable AR-quiver and representation-dimension inputs are literature theorems. Publication novelty is uncertified.

## The source question

Maurice Auslander and Idun Reiten, *Uniserial functors*, in *Representation Theory II*, Lecture Notes in Mathematics 832 (1980), 1–47, DOI [10.1007/BFb0088457](https://doi.org/10.1007/BFb0088457), Theorem 4.6 on p. 31, prove the following necessary condition. If an Artin algebra A is representation-finite and α(A)≤2, then the radical of every nonuniserial indecomposable projective left A-module or left A^op-module is a direct sum of two uniserial modules. On p. 32 they ask whether the finite-type assumption can be omitted.

Here α(A) is the supremum of the numbers of indecomposable summands, counted with multiplicity, in the middle terms of almost split sequences in mod A. Projective middle summands count. The definitions are on pp. 1–3 and 11. All modules in this note are finite-dimensional, ordinary ungraded left modules.

The exact question was already retained in the thread's reading audit and is now catalogued as AUS-069. It differs from the neighboring AUS-047 question about α(P/U). No answer to that separate quotient question is asserted here. Theorem 4.6 and its question were checked against rendered images of source pp. 31–32, not only OCR.

## Counterexample family

Let k be algebraically closed of characteristic zero, let c≥3, and set

    E_c = k⟨x_1,...,x_c⟩/(x_i², x_i x_j+x_j x_i for i<j).

Write E=E_c and J=rad E. Then

    α(E)=2,  dim_k E=2^c,  dim_k J/J²=c,  LL(E)=c+1,
    repdim E=c+1.

Moreover J is indecomposable and not uniserial. Thus the proposed extension of Theorem 4.6 is false, already for the eight-dimensional exterior algebra on three generators over C. The bound α≤2 controls neither the number of generators of an indecomposable projective radical nor representation dimension.

### The radical and its socle quotient

The ordered square-free monomials form a basis of E. The ideal J consists of the positive-degree elements, and soc E is the one-dimensional space spanned by x_1⋯x_c. The coefficient of x_1⋯x_c in a product gives a nondegenerate associative pairing, so E is local Frobenius and its regular module is the unique indecomposable projective, which is also injective.

The socle of J is the same simple socle as that of E. Every nonzero finite module has nonzero socle; a nontrivial direct-sum decomposition of J would therefore split its simple socle. Hence J is indecomposable. Its top has dimension c, so J and E are not uniserial. In particular J cannot be a direct sum of two uniserial modules. In fact J cannot even be a sum of two uniserial submodules: each such submodule contributes at most one dimension to J/J².

Put H=J/soc E. We give a direct proof that H is indecomposable, needed to count the projective-containing middle term. Let f∈End_E(H), and let F be its induced linear map on the top H/JH, identified with V=span_k{x_1,...,x_c}. The degree-two part of H is Λ²V because c≥3. Applying f to x_i·x_i=0 and comparing degree-two terms gives

    x_i ∧ F(x_i)=0.

Consequently F(x_i)=λ_i x_i. Applying f to x_i·x_j+x_j·x_i=0 gives

    (λ_j−λ_i)x_i∧x_j=0,

so all λ_i are equal. Every endomorphism therefore acts scalarly on the top. The map End_E(H)→k taking this scalar is a surjective ring homomorphism. Its kernel I consists of maps into JH. A product of m such maps takes H into J^mH, since the maps are E-linear; hence I is nilpotent. Thus End_E(H) is local, and H is indecomposable.

### Counting all middle summands

Petter Andreas Bergh and Karin Erdmann, *The stable Auslander–Reiten quiver of a quantum complete intersection*, Bulletin of the London Mathematical Society 43 (2011), 79–90, DOI [10.1112/blms/bdq081](https://doi.org/10.1112/blms/bdq081), [arXiv:0909.5568v1](https://arxiv.org/abs/0909.5568v1), prove that every stable AR component of E has tree class A_∞. Exact local source: `references/items/arxiv/0909.5568v1/source/arxiv-source.tex`, lines 396–412, theorem labelled `codimension`, together with the periodic-component discussion at lines 143–145; alternatively the main theorem at lines 416–428 gives the combined statement. The setup at lines 270–276 specializes to a=2 and q=−1. The paper explicitly works over an algebraically closed field with ordinary finite left modules (line 133).

The translation quiver Z A_∞ and each of its admissible quotients have at most two incoming arrows at every vertex, counting multiplicity. These are ordinary A_∞ meshes, with unit valuations. Thus an almost split middle term has at most two nonprojective indecomposable summands. This stable count alone would not suffice for α(E).

For the unique indecomposable projective-injective E, the standard almost split sequence is

    0 → J → E ⊕ H → E/soc E → 0.

Explicitly, the first map is j↦(j, j mod soc E), and the second is (e,h)↦(e mod soc E)−h, identifying H with its natural submodule of E/soc E. The projective-injective almost split construction, including this middle term, is recalled in Bergh–Erdmann at line 294. The end terms are indecomposable (J has simple socle and E/soc E has simple top). By the preceding proof H is indecomposable, so this middle term has exactly two summands.

There is no other almost split sequence whose middle term contains E. The irreducible maps out of the indecomposable injective E are the components of the quotient E→E/soc E, its minimal left almost split morphism. The quotient is indecomposable here, so any almost split sequence with an E middle summand must end at E/soc E and is the displayed sequence by uniqueness. Every remaining sequence has only nonprojective middle summands and is covered by the stable count. This proves α(E)=2 with projectives included. The opposite algebra is isomorphic to an exterior algebra of the same rank, so the conclusion also holds on the other side.

### Representation dimension

Rouquier's theorem gives repdim Λ(k^c)=c+1. The exact checked source is Raphaël Rouquier, *Dimensions of triangulated categories*, [arXiv:math/0310134v3](https://arxiv.org/abs/math/0310134v3), `references/items/arxiv/math-0310134v3/source/arxiv-source.tex`, lines 5129–5140, theorem labelled `exterior`. The theorem also gives stable-category dimension c−1. Therefore fixed α=2 is compatible with arbitrarily large representation dimension. The numerical representation-dimension formula is Rouquier's result, not a new computation here.

## Literature assessment and verification scope

The construction and the conversion from stable meshes to the full α bound are analytic. No numerical module computation or QPA certificate is used. The proof was checked by the authoring agent; it has not received owner or independent-agent checking.

The original source's same-day forward-citation report was reused: `data/auslander-questions/citations/uniserial-functors.json`, ten OpenAlex records merged to nine works, with Semantic Scholar rate-limited. Butler–Ringel (1987), *Auslander–Reiten sequences with few middle terms and applications to string algebras*, pp. 157–160, gives relevant sufficient conditions. Mariano Suárez-Álvarez, *A simple homological characterization of string algebras of finite representation type*, [arXiv:2105.02948v1](https://arxiv.org/abs/2105.02948v1), source lines 535–573, explicitly retains finite representation type when applying Theorem 4.6. Its stronger hypothesis concerns every extension between indecomposables, not only almost split sequences. Neither checked passage answers the present extension question.

The two Bergh–Erdmann citation commands were:

    uv run python tools/reference_citations.py arxiv:0909.5568v1 --json > data/auslander-questions/two-middle-terms/bergh-erdmann-citations.json
    uv run python tools/reference_citations.py doi:10.1112/blms/bdq081 --json > data/auslander-questions/two-middle-terms/bergh-erdmann-doi-citations.json

OpenAlex returned nine records for its separate preprint-like record and six for the journal DOI; both paginations completed, but Semantic Scholar returned HTTP 429 in both runs. The returned titles were screened. Focused public searches did not locate an explicit attribution of the counterexample to the 1980 question. This does not certify novelty: the decisive AR theorem and even the indecomposability of J/soc E already occur in Bergh–Erdmann. The present conclusion is a direct agent-derived corollary of that literature, with an elementary proof of the radical assertions.

## Canonical implications

- AUS-069 is refuted over C, and over algebraically closed characteristic-zero fields, by the family above. It is promoted from the existing source-passage audit rather than added as a newly invented question.
- Auslander Claim 11 records the family and its unbounded representation dimension. AUS-047 remains separate.
- This is allocation 34 and resolution 27 of the union campaign: fourteen positive results and thirteen refutations at their stated scopes. The positive-level tensor-additivity question from allocation 33 remains open.
