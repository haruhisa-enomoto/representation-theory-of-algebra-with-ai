# Endotrivial descent for the double cover of M₂₂ at 3

Date: 2026-12-05T17:31:10+09:00
Agent: Codex /root/frobcharacter, with the durable verification package by /root
Status: verified-computationally for the stated matrix and character-table tests. The deductions from them and the cited module structure are proved/agent, without independent or owner review.

Let G = 2.M₂₂ and work geometrically over the algebraic closure of F₃. Its central involution separates the group algebra into two summands, denoted by + and − according to its scalar action. Their numbers of nonprojective geometric simples are both 7. Over F₃ these numbers are 7 and 5. Tensoring with a faithful geometric endotrivial module M exchanges the two summands in the stable category. For each of its four faithful simple choices, the image of the canonical simple system is Frobenius-stable in each block. Its descended rank always equals the rank of its target block.

| Source block, with duplicate dimensions denoting distinct simples | Frobenius orbits on its canonical simples | Frobenius orbits on its M-images | Frobenius orbits on the opposite canonical block |
| --- | ---: | ---: | ---: |
| + full defect, 1, 49a, 49b, 55, 231 | 5 | 3 | 3 |
| + cyclic defect, 21, 210 | 2 | 2 | 2 |
| − full defect, 10a, 10b, 56, 154a, 154b | 3 | 5 | 5 |
| − cyclic defect, 120, 210 | 2 | 2 | 2 |

Over F₉ all these geometric simples and all four M are defined. The two opposite pairs have respectively 5 and 2 simples. Every further field F_{3ᵉ} has the same permutations as F₃ or F₉ according to whether e is odd or even.

## The geometric modules

