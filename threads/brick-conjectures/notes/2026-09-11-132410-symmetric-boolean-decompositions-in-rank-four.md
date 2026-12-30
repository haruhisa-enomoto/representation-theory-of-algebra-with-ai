# Symmetric Boolean decompositions in the finite gentle rank-four catalog

Date: 2026-09-11T13:24:10.480225+09:00
Agent: /root
Status: verified-computationally over F5; general conjecture open

## Target and allocation

Enomoto's [public Questions, Wide subcategories](https://haruhisa-enomoto.github.io/questions/#wide-subcategories)
conjectures that, for a τ-tilting finite algebra, the wide-subcategory lattice
has a symmetric Boolean decomposition. This strengthens the strongly
Sperner conjecture on the same page. The page was checked September 11, 2026;
internal and focused public searches found no full-scope settlement.
This is allocation 54 under the existing free-pivot broader-brick mandate.
A complete proof for arbitrary τ-tilting finite finite-dimensional algebras,
or one certified counterexample within that class, resolves the target.
All existing owner exclusions persist; no particular family is hard-coded
as the only permitted route. Allocation 53 remains open.

## Definition and certificate proof

A rank-n graded poset P has a symmetric Boolean decomposition if it is
partitioned into images of Boolean lattices B_(n−2j), with each embedding
sending Boolean rank r to rank j+r in P and each cover to a cover in P.
Additional comparabilities inside the image are permitted. This is the exact
definition in Petersen, *On the shard intersection order of a Coxeter group*,
[arXiv:1108.5761v2](https://arxiv.org/abs/1108.5761v2),
`source/arxiv-source.tex`, lines 1663–1675. Lines 1800–1802 explain the
symmetric-chain consequence. Hence such a decomposition implies the strongly
Sperner property.

Every wide lattice in the complete 268-presentation rank-four finite gentle
catalog over F5 has such a decomposition. The certificate contains one B₄
through the ambient simple-supported Serre subcategories, some B₂ pieces
occupying ranks 1,2,3, and singleton B₀ pieces in rank 2.

The independent verifier reconstructs the wide subcategories from the
certified Hom/torsion catalog, using the existing Asai–Pfeifer heart
reconstruction. It checks that every strict inclusion increases intrinsic
rank, that all vertices occur exactly once, that each block has the required
Boolean size and shifted ranks, and that every Boolean cover is an inclusion.
A strict inclusion with consecutive ranks is necessarily a cover. These
checks prove the required decomposition without trusting the SAT solver.
The finite scope is inherited from the complete presentation and module
catalog, not inferred from a search cutoff or a collection of examples.

The verified totals are 268 B₄ blocks, 2,929 B₂ blocks and 1,574 B₀ blocks
across the 268 lattices. The generator used Z3 to choose disjoint diamonds;
the verifier invokes no solver. Commands, provenance and outputs are in the
[manifest](../../../results/brick-conjectures/gentle-rank-four-boolean.md).

## Exploratory scope and remaining gap

The existing scratch catalogs also yielded decompositions for all 122 tested
rank-five cases and for rank-six case indices 0 through 63. The rank-six run
was stopped during case 64, after an unusually long SAT solve, when its
completed cases were repeating positive results. It did not settle case 64
or the remaining 238 cases. These higher-rank inputs and outputs remain
exploratory and do not enlarge the certified claim above.

The scratch directory `.research-scratch/brick-conjectures/boolean/` preserves
`rank_five.py`, `rank-five-results.json`, `rank_six.py`,
`rank-six-results.json` and the logs. The rank-six program resumes by skipping
completed indices. No computation remains running at this checkpoint.
Failure with the canonical full Boolean block would not alone refute the
conjecture: another full block might work. A later
[rank argument](2026-09-11-175015-boolean-blocks-and-the-nonreal-wide-polynomial.md) proves that Boolean blocks in these graded lattices
are join-generated; the earlier warning to the contrary was incorrect.

A subsequent exploratory comparison reused the saved module catalogs for
nine additional acyclic monomial presentations not identical to an entry in
the gentle catalog: source indices 7, 13, 14, 23, 25, 40, 41, 43 and 51 of
`data/g-fan-classification/rank-four-acyclic-monomial-gf5.json`. QPA 0.1.0 over
F5 recomputed Hom spaces; the maintained finite torsion reconstruction and
the same diamond solver gave a decomposition in all nine cases. The QPA
preflight passed first. The command was
`PYTHONPATH=. uv run python .research-scratch/brick-conjectures/boolean/acyclic.py`;
`acyclic-results.json` and `acyclic-log.txt` preserve the output in the same
scratch directory. This does not assert a complete non-gentle census.
The initial parser attempts rejected entries lacking a module catalog and
list-valued action pairs; after filtering to saved catalogs and converting
action pairs to the required tuples, the nine-case run completed.

The next useful distinction is structural: can the canonical Boolean block
be extended uniformly, or can a non-gentle example obstruct every choice?
More similar positive samples do not explain the general decomposition.
A proof needs compatible Boolean blocks that exhaust all ranks, not merely
rank symmetry, γ-nonnegativity or a strong Sperner certificate.

## Canonical implications

Strengthen Claim 34 in its existing coordinate: the same complete finite
catalog has symmetric Boolean decompositions, and hence is strongly Sperner.
Preserve the old Sperner certificate and note as historical evidence.
The general conjecture and the free goal remain open. Totals become
54 allocations and 37 resolutions (16 positive, 21 negative).
