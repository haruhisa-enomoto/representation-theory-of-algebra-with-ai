# Commutative Auslander–Reiten conjecture: status and reading guide

Date: 2026-10-27T09:38:18+09:00
Agent: Codex

This guide assumes familiarity with modules, projective resolutions, and Ext over finite-dimensional algebras, but no commutative algebra background.

## Present answer

For a commutative Noetherian ring R and a finitely generated module M, the conjecture is:

`Ext_R^i(M,M) = Ext_R^i(M,R) = 0` for every i > 0 implies M is projective.

For local R, projective can be replaced by free. The unrestricted commutative conjecture remains apparently open in the literature checked here, including the general Gorenstein case. This is a dated literature assessment, not proof that no unpublished settlement exists. Esentepe v2 explicitly states this at source line 205; Lyle's 2026 paper still studies positive cases. The noncommutative counterexamples motivating this thread do not themselves settle a restriction to commutative rings. This task does not re-audit those counterexamples.

The largest particularly clean positive result in this collection is Kimura's: **every commutative Noetherian normal ring satisfies ARC**, without a Cohen–Macaulay or characteristic-zero assumption. More generally, for a ring satisfying Serre's condition S₂ it is enough that ARC hold at every prime of height at most one. Complete intersections are another established positive class; they can have nilpotents, so the normal-ring result does not subsume them.

## A dictionary for the papers

- A local ring has one maximal ideal m. Its residue field is R/m. Finite projective modules over it are free.
- Krull dimension measures chains of prime ideals. Commutative Artinian rings have dimension zero. Positive-dimensional rings such as k[[x,y]] are outside the finite-dimensional algebra setting.
- A regular sequence consists of successive nonzerodivisors, each taken modulo its predecessors. Depth is the maximal length of such a sequence in the maximal ideal (acting on the ring or module in question).
- A local ring is Cohen–Macaulay when its depth equals its dimension. A maximal Cohen–Macaulay module has depth equal to the ring's dimension. Every Artinian local ring is Cohen–Macaulay; this assumption alone does not make ARC easy.
- A local ring is Gorenstein when its injective dimension over itself is finite. In dimension zero this means self-injective. For an Artinian Gorenstein ring, Ext into R vanishes automatically, and ARC asks whether a module with no positive self-extensions must be free.
- A normal ring is one whose prime localizations are integrally closed domains. For a domain, this means integrally closed in its fraction field. Normality is different from Gorensteinness. A normal Artinian local ring is a field, so normality does not address the difficult nonsemisimple Artinian cases.
- A local complete intersection is a local ring whose completion is a quotient of a regular local ring by a regular sequence. For example k[[x,y]]/(x²,y²) is a zero-dimensional complete intersection and satisfies ARC.
- Serre's condition S₂ means depth(R_p) ≥ min(2, dim(R_p)) at every prime p. Both normal and Cohen–Macaulay rings satisfy it. Codimension one here includes all primes of height **at most** one, including minimal primes.

## Eight papers, with local copies

All eight now have versioned TeX sources and PDFs in `references/items/arxiv/`. Read them in the following order; the first and third give the fastest orientation.

