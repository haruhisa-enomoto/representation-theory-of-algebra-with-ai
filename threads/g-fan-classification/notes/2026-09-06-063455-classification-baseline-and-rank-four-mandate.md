Date: 2026-09-06T06:34:55+09:00
Agent: Codex
Type: literature and handoff

# Classification baseline and rank-four mandate

## Scope and status

This note records the literature inputs and owner direction needed to
begin convex rank-four g-fan classification. The owner requested this
thread and its campaign contract on 2026-09-06 after discussing general
rank-three realization and convex rank-four classification.

The mathematical inputs in “Exact established inputs” were checked against
versioned TeX sources at the indicated locators and have status
`proved/literature`. This is a
statement-and-scope check, not an independent audit of all three papers'
proofs or a reproduction of their computational enumeration.
No new rank-four theorem, enumeration, or algebra computation is claimed.

## Sources

All three papers are by Toshitaka Aoki, Akihiro Higashitani, Osamu Iyama,
Ryoichi Kase, and Yuya Mizuno. Versioned TeX sources and PDFs are local:

- **I. Fans and polytopes in tilting theory I: Foundations.**
  [arXiv:2203.15213v4](https://arxiv.org/abs/2203.15213v4),
  submitted 2022, version dated 7 June 2024.
  TeX;
  PDF.
- **II. Fans and polytopes in tilting theory II: g-fans of rank 2.**
  [arXiv:2301.01498v2](https://arxiv.org/abs/2301.01498v2),
  submitted 2023, version dated 22 May 2023.
  TeX;
  PDF.
- **III. Fans and polytopes in tilting theory III: Classification of convex
  g-fans of rank 3.**
  [arXiv:2508.18678v1](https://arxiv.org/abs/2508.18678v1),
  dated 26 August 2025.
  Introduction;
  preliminaries;
  main proof;
  PDF.

The repository helper fetched I and III and reused the already local II:

```bash
uv run python tools/fetch_arxiv.py 2203.15213v4 2301.01498v2 2508.18678v1
```

The helper updated the source catalog and validated the three selected
items. Source files remain in the ignored reference workspace.

## Exact established inputs

**Conventions.** Use finite-dimensional algebras over a field `k`,
right projectives, and their integral Grothendieck group. A two-term
complex occupies degrees −1 and 0, with g-vector `[T⁰] − [T⁻¹]`.
For basic algebras, rank equals the number of simple isomorphism classes.
See III, `2_Preliminaries.tex`, lines 3–45.

**Equivalence and finiteness.** An isomorphism of sign-coherent fans is
an integral fan isomorphism preserving the unordered distinguished pair
`{σ₊, −σ₊}`. Under this equivalence there are finitely many convex
g-fans in each fixed rank. Convex g-polytopes are reflexive.
See I, `arxiv-source.tex`, lines 3182–3186 and 3668–3686.
The finiteness argument includes the choices of unimodular triangulation
and distinguished cone: forgetting the fan or its marking changes the
classification problem.

**Rank two.** Over every field `k`, every complete sign-coherent fan
in `ℝ²` is realized by an elementary finite-dimensional `k`-algebra.
See II, `arxiv-source.tex`, lines 4348–4362, where the notation denotes
complete fans. The convex cases comprise 16 fans in fixed projective
coordinates, specified by the two independent choices from the four
quadrant sequences in II, lines 4839–4854. They give seven classes under
the stated isomorphism convention; see I, lines 3691–3695, and III,
`1_Introduction.tex`, lines 40–45. Neither count classifies algebras up
to algebra isomorphism.

**Rank three.** For a g-convex algebra with primitive idempotents
`e₁,e₂,e₃`, define `lᵢⱼ` and `rᵢⱼ` as the minimal numbers of
left `eᵢAeᵢ`-generators and right `eⱼAeⱼ`-generators of
`eᵢAeⱼ`, respectively. Set `hᵢⱼ = 0` if
`eᵢAeⱼ ⊆ rad² A`, and `hᵢⱼ = 1` otherwise.
Then the six triples `(lᵢⱼ,rᵢⱼ,hᵢⱼ)`, for `i ≠ j`, determine
the fan. There are precisely 61 convex rank-three classes.
See III, `1_Introduction.tex`, lines 53–90.

The proof classifies orthant pieces, including the exceptional split of
datum `d(10)`, assembles 66 candidates under its necessary restrictions,
constructs 61 realizations, and excludes the other five.
See III, `1_Introduction.tex`, lines 133–179, and
`5_proof_mainthm.tex`, lines 147–241. The 66 are candidates arising
from that reduction, not a count of every convex sign-coherent rank-three
fan. The five exclusions show that universal realization already fails
for complete sign-coherent rank-three fans, even in the convex class.

**Mutation bound.** For adjacent maximal cones of a g-fan, with exchanged
indecomposable summands `X,Y` and common summands `T₁,…,Tₙ₋₁`,
one has

```text
g(X) + g(Y) = Σᵢ aᵢ g(Tᵢ),    aᵢ ∈ ℤ≥0.
```

For a g-finite algebra, convexity is equivalent to `Σᵢ aᵢ ≤ 2` for
every such mutation. Thus the same total bound applies in rank four,
where there are three common summands. See III,
`2_Preliminaries.tex`, lines 95–110 and 252–273.

**Reductions.** Idempotent corners `e_I A e_I` and algebras obtained
by Jasso reduction at a two-term presilting complex of a g-convex
algebra are g-convex. The corner fan is identified with the subfan in
the corresponding coordinate subspace; a Jasso reduction uses a quotient
of the star, not that coordinate subfan.
See III, `2_Preliminaries.tex`, lines 176–214 and 276–343.
These results provide necessary lower-rank constraints and do not assert
that compatible lower-rank fans determine a realizable larger fan.

## Unresolved literature check

Initial web discovery did not locate a full general rank-three
characterization or a convex rank-four classification. Paper III itself
states the general realization problem and treats the convex rank-three
special case: `1_Introduction.tex`, lines 19–49.

The forward-citation command

```bash
uv run python tools/reference_citations.py arxiv:2508.18678v1
```

exited with code 2: Semantic Scholar returned HTTP 429 after retries,
and OpenAlex failed to resolve an exact title match. Its zero returned
citations do not establish zero actual citations. The search therefore
does not certify that rank four remains unsolved in later literature.
Complete this check early in the campaign.

A targeted search of thread Markdown by the linked arXiv ID,
series title, and convex g-fan terminology found no existing owning
thread or repository resolution before this thread was created.

## Starting research question

Under coordinate permutations and simultaneous sign reversal, the mixed
rank-four orthants have two types: 3+1 and 2+2. This elementary sign count
identifies a new type absent in rank three. Determining what algebraic
data specify these pieces and control their assembly is the proposed
first rank-four question. Neither sufficiency of the rank-three data nor
feasibility of a complete enumeration has been established.

## Canonical implications

Create the owner-authorized `g-fan-classification` thread with the exact
convex rank-four campaign in [CAMPAIGN.md](../CAMPAIGN.md).
Its ledger carries the established literature boundary and the open
first milestone. Rank-four classification remains open; the source
baseline supplies ingredients, not a campaign resolution.
