# Deng--Du: the author revision retains the minimal-period conjecture

Agent: `/root/homological_candidates`, 2026-09-27.
Source-scope check and bounded constructing pass; no full resolution.
No independent review of another agent's proof.

## Existing target

The ninth-campaign paper pool entry 158 already records the final formal
conjecture of Deng--Du, arXiv:math/0307256v1. The original TeX is
`references/items/arxiv/math-0307256v1/source/arxiv-source.tex:2690--2694`.
For an acyclic quiver Q with admissible automorphism sigma, over the
algebraic closure of F_q, put F=sigma composed with coefficient Frobenius.
For every positive root beta, the conjecture asks for an indecomposable M
with dimension beta and p_F(M)=p_sigma(beta).

## Exact author-revision comparison

The supplied author PDF is
`references/items/papers/deng-du-frobenius-author-2004/original/Frob18.pdf`,
SHA256 `d067de7b54a7f69bc5c7c2bcbf307dbfe51b72b2fee7ea71537ba5f5dcd2b58e`.
Its first page dates the manuscript 15 August 2004. The repository-prepared
derivative is `references/derived/text/deng-du-frobenius-author-2004.txt`,
with the adjacent preparation metadata retaining original hash and page map.

The conjecture is still formally printed as Conjecture 10.5 on PDF page 28,
text lines 2035--2039. It has the same minimal-period statement. Therefore
the revised author's claim to prove a generalized Kac theorem does not
settle this target.

Theorem 10.3, PDF pages 27--28, text lines 1983--2024, proves that the
aggregate folded counting polynomial is nonzero exactly on the positive
folded roots, and is one on real roots. Its existence proof chooses a
finite extension F_q over which an isomorphically invariant indecomposable
and its summands are defined. It does not produce the requested module
for each original root at the prescribed Frobenius period. Remark 10.4(2),
lines 2031--2033, cites the stronger nonvanishing of the folded *number*
for every q; the authors still state Conjecture 10.5 immediately afterward.
Aggregate folded indecomposables can split into a longer orbit after
extension to the algebraic closure, so this stronger nonvanishing is also
different from the conjecture.

This comparison settles the version question only. The supplied paper-agent
handoff `../../papers/deng-du-focused-handoff.md` records the separate 2017
period-refined source investigation and its limits. Its constant-vector
construction is taken as that author's supplied result and was not audited
in this pass. No renewed citation-provider query was performed here.

## Bounded mathematical pass

Writing t=p_sigma(beta), the remaining task is existence of an indecomposable
isomorphism class fixed by sigma^t composed with q^t-Frobenius. Ordinary
Kac-polynomial positivity counts ordinary rational absolutely indecomposable
classes; it does not count these twisted fixed classes. Lang's theorem
converts an already stable orbit to a rational representative, but does not
produce the stable orbit. An invariant geometrically irreducible stratum
would at most give sufficiently-large-q existence by point estimates; this
does not settle the quantifier over every q.

A small exact reduction is available when sigma^t fixes every vertex in
the support. In that case the Frobenius-fixed arrow spaces between each
pair of support vertices have bases over F_(q^t). Choosing these bases
identifies the fixed path algebra with an ordinary split path algebra over
F_(q^t), with the original vertex labels and arrow multiplicities. Ordinary
finite-field Kac existence gives an absolutely indecomposable module of
dimension beta over that field. Extending scalars yields an indecomposable
fixed by F^t, and the dimension-vector period forces its F-period to equal
t. Thus nontrivial permutations of parallel arrows alone add no obstruction;
the genuine remaining case has a nontrivial vertex permutation in the
stabilizer of beta. This is a literature-based elementary reduction, not a
new full-scope theorem or a separately selected target.

No new complete mechanism was found for that remaining case. In particular,
no conclusion follows merely from positivity of the ordinary Kac polynomial
or from the revised aggregate folded theorem. No computation, data/ output,
new source fetch, or canonical edit was made in this pass.
