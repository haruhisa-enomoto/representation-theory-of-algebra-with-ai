# Literature and novelty of the large-indecomposable theorem

Date: 2026-09-06T10:22:07+09:00
Agent: codex
Status: dated literature assessment; the mathematical result remains proved/agent

## Conclusion and exact comparison

No earlier theorem matching the full algebraically closed field statement
was located. The result is a plausible publication candidate, but this is
a bounded negative search, not a certification of novelty or an independent
certification of the proof.

The statement under comparison is [Claim 1](../CLAIMS.md): for every
representation-infinite finite-dimensional algebra A over an algebraically
closed field k, there is a finite integer n_A such that every infinite
cardinal κ occurs as dim_k M for an A-module M satisfying

    End_A(M)/J(End_A(M)) ≅ k,   J(End_A(M))^n_A = 0.

Here J denotes the Jacobson radical. In particular M is indecomposable.
The [proof](2026-09-06-095743-large-indecomposables-by-coverings.md) allows
all algebraically closed characteristics. The arbitrary-field Atlas
conjecture remains open here.

The prospective contribution is the passage from classical large
Kronecker modules and structural reductions to this statement for every
A. Large Kronecker bricks, full exact embeddings for familiar subclasses,
and locality arguments for finitely supported gradings already have
substantial literature. They should not be presented as new in themselves.

## Closest earlier results