| Paper | Why read it | Version / local directory |
|---|---|---|
| Özgür Esentepe, *Auslander-Reiten annihilators* | Recent introduction and bibliography; extends the question from vanishing to annihilator ideals | [2407.19999v2](https://arxiv.org/abs/2407.19999v2), `2407.19999v2/` |
| Craig Huneke and Graham J. Leuschke, *On a conjecture of Auslander and Reiten* | Historical entry into commutative ARC and trace methods; its normal-ring restrictions are superseded by Kimura | [math/0305001v2](https://arxiv.org/abs/math/0305001v2), `math-0305001v2/` |
| Kaito Kimura, *Auslander–Reiten conjecture for normal rings* | The central modern boundary: S₂ plus codimension-one ARC; all normal rings | [2304.03956v1](https://arxiv.org/abs/2304.03956v1), `2304.03956v1/` |
| Tokuji Araya, *The Auslander-Reiten conjecture for Gorenstein rings* | Short predecessor explaining the codimension-one strategy in the Gorenstein case | [0805.0210v2](https://arxiv.org/abs/0805.0210v2), `0805.0210v2/` |
| Lars Winther Christensen and Henrik Holm, *Algebras that satisfy Auslander's condition on vanishing of cohomology* | Connects representation-theoretic Ext bounds with ARC; Appendix A collects classical positive cases | [0801.0401v2](https://arxiv.org/abs/0801.0401v2), `0801.0401v2/` |
| Shinya Kumashiro, *The Auslander-Reiten conjecture for certain non-Gorenstein Cohen-Macaulay rings* | Regular-element quotients, powers of parameter ideals, and non-Gorenstein positive cases | [1906.02669v3](https://arxiv.org/abs/1906.02669v3), `1906.02669v3/` |
| Justin Lyle, *On the totally acyclic condition and the Auslander-Reiten Conjecture* | 2026 advance for graded modules over reduced Gorenstein graded algebras; relates to recent Huneke–Wiegand developments | [2610.00022v1](https://arxiv.org/abs/2610.00022v1), `2610.00022v1/` |

| Bernhard Böhmler and René Marczinzik, *Tor and Ext vanishing results for commutative Artinian rings* | 2026 counterexample to a two-degree strengthening, but not to all-degree ARC | [2608.09701v1](https://arxiv.org/abs/2608.09701v1), `2608.09701v1/` |

Each PDF is `original/paper.pdf` within its directory. Six sources were reused from the existing catalog; Kumashiro and Lyle were newly fetched. Missing PDFs were fetched with the repository helper. Availability does not imply prior owner familiarity.

## Checked statements and scope

These are statement-and-convention checks, not independent proof audits.

1. **Kimura:** `2304.03956v1/source/arxiv-source.tex`, lines 106–107 establish commutative Noetherian rings and finite modules; lines 439–457 give the S₂/codimension-one corollary and normal-ring consequence. Its proof localizes, so the corollary is not restricted to a globally finite-dimensional spectrum. Status: proved/literature.
2. **Lyle:** `2610.00022v1/source/tacar.tex`, lines 340–366 and 395, 488–493. A commutative Noetherian positively graded algebra over a field, Gorenstein and reduced, satisfies ARC for finitely generated **graded** modules. Keep the graded-module hypothesis; this does not settle all modules over every reduced Gorenstein ring. Status: proved/literature.
3. **Kumashiro:** `1906.02669v3/source/arxiv-source.tex`, lines 497–505, Proposition labelled `e2.1`: if x is a nonzerodivisor in the maximal ideal, ARC for R/xR implies ARC for R; the converse is asserted when R is complete. Consequently, for a complete Cohen–Macaulay local ring and a parameter ideal generated by a regular sequence, ARC is equivalent to ARC for its Artinian quotient. Status: proved/literature. Do not infer a reduction of every arbitrary non-Cohen–Macaulay ring to the Artinian case.
4. **Christensen–Holm:** `0801.0401v2/source/ac.tex`, introduction, definition of (AC) and Theorem A at lines 445–450. Auslander's condition assigns to each finite module M a bound b_M such that eventual vanishing of Ext(M,N), for any finite N, forces vanishing above b_M. Under (AC), eventual self-Ext vanishing together with all positive Ext(M,R) vanishing implies projectivity. Failure of (AC) for commutative rings is **not** a counterexample to ARC.
5. **Huneke–Leuschke:** `math-0305001v2/source/arxiv-source.tex`, main theorem and following theorem at lines 163–187 retain the excellent, regular-sequence, codimension-one, and Gorenstein-or-Q-algebra hypotheses. Used here for history and reading, not as the strongest current normal-ring theorem.
6. **Araya:** `0805.0210v2/source/arxiv-source.tex`, introduction and main theorem: the Gorenstein codimension-one criterion is a predecessor subsumed by Kimura for this purpose. Its title does not claim all Gorenstein rings.
7. **Esentepe:** `2407.19999v2/source/ar-annihilators.tex`, lines 195–205 for the conjecture and open-status statement. The complete-intersection attribution there and in Araya's introduction is background literature reporting, not a fresh audit of Auslander–Ding–Solberg's original proof.

## What remains interesting

The nonnormal case is essential. In particular, arbitrary commutative Artinian local rings, including the self-injective ones, remain outside the general positive theorems recorded here. The strongest immediately useful structural reduction is Kimura's codimension-one theorem, while Kumashiro explains why Artinian quotients matter for complete Cohen–Macaulay rings. These are reading directions, not an allocated resolution campaign.

One must keep adjacent problems separate: Auslander's uniformity condition (AC), a one-degree self-Ext criterion such as Huneke–Wiegand, and ARC's vanishing in **every** positive degree. Lyle explicitly discusses recent Huneke–Wiegand counterexamples at lines 498–500 and explains why they are not commutative ARC counterexamples; those constructions were not independently checked here.

## Search coverage

Local catalog lookup preceded public discovery. Searches on 2026-10-27 covered commutative ARC, normal and Gorenstein rings, recent 2026 papers, and counterexample claims. The versioned arXiv pages were checked. A forward-citation lookup of Esentepe v2 was also attempted; both Semantic Scholar and OpenAlex resolved and paginated successfully (3 and 1 citing records respectively; 3 after deduplication). The leads were Böhmler–Marczinzik, Miyazaki on radical canonical traces, and Lyle–Maitra on annihilators and trace ideals. The directly relevant Böhmler–Marczinzik paper was fetched/reused and its introduction checked: lines 178 and 204–216 still distinguish commutative ARC from their two-degree counterexample. This statement check does not independently certify their construction. The other two leads concern annihilator/trace refinements and were not fetched for this bounded collection. Provider completeness is not completeness of the scholarly literature. No general commutative settlement was identified. This collection is selective rather than an exhaustive bibliography.

## Canonical implications

Create the owner-requested commutative ARC thread; record the unrestricted question as open and the checked positive boundaries in its claim catalog. No change to the noncommutative counterexample threads or cross-thread steering.
