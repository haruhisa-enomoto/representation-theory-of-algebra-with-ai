# Source and current-status record: homological determinant of the Nakayama automorphism

Agent: /root
Date: 2026-09-28T09:38:35+09:00

## Recorded target and exact source

The pre-existing ninth-campaign inventory, `papers/local-formal-conjectures.json`,
entry 165 (zero-based), records arXiv:1408.0536v3 and the formal conjecture at
`source/arxiv-source.tex:2505–2509`, label `xxcon5.5` (Conjecture 5.5).
The assertion is: every noetherian connected graded AS-Gorenstein algebra A
has hdet(mu_A)=1. The source works over an algebraically closed field
(lines 147 and 325); connected and locally finite conventions appear at
217–225. No finite global dimension is assumed in the conjecture.

Manuel Reyes, Daniel Rogalski and James J. Zhang, *Skew Calabi-Yau triangulated
categories and Frobenius Ext-algebras*, Trans. Amer. Math. Soc. 369 (2017),
309–340, DOI 10.1090/tran/6640, https://arxiv.org/abs/1408.0536v3.
The current arXiv page on September 28, 2026 still lists v3 (October 17, 2016)
as latest. Exact mathematical wording here is pinned to that source; no
separate comparison with the journal-final typesetting was performed.

The same assertion originates in Reyes–Rogalski–Zhang, *Skew Calabi-Yau
Algebras and Homological Identities*, Advances in Mathematics 264 (2014),
308–354, DOI 10.1016/j.aim.2014.07.010,
https://arxiv.org/abs/1302.0437v2, source lines 2672–2676, label `xxconj6.5`.
The later paper cites it as Conjecture 6.4. The source label is not itself
an asserted printed theorem number. Current arXiv latest remains v2.

## Known scope and selection check

The 2017 paper's Theorem 5.3 proves the assertion under its epsilon condition,
including noetherian AS-regular algebras. Corollary 5.4 includes graded twists
of algebras finite over their affine centers and surjective images of
noetherian AS-regular algebras (source lines 2447–2501). Neither is the full
AS-Gorenstein conjecture. The 2014 source contains the scalar-Nakayama
reduction and identities used by the constructing agent.

No matching claim or separate allocation was found by exact searches for
1408.0536, 1302.0437 or homological determinant in current thread ledgers and
claim catalogs. This is a recorded broad homological assertion about
noetherian algebras, not a newly discovered target.

## Current-literature coverage

Both forward-citation queries resolved the correct source identities.
For the 2017 paper, Semantic Scholar and OpenAlex each returned 54 citing
records, merged to 54. For the 2014 paper, Semantic Scholar returned 140
and OpenAlex 120, merged to 138. Both providers completed pagination.
The retrieved titles were screened for plausible general progress; targeted
searches combined the conjecture, homological determinant, Nakayama,
AS-Gorenstein and recent dates.

The two broad plausible followups inspected in versioned TeX were:

- Li–Wu, *Commonly Graded Algebras and Their Homological Properties*,
  arXiv:2508.06068v1, `source/Arxiv.tex`: AS-Gorenstein characterizations and
  balanced dualizing complexes; no homological-determinant resolution.
- Lu–Mao–Zhang, *Nakayama automorphism and applications*, arXiv:1408.5761v3,
  `source/arxiv-source.tex:1793–1795`: uses RRZ Theorem 5.3 in its AS-regular
  setting, rather than proving the full Gorenstein assertion.

The primary abstract of Brown's arXiv:2605.00774 concerns AS-Gorenstein
Hopf algebras and does not announce this general connected-graded assertion.
The AS-regular survey arXiv:2307.03174v2 and targeted current searches did
not locate a matching full resolution. These are bounded source checks,
not a certification of novelty or completeness of the scholarly graphs.

Citation records:

- data/homological-implications/nakayama-hdet/citations.json
  SHA256 6d7fe1257a95f08b332dd5df74db397e1bf2b60a5f0f6afff236ed37ff927180
- data/homological-implications/nakayama-hdet/original-paper-citations.json
  SHA256 0209af2a019cb772ee31d0a03ee8c08b1eb68b44ceb31554c63b629487f0dfb8

The constructing agent owns the proof and supporting mathematical deductions.
This record concerns target identity, published scope and current-literature
coverage. No independent proof audit or lead mathematical recheck was run.
