# Literature on nonprojective tau-rigid modules with equal composition factors

Date: 2026-09-07T11:45:29+09:00
Agent: codex

## Question and conclusion

This note assumes familiarity with finite-dimensional algebras, composition factors and the Auslander–Reiten translation τ=DTr. In the thread's left-module convention, AUS-043 asks whether an indecomposable nonprojective module M with ordinary Hom_A(M,τM)=0 is determined among all indecomposable modules by its composition factors. The original question is in Auslander–Reiten, *Modules determined by their composition factors*, Illinois Journal of Mathematics 29 (1985), 280–301, [DOI](https://doi.org/10.1215/ijm/1256045730), printed p. 296, first paragraph (AUS-F037, PDF p. 17). That paragraph was checked against the source image in the [proof note](2026-09-07-111356-nonprojective-tau-rigid-composition-counterexample.md).

There is substantial literature on this problem's surrounding uniqueness questions. The checked papers below do not supply a prior refutation of this exact nonprojective statement. This is a bounded search result, not a claim of historical priority or current publication novelty.

The closest explicit overlap is Peigen Cao's 2025 paper: its introductory example is exactly the two-cycle projective pair from which our smallest nonprojective example is constructed. Thus the projective starting example, and the failure of dimension-vector uniqueness for tau-rigid modules without excluding projectives, are already in print in a preprint. The step making both modules nonprojective tau-rigid modules, and the resulting application to the 1985 question, were not located in the checked sources. Standard triangular-algebra methods may make that step familiar even if this formulation has not been published.

## Checked papers and their scope

### Older composition-factor and rigidity results