1. **Göbel–Simson (1999).** “Rigid families and endomorphism algebras of
   Kronecker modules,” *Israel J. Math.* 110, 293–315,
   DOI [10.1007/BF02808185](https://doi.org/10.1007/BF02808185).
   Corollary 1.3, p. 296, supplies Kronecker bricks with both vertex
   dimensions equal to any prescribed infinite cardinal, over any field.
   Both arrows are injective and their images span the target. This is
   exactly the large-module input of our proof, not a new construction.
   The source image was checked; see `GS99` in [SOURCES](../SOURCES.md).

2. **Simson (2002, 2003).** “An endomorphism algebra realization problem
   and Kronecker embeddings for algebras of infinite representation type,”
   *J. Pure Appl. Algebra* 172 (2002), 293–303,
   DOI [10.1016/S0022-4049(01)00159-1](https://doi.org/10.1016/S0022-4049(01)00159-1).
   The publisher abstract explicitly restricts the main equivalence to
   loop-finite or strongly simply connected algebras over an algebraically
   closed field. It gives full exact finite Kronecker embeddings and
   arbitrary endomorphism-algebra realization in that scope.
   “On large indecomposable modules, endo-wild representation type and
   right pure semisimple rings,” *Algebra Discrete Math.* (2003), no. 2,
   93–118, [journal record](https://admjournal.luguniv.edu.ua/index.php/adm/article/view/960),
   Theorem 2.8, pp. 101–104, collects substantial positive subclasses.
   These sources do not state the full theorem for arbitrary A over an
   algebraically closed field. The 2003 local derivative is
   `references/derived/text/simson-large-indecomposables-2003.txt`.

3. **Simson (2005).** “On Corner type Endo-Wild algebras,”
   *J. Pure Appl. Algebra* 202, 118–132,
   DOI [10.1016/j.jpaa.2005.01.012](https://doi.org/10.1016/j.jpaa.2005.01.012).
   Theorem 3.1, p. 125, asserts the large-indecomposable conjecture for
   split radical-square-zero algebras, split local algebras, specified
   group algebras, and special biserial algebras. Corollary 3.6, p. 129,
   asserts arbitrary endomorphism-algebra realization modulo a
   square-zero ideal for these classes. Thus even the radical control has
   a strong published precedent. These are checked published statements;
   this novelty audit is not an independent verification of every proof
   in that paper. Our proof of the band case is independent of its
   special-biserial argument. Local full derivative:
   `references/derived/text/simson-corner-endo-wild-2005-complete.txt`.

4. **Bongartz (2023 version).** “Representation embeddings and the second
   Brauer–Thrall conjecture,” [arXiv:1611.02017v5](https://arxiv.org/abs/1611.02017v5).
   The finite-module constructions and structural division in source
   lines 193–300 and 855–896 are the other main inputs. They do not by
   themselves assert preservation of arbitrary-dimensional
   indecomposables. Our additional argument controls the endomorphisms
   of particular large bricks after push-down. The finite convex support
   of a module must be distinguished from finite-dimensional vertex
   spaces. The exact source is
   `references/items/arxiv/1611.02017v5/source/arxiv-source.tex`.

## Two misleading apparent settlements

**Ringel's “tame is Wild.”** In “Infinite length modules. Some examples as
introduction,” *Infinite Length Modules* (2000), pp. 1–73, the discussion
on pp. 40–41 explicitly distinguishes the slogan from its precise scope:
strictly tame algebras, admitting a full exact embedding of all Kronecker
modules, are Wild. The extension to all tame algebras is described as an
expectation. Therefore the slogan cannot be cited as a prior solution of
the general problem. Checked against the
[author's survey](https://www.math.uni-bielefeld.de/~ringel/opus/infinite.pdf),
with reusable derivative
`references/derived/text/ringel-infinite-length-modules-2000.txt`.

**Iovanov's old wild-case claim.** The current
[arXiv:1803.00173v2](https://arxiv.org/abs/1803.00173v2), dated 11 May 2018,
retains the large-module conjecture and the question of extending
representation embeddings from finite to arbitrary modules, at source
lines 775–795. Its earlier proposed proof for all wild algebras survives
only as commented-out TeX, starting at lines 813ff. The arXiv version
comment records a correction to the last application. Earlier talk
abstracts and third-party records still advertise the removed assertion;
they cannot replace the current text. The arXiv abstract title is “On the
infinite tame-wild dichotomy conjecture and related problemns”; the TeX
title is “The tame-wild dichotomy conjecture for infinite dimensional
algebras.” Both titles matter for discovery.

## Graded-ring precedents

Camillo–Fuller, “On graded rings with finiteness conditions,”
*Proc. Amer. Math. Soc.* 86 (1982), 1–5,
DOI [10.1090/S0002-9939-1982-0663852-5](https://doi.org/10.1090/S0002-9939-1982-0663852-5),
Theorem 1, proves locality for a Z-graded ring whose degree-zero ring is
local and whose grading has finite support modulo the radical. In
particular it handles the finite-support Z-graded locality situation
without finite-dimensional homogeneous components. The theorem and the
explicit Z convention were read in the
[author-uploaded full text](https://www.researchgate.net/publication/303334110_On_graded_rings_with_finiteness_conditions).
The publisher endpoint was inaccessible. Their Corollary 2 concerns
indecomposability of finitely graded modules with chain conditions on
homogeneous submodules. Gordon–Green's earlier “Graded Artin Algebras,”
*J. Algebra* 76 (1982), 111–137, provides the antecedent finite-module
results; its introduction was checked in the Benson derivative
`references/derived/text/gordon-green-graded-artin-1982.txt`.

These do not, in the checked passages, state our general covering-group
lemma or its explicit nilpotence bound. This does not establish that
either refinement is new. Broader finite-support graded-ring literature
also exists, including Clase–Jespers–del Río, “Semigroup-graded rings with
finite support,” *Glasgow Math. J.* 38 (1996), 11–18,
DOI [10.1017/S0017089500031190](https://doi.org/10.1017/S0017089500031190).
Only its publisher extract was checked; no exact theorem from it is
being asserted here. A paper should credit the classical mechanism and
avoid claiming a new graded-ring theorem without a separate comparison.

## Search coverage and limitations

The local catalog was consulted before discovery. Public searches covered
the exact large-indecomposable wording, Simson's conjecture, Brauer–Thrall
3, endo-wildness, and recent-year variants. Citation searches used the
repository helper with all returned pages, unless a provider failed.

- Simson 2005: the same-day completed search returned 34 Semantic Scholar
  and 29 OpenAlex records, merged into 38. Titles were screened and the
  plausible broad follow-ups were checked against their current text or
  primary abstract; this was not a full reading of all 38 papers.
- Simson 2003: a retry still encountered Semantic Scholar HTTP 429 and no
  exact OpenAlex title resolution. This citation neighborhood remains
  incompletely checked.
- Iovanov 2018: Semantic Scholar returned one citing work. An OpenAlex
  retry using the arXiv abstract title resolved the earlier title mismatch
  and returned three records, including a journal-issue record. The
  identifiable papers concern automorphic Lie algebras and elementary
  properties of quiver representations; no full settlement was found.
- Bongartz: the same-day completed eight-record merged citation check
  was reused. Bautista–Pérez–Salmerón's arXiv:2406.03370v2 is already held
  and distinguishes its finite-module/endolength conclusions.
- Relevant newer leads included Nakamura's arXiv:2209.15630v1 and
  Frankland–Stanley's multiparameter persistence paper. Their primary
  abstracts concern different scopes. Guil Asensio–Cortés
  Izurdiaga–Torrecillas, *Forum Math.* 22 (2010), 485–507,
  DOI 10.1515/forum.2010.026, gives large nontrivial separable objects
  under GCH in its publisher abstract; that is not the asserted
  indecomposability theorem. Fernández-Alonso–Gavito–Pérez-Terrazas's
  preradical paper was identified and screened from available excerpts;
  its publisher full text was not accessible.

The citation JSON files are disposable discovery records under
`.research-scratch/auslander-reiten-smalo-book-problems/`, with names
`simson-corner-citations.json`, `simson-large-citations-novelty.json`,
`iovanov-bt3-citations.json`, and `iovanov-bt3-openalex-title.json`.
This note preserves their material coverage and failures. Successful
pagination is not universal bibliographic coverage.

## Canonical implications

Claim 1 stays proved/agent. FDA23-002 stays Partial because its frozen
field scope is unrestricted. The general algebraically closed statement
is plausibly new on this search, while its ingredients and substantial
subclasses are classical. The next publication-relevant step is an
independent mathematical audit of the arbitrary-module transport,
especially the covering endomorphism decomposition and band construction.
This recommendation does not authorize paper drafting or external contact.
