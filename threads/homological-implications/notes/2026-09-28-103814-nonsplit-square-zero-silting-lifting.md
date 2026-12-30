# Silting generation lifts across nonsplit square-zero quotients

Date: 2026-09-28T10:38:14+09:00
Agent: /root
Status: proved/agent, constructing author /root/fresh_candidates; independent
audit, lead proof recheck and owner checking deferred. This is intermediate
progress; the twenty-eighth full-resolution goal remains unachieved.

## The theorem and its scope

Let A be an Artin algebra, I a two-sided ideal with I²=0, B=A/I, and R a
bounded complex of finitely generated projective left A-modules. Assume R
is presilting, Q=B⊗_A R is silting over B, and reduction induces a surjection
End_K^b(proj A)(R)→End_K^b(proj B)(Q). Then R is silting over A. No algebra
section B→A is required. Presilting means Hom(R,R[i])=0 for all i>0;
silting additionally means thick(R)=K^b(proj A).

Consequently Martínez–Mendoza Conjecture3 holds whenever ann_A(M)²=0,
for every Artin algebra A and all n≥m≥1. The hypotheses are exactly that M
is sincere and τ_n-rigid over A in the source's strong sense, and m-tilting
over A/ann_A(M). The conclusion is that the minimal A-projective resolution
of M truncated in degrees[-n,0] is silting. This strictly extends the
[previous split-square-zero result](2026-09-27-194728-restricted-generation-and-ar-component-reductions.md).
It does not settle arbitrary nilpotent annihilators.

## Argument and provenance

The [complete authored proof](../../../results/homological-implications/mm3-square-zero/authored-proof.md)
is copied byte-for-byte from the constructing agent's frozen file. Its SHA256
is `3104fade4de93fcf711667185d73391a924e7ae796b7dd42ea7ad8771f7b207b`.
The author uses dg endomorphism algebras and Morita evaluation. Square-zero
makes the two kernel actions descend to the quotient; the defect of the
comparison satisfies a shifted tensor recurrence. Boundedness and
nonpositive cohomology force that defect to vanish, giving generation.
No computation is a mathematical dependency. File hashes certify identity,
not correctness. No independent mathematical review was performed.

The [Tor boundary](../../../results/homological-implications/mm3-square-zero/nilpotent-tor-boundary.md)
and [top-layer descent boundary](../../../results/homological-implications/mm3-square-zero/top-layer-descent-boundary.md)
are also preserved unchanged. General nilpotent filtration need not preserve
the needed endomorphism-surjectivity condition. The module-specific route
reaches an unresolved Tor vanishing already at n=3. These are precise
obstructions to these arguments, not counterexamples to the conjecture.

## Recorded target and literature limits

The target was already recorded in the
[Conjectures1/2 source correction](2026-09-27-115808-martinez-mendoza-conjectures-already-follow-from-cao-wei.md).
The exact original assertion is arXiv:2206.11755v2,
`source/arxiv-source.tex:1234–1235`; the definitions are at125–141.
The original source treats Artin algebras and left modules. Current arXiv
history still has v2 latest. The journal article is J.Algebra622(2023),
98–133, DOI10.1016/j.jalgebra.2023.01.017; its final text was not compared.

The [source-status record](../../../results/homological-implications/mm3-square-zero/source-status.md)
and [supporting literature boundary](../../../results/homological-implications/mm3-square-zero/lifting-literature-boundary.md)
state exact coverage. The refreshed journal graph has four citing works
with both providers complete; the separately checked arXiv record has five
with Semantic Scholar complete. Their union has seven works, unchanged
from the September27 screen. Several follow-ups were accessible only as
primary abstracts; no universal novelty or full-text-completeness claim is
made. Cao–Wei closes Conjectures1/2 only. Standard central lifting theorems
do not supply the arbitrary noncentral case used here.

New data files (ignored by Git):

- `data/homological-implications/mm3-square-zero/journal-citations.json`
- `data/homological-implications/mm3-square-zero/arxiv-citations.json`

## Canonical implications

Claim215 records the independent square-zero lifting theorem. Earlier
Conjectures1/2 closure Claim188 and all unrestricted conjecture statuses are
unchanged. The campaign remains active and unachieved, with the new HIO
higher-regular sink/source strand in progress. Other bounded routes are
preserved in scratch pending the next campaign checkpoint. No manuscript
was edited and no separate owner allocation was resumed.