1. **Reiten–Skowroński–Smalø, *Short chains and short cycles of modules***, Proceedings of the AMS 117 (1993), 343–354, [DOI](https://doi.org/10.1090/S0002-9939-1993-1136238-4). Proposition 2.1 and Corollary 2.2, PDF p. 5, give uniqueness among all indecomposables for a module outside short cycles. This is a stronger condition than the self-orthogonality in AUS-043. The complete outside-short-chain consequence uses the later Happel–Liu lemma recorded in [SOURCES.md](../SOURCES.md#rss-hl-and-jms-composition-factors-and-short-chains). Local text: `references/derived/text/reiten-skowronski-smalo-short-chains-short-cycles-1993.txt`, lines 253–284.

2. **Andrzej Skowroński and Grzegorz Zwara, *On Indecomposable Modules without Selfextensions***, Journal of Algebra 195 (1997), 151–169, [DOI](https://doi.org/10.1006/jabr.1997.7046). The introduction, printed p. 152, asks whether Ext¹(M,M)=0 implies composition-factor uniqueness and gives a negative example. Its distinguished module P is projective; the second indecomposable N has the same composition factors. This does not meet Auslander's nonprojectivity condition. Theorem 2, printed p. 153, proves that for a strongly simply connected algebra of polynomial growth over an algebraically closed field, indecomposables M,N with [M]=[N] and Ext¹(M,M)=0 are isomorphic. Thus this class satisfies the local uniqueness conclusion even under ordinary rigidity. The paper uses right modules; the class is closed under opposites. Local full text: `references/derived/text/skowronski-zwara-without-selfextensions-1997.txt`. Both the example on PDF p. 2 and Theorem 2 on PDF p. 3 were checked against rendered images because the extracted formulas are damaged.

3. **Ibrahim Assem and Grégoire Dupont, *Modules over cluster-tilted algebras determined by their dimension vectors***, [arXiv:1202.5698v1](https://arxiv.org/abs/1202.5698v1), 2012 preprint. Theorem 1 proves uniqueness when both modules are indecomposable transjective modules over a cluster-tilted algebra. Section 2.2 gives two nonisomorphic nontransjective ordinary rigid modules with the same dimension vector. The source explicitly says these modules do not lift to rigid objects of the cluster category; consequently they are not tau-rigid under the cluster-category correspondence. Their ordinary rigidity is insufficient for AUS-043. Local `references/items/arxiv/1202.5698v1/source/arxiv-source.tex`, lines 97–112 and the subsection beginning at line 204.

### Dimension vectors in tau-tilting theory

4. **Changjian Fu and Shengfei Geng, *On indecomposable τ-rigid modules over cluster-tilted algebras of tame type***, Journal of Algebra 531 (2019), 249–282, [arXiv:1705.10939v2](https://arxiv.org/abs/1705.10939v2), [DOI](https://doi.org/10.1016/j.jalgebra.2019.04.024). For a cluster-tilted algebra of tame type over an algebraically closed field, distinct indecomposable tau-rigid modules have distinct dimension vectors. Both compared modules must be tau-rigid. Local `references/items/arxiv/1705.10939v2/source/arxiv-source.tex`, lines 255–259.

5. **Fu–Geng, *Intersection vectors over tilings with applications to gentle algebras and cluster algebras***, [arXiv:2212.11497v2](https://arxiv.org/abs/2212.11497v2), first posted 2022, version 2 in 2023. For a finite-dimensional gentle algebra over an algebraically closed field, all tau-rigid modules are distinguished by their dimension vectors exactly when there is no even oriented cycle with full relations. Indecomposability is not imposed in this theorem. In its negative direction, Cartan-matrix singularity supplies nonisomorphic projectives with the same dimension vector; those projectives need not be indecomposable. This is not a published nonprojective witness for AUS-043. Our seven-dimensional algebra is not gentle: a cycle arrow has two forbidden successors. Local `references/items/arxiv/2212.11497v2/source/arxiv-source.tex`, lines 340–347 and 1923–1927.

6. **Toshiya Yurikusa, *Dimension vectors of τ-rigid modules and f-vectors of cluster monomials from triangulated surfaces***, [arXiv:2410.00133v1](https://arxiv.org/abs/2410.00133v1), 2024. For the specified finite-dimensional surface Jacobian algebras, equal dimension vectors of tau-rigid modules identify their summands outside a specified projective part. In particular, tau-rigid modules with no projective summands are distinguished among such modules. The source imposes surface/potential hypotheses and compares tau-rigid modules, not an arbitrary second indecomposable over an arbitrary algebra. Local `references/items/arxiv/2410.00133v1/source/dim_tau_surface.tex`, lines 320–356, especially theorem `thm:unique rigid0`.

### Stronger invariants and the closest overlap

7. **Takahide Adachi, Osamu Iyama and Idun Reiten, *τ-tilting theory***, Compositio Mathematica 150 (2014), 415–452, [arXiv:1210.1036v4](https://arxiv.org/abs/1210.1036v4). The theorem labelled `g-vectors are complete invariant` says that g-vectors determine tau-rigid pairs. These encode minimal projective presentations and must not be replaced by composition-factor vectors. Local `references/items/arxiv/1210.1036v4/source/TAUTILTING5.tex`, lines 2401–2408.

8. **Peigen Cao, *Modules determined by their Newton polytopes***, [arXiv:2501.07310v2](https://arxiv.org/abs/2501.07310v2), 2025. Example `ex:A2` uses the algebra with two opposite arrows and both length-two paths zero. Its two indecomposable projectives are nonisomorphic and have dimension vector (1,1). This is our precise projective seed. The main theorem distinguishes indecomposable tau-rigid modules over a finite-dimensional basic algebra over any field by the convex hull of the dimension vectors of their quotients. That invariant has strictly more information than the dimension vector. Local `references/items/arxiv/2501.07310v2/source/main.tex`, lines 194–222 and 234–245. The example retains projectivity and therefore does not itself refute AUS-043.

9. **Cao, *Newton polytopes in cluster algebras and τ-tilting theory***, [arXiv:2602.07929v2](https://arxiv.org/abs/2602.07929v2), 2026. Theorem `B-thm` extends Newton-polytope uniqueness to arbitrary tau-rigid modules over a finite-dimensional basic algebra over an algebraically closed field. Local `references/items/arxiv/2602.07929v2/source/main.tex`, lines 329–332. This gives a general replacement using a stronger invariant, not composition-factor uniqueness.

### Additional screened context

Maria Izabel Ramalho Martins, *Composition Factors of Indecomposable Modules*, Transactions of the AMS 350 (1998), 2009–2031, [DOI](https://doi.org/10.1090/S0002-9947-98-01929-1), studies algebra-wide composition-factor uniqueness and multiplicity-free biserial situations. The introduction and the example in Section 3 were checked for relevance; they do not give the required nonprojective tau-rigid counterexample. Full text was prepared at `references/derived/text/martins-composition-factors-1998.txt`; this was not a line-by-line audit of every proof.

Joseph Reid, *Modules determined by their composition factors in higher homological algebra*, [arXiv:2007.06350v1](https://arxiv.org/abs/2007.06350v1), 2020, generalizes uniqueness under a stronger Hom condition. For an odd d and an additive finite d-cluster-tilting subcategory T in mod Φ, his Theorem B assumes that for all indecomposables s,t in T at most one of Hom(s,t), Hom(t,τ_d s) is nonzero. It concludes uniqueness among indecomposables in T. This is not merely the condition Hom(s,τ_d s)=0. Local `references/items/arxiv/2007.06350v1/source/indexIndctsubcats.tex`, lines 134–158; the standing field is algebraically closed.

Xiaojin Zhang's *τ-rigid modules for algebras with radical square zero*, arXiv:1211.5622v5, was checked at its introduction and examples for a matching counterexample. It supplies useful tau-rigidity criteria; no direct answer to the composition-factor question was identified there.

## Search coverage and provenance

The local reference catalog was consulted before discovery. Discovery used the original work's existing citation report, title/keyword searches and references in the relevant papers, followed by exact source reading for the claims above. Versioned arXiv sources were obtained with the repository helper. The non-arXiv Skowroński–Zwara and Martins papers were read from the owner's Benson archive through repository preparation tools; originals were untouched. The local source catalog was refreshed after adding derivatives.

The original-work report is `data/auslander-questions/citations/modules-determined-by-their-composition-factors.json`. It identifies the original authors/title/DOI and returns 102 OpenAlex records, 97 merged items. Titles and selected plausible works were screened; all 97 papers were not fully read. Semantic Scholar was rate-limited.

This task produced `data/auslander-questions/tau-composition-literature/cao-newton-citations.json` using:

```text
uv run python tools/reference_citations.py arxiv:2501.07310v2 --json > data/auslander-questions/tau-composition-literature/cao-newton-citations.json
```

The command exited 2 because Semantic Scholar returned HTTP 429. OpenAlex identified a 2026 journal record, DOI 10.1016/j.jpaa.2026.108310, with zero indexed citations and complete pagination. This is not evidence of no actual citations: Cao's checked 2026 preprint already cites the 2025 paper. Preprint/journal record fragmentation and provider incompleteness limit this audit. The journal version was not checked; all mathematical citations to that work here refer to arXiv v2.

## Canonical implications

- Claim 3 remains proved/agent and AUS-043 remains refuted by that proof. No source was identified that warrants reclassifying the exact claim as proved/literature.
- Its provenance now explicitly acknowledges Cao's identical projective seed. Any publication framing must distinguish that known example from the nonprojective construction and avoid claiming priority on the basis of this search.
- The stronger hypotheses and comparison classes above must be preserved in future literature summaries. In particular, ordinary rigid counterexamples and arbitrary projective counterexamples are not direct answers to AUS-043.
- AUS-044 and campaign allocation/resolution counts do not change.
