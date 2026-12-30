# Publication-novelty assessment for the P8 corollary

Date: 2026-09-06T07:57:48+09:00
Agent: codex

## Assessment

The [P8 proof](2026-09-06-074728-finite-indecomposable-factor-modules.md)
is a valid short corollary of prior literature. This audit identifies no
substantive mathematical addition supporting a standalone research-paper
novelty claim. The algebraically closed result, including the fixed
indecomposable source, fixed indecomposable kernel, and linear pencil
of pairwise nonisomorphic indecomposable cokernels, follows formally
from a theorem publicly available since 7 November 2016.

An explicit source stating the P8 characterization itself was not found.
That negative search result must not be confused with evidence that
the characterization is publishably new. At most, the connection to
the book's numbered problem may be an unrecorded observation; even
that attribution claim is unestablished.

The existing proof retains its proved/agent status and provenance.
No exact matching theorem is being assigned proved/literature here.
The novelty assessment is an editorial judgment based on the precise
overlap below, separate from the correctness of the corollary.

## Prior literature and exact overlap

### Bongartz: the entire transport argument was available in 2016

Klaus Bongartz, *Representation embeddings and the second Brauer--Thrall
conjecture*, [arXiv:1611.02017v1](https://arxiv.org/abs/1611.02017v1),
submitted 7 November 2016. The versioned source was fetched in this
audit with `uv run python tools/fetch_arxiv.py 1611.02017v1 --source-only`.
Checkable locators in
`references/items/arxiv/1611.02017v1/source/arxiv-source.tex`:

- Lines 53--64: algebraically closed field, finite-dimensional left
  modules, and the definition of an exact k-linear representation
  embedding preserving indecomposability and reflecting isomorphism
  classes.
- Lines 669--683, Theorem 6: the embedding
  F: rep' K₂ -> mod A for every representation-infinite
  finite-dimensional A. The domain omits only the simple injective
  as a direct summand.
- Lines 973--983: a lemma explicitly studies indecomposable X,Y and
  independent f,g: X -> Y for which every nonzero af+bg is injective,
  with indecomposable cokernels distinguished by projective parameters.
  Here the target category is Kronecker modules and the lemma assumes
  characteristic zero; it shows that this pencil mechanism is already
  part of the paper's mathematics.

For the P8 consequence, take the classical exact sequences

`0 -> (0,k) -> (k,k²; e₁,e₂) -> (k,k; -t,s) -> 0`,

where the injection at the sink has image k(s,t). Applying the stated
F gives every feature of the recorded P8 claim. All three terms are
in rep' K₂, and k-linearity transports the two-dimensional pencil.
Thus neither fixing the source nor fixing the kernel nor retaining
the linear parameter introduces an additional mathematical ingredient.

The split-field extension is explicit in
[v5](https://arxiv.org/html/1611.02017v5#S5.SS1), revised 27 May 2023:
local source lines 754--769. It is absent from the corresponding
passages of the checked v1 and v4 sources. This audit dates the
algebraically closed implication to 2016 and the explicitly stated
split extension to v5; it does not backdate that extension to v1.

The arXiv record has no journal reference. A checked 2025 published
follow-up, Calvin Pfeifer's *Remarks on τ-tilted versions of the second
Brauer--Thrall conjecture*, bibliography entry 8, still cites Bongartz's
work as a preprint (DOI [10.1112/blms.70048](https://doi.org/10.1112/blms.70048);
bibliography read in the University of Cologne's published PDF). No
journal version of Bongartz's paper was identified. Publicly posted
preprints nevertheless constitute prior mathematical work for this
novelty assessment.

### Ringel: the elementary quotient family is explicitly published

Claus Michael Ringel, *Free submodules of indecomposable modules*,
Archiv der Mathematik 83 (2004), 17--22,
DOI [10.1007/s00013-004-0841-5](https://doi.org/10.1007/s00013-004-0841-5).
The published article was read from the owner's Benson original:

`[local literature archive: r/ringel_cm/free-submodules-of-indecomposable-modules.pdf]`.

On printed p. 21, section 3, Ringel explicitly observes that the
indecomposable projective Kronecker module of length three has
infinitely many isomorphism classes of factor modules. He gives the
dual injective-module statement as well. The paper's larger conjecture
concerns subfactors of every sufficiently large indecomposable, not
the P8 quantifier about quotients of each fixed indecomposable.

The publication identity and the exact paragraph were checked using
PDF pp. 1 and 5. Reusable text:
`references/derived/text/ringel-free-submodules-indecomposable-modules.txt`.
Printed p. 21 was also visually verified in the repository-rendered
page image. The author's
[publication list](https://www.math.uni-bielefeld.de/~ringel/publ2000.html)
independently identifies the 2004 journal article, entry 134.

## Search boundary

The audit began with the local catalog and the previous proof's source
audit, then used exact wording and variants involving indecomposable
factor modules, indecomposable quotients, P8, problem 8, and finite
representation type. It checked the original book paragraph and a
public book copy retaining that paragraph. A full edition-by-edition
book comparison was not performed.

The same-day Bongartz forward-citation check already exhausted both
enabled providers: 8 Semantic Scholar records and 3 OpenAlex records,
merged into 8 records, including two versions of the Pfeifer work.
Its plausible follow-ups were examined in the original proof audit.
That completed check was reused rather than repeated minutes later.

A new forward-citation check for Ringel's published article used
`uv run python tools/reference_citations.py doi:10.1007/s00013-004-0841-5 --json`.
OpenAlex returned zero citing works and completed its pagination;
Semantic Scholar failed with HTTP 429. This check is incomplete.
Zero indexed citations is not evidence of no citations. Neither the
web searches nor these graphs certify the absence of an explicit P8
statement elsewhere.

Related sources on infinite-length modules and on families with fixed
outer terms in extensions were checked for scope. They do not directly
give the P8 statement. Bongartz's published 2013 survey, arXiv:1301.4088v2,
source lines 1335--1380, constructs Brauer--Thrall families; the exact
restricted embedding theorem of v1 already suffices to make the present
novelty assessment without asserting an earlier general P8 proof.

## Canonical implications

- Retain the proved/agent P8 corollary and its proof, with this
  assessment linked from the claim and present-facing records.
- Describe its contribution as an explicit application of Bongartz's
  theorem to ARS P8. There is no supported standalone publication
  novelty claim for either the equivalence or its fixed-kernel pencil.
- This bounded novelty check neither starts another attack nor changes
  owner direction for the wider union campaign.
