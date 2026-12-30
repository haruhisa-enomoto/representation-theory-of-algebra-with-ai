# Profinite torsion lattices: precise prior-theorem comparison

Date: 2026-10-03T06:59:51+09:00
Agent: Codex, Windows/WSL bounded novelty follow-through
Status: checked primary-source statements and explicitly identified immediate deductions; mathematical construction remains proved/agent with its existing review provenance. Novelty is not certified.

## Assessment

There is more prior theory than the earlier comparison recorded. In particular, abstract cofinality of finite complete quotients is already a theorem, and profiniteness of torsion lattices is known over finite fields and for affine preprojective algebras in the source's nilpotent-module setting. Do not present profiniteness terminology, the inverse-limit principle, cofinality, or forcing-open restriction as new.

The checked sources did NOT supply the arbitrary-field adaptive completion for an arbitrary prescribed finite M. The smallest possibly new assertion is existence of a finite module-evaluation COMPLETE quotient retaining M. Its strongest current form adds only finitely many bricks of length at most length(M), even when infinitely many bricks of that bounded length exist. This is a modest corollary of the owner's existing solid-cut/brick-label finiteness theorem and known restriction mechanisms, not a proposed new general lattice theory.

## Four statements which must remain separate

| Level | Exact property under consideration | Assessment after this check |
|---|---|---|
| (a) Possibly infinite quotients | tors A is the inverse limit of restrictions to modules of length at most ell. No finite cardinality condition on these quotients. | Explicitly established by Treffinger. |
| (b) Finite complete separation | For T!=U there is a surjective complete lattice map q:tors A->F with F finite and q(T)!=q(U). | Known in important scopes below; no arbitrary-field/all-finite-dimensional-A theorem was identified. Once separation is established, inverse-limit recovery and cofinality are standard prior theory. |
| (c) Actual-module adaptive realization | For every finite M, there is finite N=M+G such that T->t_T(N), valued in ACTUAL submodules ordered by inclusion, is a finite complete quotient. | Not supplied by the general lattice theorems. It follows immediately from existing bounded-length restriction theory when the bounded brick set is finite; the unrestricted adaptive assertion remains the possible contribution. |
| (d) Bounded brick-only form | In (c), G can be a finite sum of bricks B with length(B)<=length(M). | Same known finite-bounded-brick case; the adaptive finite selection without that finiteness assumption remains possibly new. |

Here complete means preservation of arbitrary joins AND meets, including empty families. The target Sol(N) uses its intrinsic lattice operations, not asserted ambient submodule sum/intersection. Level (c) is an existence/cofinal-realization statement, not the false assertion that every prescribed finite complete quotient is exactly a module evaluation (Claim 27 already refutes that).

## Evidence table: theorem statements and hypothesis checks

Statements are normalized to the notation above; source locators identify the exact checked versions. TeX line numbers below are within `references/items/arxiv/<version>/source/`.

