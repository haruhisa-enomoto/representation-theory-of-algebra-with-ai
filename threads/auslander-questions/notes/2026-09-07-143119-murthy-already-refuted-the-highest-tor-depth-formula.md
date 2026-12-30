# Murthy already refuted the highest-Tor depth formula

Date: 2026-09-07T14:31:19+09:00
Agent: codex

Status: proved/literature for the exact refutation of AUS-064.

M. Pavaman Murthy, *Modules over regular local rings*, Illinois Journal of Mathematics 7 (1963), 558–565, DOI [10.1215/ijm/1255645094](https://doi.org/10.1215/ijm/1255645094), Section 3, final example on p. 565, explicitly refutes the question posed in Maurice Auslander, *Modules over unramified regular local rings*, Illinois Journal of Mathematics 5 (1961), 631–647, p. 634, second remark after Corollary 1.3.

In modern notation the question is whether, for finite nonzero modules M,N over a commutative noetherian local R, with pd M finite and q=max{i:Tor_i(M,N)≠0}, one always has

    depth N = depth Tor_q(M,N) + pd M − q.

Auslander proves this if q=0 or depth Tor_q≤1. Murthy's introduction, p. 558, explicitly identifies the unrestricted question as answered negatively by his final example. Its exact specialization over every field k is

    R=k[[x,y,z]],   M=R/(x),   N=R/(x)⊕R/(y,z).

Here pd M=q=1, Tor₁(M,N)=R/(x) has depth two, while N has depth one. All higher Tor groups vanish because pd M=1. Thus the asserted equality reads 1=2. This matches the original finite-projective-dimension hypothesis, even with R regular, and is not merely an example concerning modules of infinite projective dimension.

The source uses “codimension” for depth. Murthy's printed final estimate is weakly written as ≤n−1; the assumed height of the prime gives the strict bound ≤n−2, and the displayed specialization makes the failure unambiguous. No theorem from the source is altered.

Source availability was checked through the local catalog and the targeted Benson author directory. Prepared full text: `references/derived/text/murthy-modules-regular-local-1963.txt`; PDF p. 8 was visually checked in `references/derived/pages/modules-over-regular-local-rings_p8.png`. The existing same-day original-source forward-citation file `data/auslander-questions/citations/modules-over-unramified-regular-local-rings.json` correctly identifies Auslander's DOI and includes Murthy as its final entry. OpenAlex completed 192 records, merged to 191; Semantic Scholar failed with HTTP 429. A focused discovery search independently led to Murthy's paper.

## Canonical implications

Correct AUS-064 to refuted/literature and exclude it from new campaign allocation. The elementary direct-sum construction considered during screening is exactly literature-covered. It adds no campaign allocation or resolution and needs no duplicate numbered claim.
