# Hom order, virtual degeneration, and finite exact certificates

Date: 2026-09-10T19:52:43+09:00
Agent: /root

## Allocation and owner pivot

The owner requested a materially different conjecture because AUS-047 was
taking too long. Its substantive interpretation remains unresolved; this
campaign stops that attack and retains Auslander Claims 16–26 at their
recorded scopes. The unfinished mixed-cubic scratch argument is not a claim.

Allocation 46 selects FDA23-066, Atlas Question 15.8, for every
finite-dimensional complex algebra A and all finite-dimensional left
A-modules M,N of equal dimension. The target is:

If dim Hom_A(M,X) ≤ dim Hom_A(N,X) for every finite-dimensional X,
then there exists a finite-dimensional A-module Z such that the orbit of
N⊕Z lies in the Zariski closure of the orbit of M⊕Z.

The reverse implication follows from upper semicontinuity of Hom dimensions
and cancellation of the common numerical contribution from Z. Only a full
proof or certified counterexample completes this allocation. A proper
algebra class, finite sample of test modules, or reformulation does not.
Free pivots remain authorized. Every exclusion in UNION-PROGRAM.md persists,
including the entire parallel classical pool and dedicated brick campaign.
This is not an attack on an excluded homological conjecture.

## Source and eligibility audit

The frozen December 29, 2023 Atlas, pp. 295–296, defines both orders and
states Question 15.8, attributed to Klaus Bongartz, *On degenerations and
extensions of finite-dimensional modules*, Advances in Mathematics 121
(1996), 245–287, §1. The two Atlas pages were checked visually using
`references/derived/pages/FD_Atlas_p295.png` and `FD_Atlas_p296.png`.
The existing text is `references/derived/text/schroer-fd-atlas-2023.txt`,
lines 14752–14774 and 14841. The source scope is all finite-dimensional
algebras over an algebraically closed field; C is the selected substantive
field scope. The direction of the inequality agrees with the frozen catalog.

The internal status dossier, claim catalog, ledgers, union allocations,
and targeted note search contain no resolution or competing allocation of
this question. The Atlas records positive directed and representation-finite
classes immediately after the question; they are not new resolution targets.

Derksen–Klep–Makam–Volčič, *Ranks of linear matrix pencils separate
simultaneous similarity orbits*, arXiv:2109.09418v2, source
`arxiv-source.tex`, lines 798–804, explicitly retain the question. The official
arXiv record checked today still gives v2 (January 21, 2023), published in
Advances in Mathematics 415 (2023), 108888. The old dossier's description
as a 2022 confirmation should instead say 2023 for this version.

The forward-citation command
`uv run python tools/reference_citations.py arxiv:2109.09418v2 --json`
returned five OpenAlex records and a Semantic Scholar HTTP 429; coverage
is incomplete. The plausible recent follow-up, Bongartz–Friedland,
*Complete invariants for simultaneous similarity*, arXiv:2601.00379v3,
was fetched with the repository helper. Its source `stratBF21May26.tex`,
lines 238–258 and 649–684, concerns separating isomorphism orbits.
It does not assert the required comparison of Hom order and virtual
orbit closure. In particular line 247 explicitly does not require strata
closures to be unions of strata.

The original-source query with the hyphenated title failed exact title
matching. Repeating with the provider's title,
`uv run python tools/reference_citations.py 'On Degenerations and Extensions of Finite Dimensional Modules' --json`,
retrieved all 178 OpenAlex citation records, normalized to 172 records,
while Semantic Scholar again returned HTTP 429. The full returned report is
`data/fd-atlas-problem-resolution/hom-virtual/bongartz-citations.json`.
The title list was screened. The 2024 *Semicontinuous maps on module
varieties* abstract concerns truncated Euler maps, g-vectors and E-invariants;
Smalø–Valenta's 2006 *Finitely Presented Functors and Degenerations*
abstract concerns functor characterizations and cancellation failures.
These are leads, not checked general resolutions or load-bearing theorems.
Focused public searches for virtual degeneration and Hom order located
no exact settlement. This is limited negative search evidence, not certified
publication priority or proof of current openness.

Primary links: https://arxiv.org/abs/2109.09418v2;
https://arxiv.org/abs/2601.00379v3;
https://arxiv.org/abs/2302.02085;
https://doi.org/10.1080/00927870500542838.

## First construction: a finite exact certificate gives a stabilizer

This is an elementary proved/agent construction used to organize the attack;
no new theorem or resolution priority is claimed for the criterion.

Let K_split(A) be the free abelian group on indecomposable finite A-modules,
with [U⊕V]=[U]+[V]. Suppose finitely many short exact sequences

0 → U_i → E_i → V_i → 0

satisfy

[N]−[M] = Σ_i ([U_i]+[V_i]−[E_i]) in K_split(A).

Set E=⊕_i E_i and S=⊕_i(U_i⊕V_i). The equality says
N⊕E ≅ M⊕S by Krull–Schmidt. Each E_i degenerates to U_i⊕V_i:
choose a vector-space splitting of its exact sequence and write its
representation matrices as upper triangular blocks. Multiplying the
off-diagonal blocks by t gives isomorphic modules for t≠0, by conjugation
with diag(t I, I), and gives U_i⊕V_i at t=0. The defining algebra
relations continue to hold since they hold for all nonzero t over C.
Direct sums give E degenerating to S. Consequently

M⊕E degenerates to M⊕S ≅ N⊕E.

Thus Z=E is an explicit finite stabilizer. Repetitions of exact sequences
permit arbitrary nonnegative integer coefficients in the sum. Applying
Hom(−,X) to each sequence also shows the required Hom inequality for
this certificate, with its stated direction.

This supplies a concrete construction objective: derive such a finite
integral identity from the Hom inequalities. That derivation is unproved.
Pointwise nonnegativity of Hom differences does not by itself provide
exact sequences. A rational identity would only certify a positive multiple
r([N]−[M]), hence virtual degeneration of M^r to N^r; removing r needs a
separate argument. Neither a real-cone separation argument nor an infinite
formal sum is accepted as a finite certificate.

## Next discriminating work

Compare the finite-exact-certificate route with the finitely presented
functor characterization before investing in a general convexity argument.
The prospective counterexample route needs Hom inequalities for every X
and an obstruction surviving every finite common summand Z; an ordinary
failure of cancellation is already known and does not suffice. No candidate
counterexample or exhaustive finite calculation is claimed in this checkpoint.

## Canonical implications

FDA23-066 is active as allocation 46; AUS-047 remains open and is no longer
the active attack, following the owner's pivot. Totals are 46 allocations
and 33 resolutions (16 positive, 17 negative). The full-resolution goal
remains active. No manuscript or computational engine was changed. The only
new data file is the citation report named above; it is literature discovery
data, not a mathematical certificate.