| Primary source and locator | Precise relevant statement | Consequence and limit |
|---|---|---|
| [Barkley, *Infinite root systems in algebra and geometry*, Harvard dissertation, April 2025](https://gtbarkley.org/papers/Thesis.pdf), Lemma 2.4.8, pp.32--33; Proposition 2.4.11, pp.35--36 | A family of complete congruences that simultaneously separates every finite subset refines every cofinite complete congruence. Complete lattices separated by finite complete quotients are exactly the inverse limits of finite lattices (with complete homomorphisms). | Our cofinality and abstract inverse-limit deductions are immediate applications, not separate novelty. |
| Same dissertation, Lemma 4.4.6, p.76 | For k=F_p and A a quotient of kQ with Q finite, Tors(rep_fd A) is profinite. | Establishes (b). The counting proof works over any finite field; in particular every finite-dimensional algebra over a finite field is covered. This extension is an immediate deduction, not the literal statement. |
| Same dissertation, Corollary 4.5.3, pp.84--85; conventions pp.63,65,67,75 | If Q is affine, Tors(rep_n Pi_Q) is profinite; k is algebraically closed and rep_n denotes finite-dimensional nilpotent modules. | A genuine infinite-field torsion-lattice precedent, not a theorem for every finite-dimensional A. |
| Same dissertation, Corollary 2.4.28, p.43 | Pairs(X) is profinite iff the two-acyclic factorization system has images/coimages and each x belongs to a finite forcing-open subset. | A criterion; it does not itself prove the required finite subsets exist. |
| [Barkley, *Extended weak order for the affine symmetric group*, 2502.05875v1](https://arxiv.org/abs/2502.05875v1), `main.tex:1921-1955`, `1964-1971` | Cofinite means finite quotient by a COMPLETE congruence; profinite means these congruences separate points. Finite common refinements exist. The total-order and translation-invariant-total-order lattices in the paper are profinite. | Established terminology and examples. The paper does not state a general tors A theorem. |
| [DIRRT, *Lattice theory of torsion classes: Beyond tau-tilting theory*, 1711.01785v4](https://arxiv.org/abs/1711.01785v4), `arxiv-source.tex:1388-1403` (Theorem 3.1, Proposition 3.2), `1028-1031`, `1589-1614`, `2507-2538` | For finite-dimensional A over any field, tors A is completely semidistributive and bialgebraic; its compact elements are tors(X), its cocompact elements are left-perp(X). Arrow-determined complete congruences correspond to forcing-closed arrow sets. For each ideal I, intersection with mod(A/I) is a surjective complete lattice map. | These do not give finite cardinality of a separating quotient. Subfactor constraints on forcing do not imply finitely many brick subfactors. The filtration characterization at `1983-1985` explicitly assumes tau-tilting finiteness. |
| [Reading--Speyer--Thomas, *The fundamental theorem of finite semidistributive lattices*, 1907.08050v2](https://arxiv.org/abs/1907.08050v2), `arxiv-source.tex:2458-2474` (Theorem 6.3, label `thm lattice quotients`); `3230-3252` | Under the image condition, restriction to a forcing-upset C gives a surjective COMPLETE map Pairs(X)->Pairs(C), and all cover-determined complete congruences arise this way. For finite-dimensional A, bricks with the Hom relation model tors A; every object of a torsion class is filtered by bricks of that class. | If C is finite the target is finite. Existence of suitable finite C is additional, not in the restriction theorem. Membership of a finite set of bricks alone does not automatically define a lattice quotient. |
| [Treffinger, *Scattering diagrams for Artin algebras*, 2608.04233v1](https://arxiv.org/abs/2608.04233v1), `main.tex:729-769`, `797-804`, `811-838`, `842-891`, `918-922` | For an Artin algebra, restrictions of a torsion pair to length<=ell determine one another by Hom orthogonality. Distinct restrictions have a separating brick of length<=ell. The restriction maps are lattice epimorphisms and tors A=lim tors_ell A. | Establishes (a). Arbitrary meet preservation on BOTH torsion and torsion-free sides gives completeness of the quotient maps. No assertion that tors_ell A is finite; finite scattering diagrams in this paper are different objects. |
| [Vosmaer, *Logic, Algebra and Topology*, 2010](https://eprints.illc.uva.nl/id/document/11936), Theorem 3.1.26, p.66; Fact 3.1.23, p.63 | A lattice admits a Boolean topological lattice structure iff it is complete, bialgebraic, and sigma-up=iota-up and sigma-down=iota-down (Scott versus corresponding upper/lower topologies). Between compact Hausdorff lattices, continuity of lattice homomorphisms is equivalent to completeness. | The theorem includes extra topology equalities. DIRRT's bialgebraicity alone is not an application of it. A Stone space or inverse limit of finite SETS is not, just for that reason, a finite COMPLETE-lattice quotient construction. The characterization is credited there to Priestley (1984); only Vosmaer's displayed statement/proof was checked directly. |
| [Schroll--Treffinger, *A tau-tilting approach to the first Brauer--Thrall conjecture*, 2004.14221v3](https://arxiv.org/abs/2004.14221v3), `arxiv-source.tex:178-181` | If all finite-dimensional bricks of A have fewer than n composition factors for some n, then A is tau-tilting finite. | This is a GLOBAL bound on all bricks. It does not say there are finitely many bricks of each fixed length. It cannot supply the missing finite-selection step. This is the source cited as ST in Treffinger's approximation introduction. |
| [Asai--Iyama, *M-TF equivalences on the real Grothendieck groups*, 2404.13232v3](https://arxiv.org/abs/2404.13232v3), `M-TFeq6_arXiv3.tex:447-520` | In an abelian length category with finitely many simple isoclasses, the M-TF equivalence classes determine a finite complete rational generalized fan. | Fixed-module finiteness in weight space is known. Complete here means covering the weight space, not preserving arbitrary joins/meets on all tors A. Cited by Treffinger at `main.tex:375`. |

The affine theorem is not silently used for arbitrary quotients of Pi_Q: a complete quotient of a profinite lattice need not be profinite. The table's first four entries were absent from the earlier bounded comparison and materially narrow its novelty boundary.

## Immediate known case: finitely many bounded-length bricks

Fix m=length(M). Suppose S is the finite set of all brick isoclasses of length at most m. Set N=M+direct-sum(S). This yields (d) by the following short deduction from the checked statements, without using the new solid-cut theorem:

1. Membership in S determines T intersect mod(A)_m: every X in T of length<=m is filtered by bricks of T, all of length<=m (RST's `bricks enough` lemma). The same argument gives the inclusion implication between restrictions.
2. Equality of these bounded-length restrictions determines t_T(X) for each X of length<=m: it determines exactly which submodules of X lie in T. It therefore determines t_T(N), summand by summand.
3. Conversely t_T(N) determines T intersect S by the full-summand tests t_T(B)=B. Inclusion of actual torsion parts corresponds exactly to inclusion of the bounded-length restrictions.
4. Thus Sol(N) is order-isomorphic to tors_m A, compatibly with the quotient map. It has at most 2^|S| elements, and Treffinger's two-sided restriction theorem supplies preservation of arbitrary joins and meets.

This is an immediate literature-based deduction (proved/agent as an application), not an assertion that Treffinger states (d) verbatim. It covers finite fields and brick-finite algebras, and more generally each cutoff for which S is finite. Over an infinite algebraically closed field, the Kronecker length-two regular bricks show why the assumption cannot be automatic: they are pairwise Hom-orthogonal, and their generated torsion classes have distinct length-two restrictions. No new enumeration was performed.

## What survives as possibly new

The precise residual assertion is:

    For every finite-dimensional A over ANY field and every finite M,
    choose finitely many bricks B_i, each with length(B_i)<=length(M),
    so that N=M+direct-sum B_i has finite Sol(N) and
    T |-> t_T(N) is a surjective COMPLETE lattice homomorphism.

The mathematical evidence remains [the existing core proof](2026-10-03-020536-core-finite-completion-proof.md) and [brick refinement](2026-10-03-035259-brick-only-completion-source-check.md), with their original differing review scopes. The adaptive closure uses finite branching from the owner's theorem for every newly encountered module, together with strict length descent. It does not take all bounded-length bricks.

The minimal candidate is the unrestricted adaptive realization in (c); (d) is the strongest useful formulation currently supported. General separation in (b) is its corollary, not a separate new inverse-limit theory. The additional claim that forcing predecessors of a fixed brick are FINITE is different from the already-known subfactor/length upper bound; do not advertise the latter as new. The counterexample to exact realization of an arbitrary finite quotient is a different question and was not novelty-audited in this cycle.

No checked prior theorem settles this unrestricted adaptive assertion, but that negative search result is limited. This was a targeted backward/source comparison, not an exhaustive forward-citation audit, a priority certification, or an independent proof audit. Searches and the author's current page were used to discover sources; the table relies on primary bodies, not snippets. No new conjecture or campaign is proposed. Recommended handoff: retain one modest candidate theorem with these explicit prior-art credits and await the parent's decision; do not draft a paper or expand the theory from this check.

## Source preservation and canonical implications

New ignored source downloads: arXiv 1907.08050v2 and 2004.14221v3 (versioned TeX); the two PDFs below. Existing source originals were not edited.

- `references/inbox/barkley-infinite-root-systems-thesis.pdf`, SHA256 `de16a1250bb06028e4d428e93b4d31e27da27e4578e34e9a19fd4a8c4ed059ae`.
- `references/inbox/vosmaer-logic-algebra-topology-2010.pdf`, SHA256 `252a58fd5d8dfc6dc671a9d376a3c5651df64749b62701da81f226483246020d`.

The corresponding `references/derived/text/<slug>.txt` and `.metadata.json` preserve page mapping and provenance. Load-bearing PDF statements were visually checked using `references/derived/pages/torsion-profinite-prior-art/`: Barkley PDF pages 42,45,53,86,94 and Vosmaer PDF page 82. An extra Barkley page 55 was rendered but was not the intended theorem page; the correct page 53 was then checked. The reference metadata refresh and catalog audit passed.

Update Claim 26's provenance and the owning ledger: add the source comparison; credit abstract cofinality/inverse-limit principles; exclude finite-bounded-brick cases from possible novelty. Do not alter the mathematical statement or upgrade its audit status. The separate local-overlap route is shelved under the current explicit instruction; its generic/nongeneric distinction and standard-theory status remain in its owning ledger. No manuscript, computation script, remote push, or unrelated tracked change is part of this checkpoint.
