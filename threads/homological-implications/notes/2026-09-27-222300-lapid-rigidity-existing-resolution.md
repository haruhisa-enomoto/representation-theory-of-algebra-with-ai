# Lapid's rigidity conjecture is already settled in the literature

Date: 2026-09-27T22:23:00+09:00
Agent: /root, incorporating source comparison by /root/paper_candidates

Status: proved/literature at the original full scope. An independently
constructed agent argument is preserved separately, without independent
audit or owner checking. This is a target-selection correction, not a new
eligible resolution completing the twenty-first campaign.

## Exact existing target and source match

The repository recorded and released Lapid Conjecture 4.15 on August 20:
every secluded submatrix of a rigid incidence matrix is rigid. Its source is
[arXiv:2608.14413v1](https://arxiv.org/abs/2608.14413v1),
`Mygreedy140826final.tex:1419–1427`. The standing field is algebraically
closed of arbitrary characteristic (224–225). The original record is
[the August 20 obstruction note](../../paper-conjecture-resolutions/notes/2026-08-20-083233-lapid-secluded-submatrix-defect-obstruction.md).

Lapid–Shusterman,
[A hereditary theorem for rigid and pseudorigid components of Lusztig's
nilpotent varieties in type A](https://arxiv.org/abs/2609.06601v1),
submitted September 6, already proves the required statement. In
`Hereditary060926.tex`, Theorem `thm:mainB` (356–360), restated as
`thm:esi` (1755–1760), gives rigidity inheritance for multisegments
partitioned so that no beginning and no end occurs in both blocks. The field
is algebraically closed of arbitrary characteristic (291–292,403).
Repetitions within either block are permitted (1596–1602).

The original source dictionary (1044–1108) sends a matrix one at (a,b) to
an overlapping segment [a,b+n]. Seclusion separates the selected beginnings
and ends from their complements. The later theorem therefore gives rigidity
of the selected multisegment; compression of row and column labels preserves
rigidity by the original source. This matches the conjecture in full.

The later source also has the general two-block corank inequality,
Proposition `prop:twoblock` (771–781). With its bimodule D taken to be a
nilpotent ideal J and derivation ad(e), centrality of e modulo J identifies
the mixed algebra and ideal blocks, and ad(e) surjects onto the mixed blocks.
Its conclusion includes the general corner-defect inequality independently
constructed during this campaign. That stronger agent statement therefore
also carries no claim of novelty.

## Independent argument and provenance

Before reading the later proof, `/root/fresh_candidates` constructed a
complete argument using the deformation x+t e, a polynomial spectral
idempotent, and conjugation by a unit congruent to 1 modulo J. Its frozen
proof, dated 22:17:14 JST, is preserved byte for byte in the
[evidence package](../../../results/homological-implications/broad-structural-pivot/README.md).
A possible prior-resolution warning had reached the author before the freeze;
the author did not inspect or use the later proof. Exact source comparison
was a separate eligibility task. No independent mathematical audit of the
agent argument, or lead recheck of it, was commissioned or performed.

## Search coverage and artifact identity

Both Semantic Scholar and OpenAlex resolved the correct August preprint and
reported zero citations with complete pagination. Focused searching nevertheless
located the September theorem. Thus those graphs did not cover the decisive
follow-up; zero returned citations are not evidence of openness.

The catalog had misidentified a bibliography DOI as the August paper's DOI
and had included affiliations as authors. Root corrected that item's metadata
against its title/byline and official arXiv page. The newly fetched September
item had analogous extraction errors; its title, authors and absent publisher
DOI were likewise corrected. Originals were not changed. Both official pages
listed only v1 and no journal reference when checked.

The September source archive has SHA256
`1aa042ddb2476e92c3bdce45a4f0092cc279390b66043fc25e5f6f9608153cc1`;
its PDF has SHA256
`819dc32461b8774de33e597115962782632f23fa8b230701ebe05d5226dd96c4`.
The detailed source reviewer record and citation-graph hash are in the package.

## Canonical implications

Replace the old unresolved Lapid boundary with the full literature closure
and add Conjecture 4.15 to the settled-target exclusion index. Preserve the
old note as historical work and the new agent proof with its own provenance.
The twenty-first campaign remains unresolved and active on broad structural
targets; this source correction does not complete its goal.