Let P be a Sylow 3-subgroup, of order 9. For M₂₂ its normalizer is P⋊Q₈. The normalizer in the double cover is its preimage. Its linear characters form C₂×C₄, with subgroup C₂×C₂ obtained from the quotient M₂₂. The Sylow-trivial endotrivial modules are the Green correspondents of all eight linear characters. Four are faithful, two of dimension 10 and two of dimension 154. All four faithful characters have order four and their squares equal the same nontrivial character s. These facts are stated in the characteristic-three subsection for M₂₂ and its covers, lines 1451–1466 of `ETsporadic.tex`. [Lassueur–Mazza, arXiv:1502.05896v2](https://arxiv.org/abs/1502.05896v2)

Write F for cubing coefficients. For every one of these four modules, T = M* ⊗ F(M) has local character s after removal of projectives. In fact T is the 55-dimensional simple in the stable category. The two 10-dimensional modules are dual and exchanged by F. Each ordinary 10-character squares to the ordinary 55-character plus a 45-character of defect zero. Both ordinary constituents reduce to simple modules. Projection by the two block idempotents therefore splits the tensor square as the simple 55 plus the simple projective 45. This identifies the common T, also for the faithful 154s. On the labels of an M-image system, Frobenius acts by S ↦ T ⊗ F(S), with projective summands removed.

The source and vertex data below are those in Danz and Külshammer and in Danz's associated matrices. The Danz group generators are part of each matrix file. [Danz–Külshammer, *Journal of Algebra* 322 (2009), 3919–3949](https://doi.org/10.1016/j.jalgebra.2009.03.035) and [Danz's Mathieu tables, characteristic 3 for M₂₂ and 2.M₂₂](https://users.fmi.uni-jena.de/~susanned/mathieu.html)

## Passage to Green correspondents

For Q equal to a vertex in these tables, set N = N_G(Q). Each restriction of T to N is a linear character plus projective summands. Indeed T is a trivial-source endotrivial, and its restriction to a Sylow subgroup of N is stably trivial. There is a unique nonprojective indecomposable summand V on N. This trivial-source full-vertex summand occurs in the permutation module on the cosets of a Sylow subgroup of N. The normal subgroup Q acts trivially on these cosets, and hence on V. Restricting to Q gives a trivial space of dimension dim V plus a free module. Since T is stably k on Q, Krull–Schmidt gives dim V = 1. Its character is the action of N on the one-dimensional space T^Q / (Σ_{u∈Q}u)T.

The Green correspondent of the projective-free image T ⊗ S consequently equals this linear character times the Green correspondent of S. To see this, restrict T ⊗ S to the vertex normalizer. Its only summand of vertex Q, up to the conjugacy in Green correspondence, comes from the unique Green summand of S. Equivalently use the Green correspondence on the pair of categories modulo the smaller vertices. The stable inverse is the same T and tensoring preserves relative projectivity in both directions, so the vertex stays Q. Distinct Green correspondents certify distinct indecomposable global modules.

On the nonfaithful full-defect block, all five vertices are P. The Green correspondents of the 49s have dimension four, and that of 231 has dimension six. On Danz's ordered generators of N_{M₂₂}(P), the 55-dimensional module gives the local character (1,−1,−1). Twisting the two four-dimensional matrices exchanges their isomorphism classes. Twisting the six-dimensional one fixes it. Thus T acts by (1 55)(49a 49b) and fixes 231. All five source simples are defined over F₃.

On the faithful full-defect block all five vertices are P and all sources are trivial. The four faithful linear characters of the normalizer quotient correspond to 10a, 10b, 154a and 154b. The unique faithful two-dimensional irreducible corresponds to 56. For the uniqueness, the normalizer quotient by P has order 16. The quotient by its central involution is Q₈, accounting for degree squares summing to 8, and the four faithful linear characters account for a further 4. The remaining 4 is the square of degree 2. On every faithful linear ξ, cubing and multiplication by s agree, since ξ² = s. They consequently cancel in T·F. Both operations fix the unique faithful two-dimensional irreducible.

For the two cyclic-defect blocks the vertex is cyclic of order three. On all six Danz generators of its normalizer in M₂₂ the local character of 55 equals 1. This remains true in the double cover. The central kernel has order two and each cyclic 3-subgroup of the quotient has a unique lift, so its normalizer is the full preimage. Thus T fixes each of the four simples. Their modular characters are individually Frobenius-fixed.

All entries of each of the four geometric positive-block Cartan matrices are positive. Every proper subset of simples in one block therefore has empty interior in the terminology of stable-simple-rank Claim 29. For any proper compatible cut, the boundary matching in that claim matches the supported canonical simples. The match respects the two Frobenius actions when the image systems descend. Together with equality for each full block, this also gives equality on the complementary corner. This conclusion concerns compatible cuts of these four blocks under the displayed equivalences.

## Reproduction

From the repository root, run the following command.

```sh
uv run python experiments/stable-simple-rank/m22_frobenius/check.py
```

The six input files in `data/stable-simple-rank/m22_frobenius_inputs/` are unmodified copies of Danz's six characteristic-three M₂₂ matrix files. [The source manifest](../../experiments/stable-simple-rank/m22_frobenius/sources.json) gives a URL and SHA-256 for each copy. The Python script verifies their hashes and transcribes the listed matrices and permutation generators into a temporary GAP input. All character-table and finite-field computations then run in GAP. The test checks the two tensor squares, the positive blocks, the Frobenius permutation, positivity of the Cartan entries, the two local characters, and the indicated Green-module isomorphisms. For the small matrix isomorphisms it solves the linear intertwining equations and tests every element of the resulting finite space for invertibility. Isomorphism and nonisomorphism persist after scalar extension by Noether–Deuring. The character description of the faithful full-defect Green correspondents is supplied by the cited source.

The run completed with GAP 4.11.1 and CTblLib 1.3.1. It returned blockwise counts 3 = 3, 2 = 2, 5 = 5 and 2 = 2. The finite matrix and table statements have status `verified-computationally` for this group, these blocks, these modules and these characteristics and fields. The deductions from the cited module structure and the computations have status `proved/agent`.

The verifier stores its versioned block counts and GAP output in `data/stable-simple-rank/m22_frobenius.json`. On a fresh checkout it retrieves any missing tables from the URLs in the manifest and verifies their hashes before parsing. The calculations use exact finite-field operations in GAP and the published ordinary and modular character tables.
