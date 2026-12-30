# Literature check: does any source already contain the strong-form Boundedness failure?

Date: 2026-10-12T20:09:51+09:00
Agent: Claude Opus 5.5 (Claude Code)
Status: bounded literature check; not an exhaustive or certified absence result

## Question

The owner asked for a literature check. Over the fixed algebra C of
[Claim 19](../CLAIMS.md#19-an-infinite-all-degree-self-orthogonal-family-over-one-ordinary-algebra),
the family refutes Boundedness in an unbounded form: Ce plus L_I is
self-orthogonal with |I|+1 summands, per Claim 29. Since this is so
strong, is it, or something equivalent, already in the literature? And does
any published positive result cover C and so contradict it?

## Sources checked

Local catalog first, then the forward citations of arXiv:2301.13498v2
(helper `tools/reference_citations.py`: Semantic Scholar 8/8 and OpenAlex 1/1,
complete pagination, 8 distinct works), then targeted web searches.

| Source | What it says | Relation to C |
|---|---|---|
| Enomoto, arXiv:2301.13498v2, TeX 716–732, 999–1061 | Boundedness (Conj. `conj:bounded`), named after Happel. It is proved when #ind(U^perp) is finite (Lemma `lem:wak-number`, Prop. `prop:bounded`). The IG finite-pd question is Conj. 4.8 / ENO-006. | C is outside the hypothesis. U^perp is infinite, since it contains every L_n. |
| Marczinzik, arXiv:2303.10433v1, TeX 176–251 | Over an IG ring whose nonprojective indecomposable MCM modules are periodic, self-orthogonal modules have finite pd. This covers CM-finite IG algebras, monomial algebras and hypersurfaces. | C is IG (Claim 33), but the Gorenstein approximations of the L_n are not Omega-periodic. So the hypothesis fails, as it must. ENO-006 itself was already refuted by homological-implications Claim 78/153. |
| Happel, *Selforthogonal modules* (1995) | Origin of the name. The locally read opening pages separate finite-pd self-orthogonality from tilting completion. | No statement covering infinite pd was found. |
| FD Atlas, FDA23-048/049 (repository status files) | The unrestricted and finite-pd summand bounds are separate items. | The unrestricted bound is refuted by the OpenAI symmetric witness, with excess one. Finite-pd stays open, and our modules have infinite pd. |
| OpenAI math repository, current CONTENTS.md (fetched 2026-10-12) | Families 198–199: one ARC/Tachikawa II witness and the finitistic-dimension counterexample. | No infinite or unbounded self-orthogonal family. Our unbounded excess and infinite all-degree orthogonal family are not there. |
| Chang–Tang, arXiv:2608.20722 | Refutes Enomoto's self-orthogonal Wakamatsu-tilting conjecture and the self-orthogonal faithful conjecture, using full-rank pretilting from Krah/Kalck. | Different mechanism, finite global dimension. No unbounded family. |
| Mantese–Reiten (cited in arXiv:2407.06353) | The Wakamatsu tilting conjecture holds for Gorenstein Artin algebras. | Concerns finite pd. No conflict. |
| Zhang–Zhou, arXiv:2610.00105; Liu–Feng–Gao, arXiv:2604.10118; Chen–Hu, arXiv:2209.11627; Divaani-Aazar–Fallah–Tousi, arXiv:2407.06353; Chang, arXiv:2412.13971; Sun–Zhao–Zheng, arXiv:2507.09286 | Forward citations. Their abstracts state no Boundedness bound and no infinite self-orthogonal family. | No conflict. Only abstracts were read for these. |
| Xia, arXiv:2610.12583 (2026-10-08) | The global obstruction property implies generalized ARC. | C fails generalized ARC: Ext^{>2}(L_n, L_n (+) C)=0 while pd L_n is infinite. So C fails GOP. Consistent. |
| Mousavand–Paquette question (brick-conjectures SOURCES, MP-TAU) | Asks whether Ext-orthogonal rigid semibricks are finite. | Already answered negatively in this repository by brick-conjectures Claim 8 (Ext^1 only). Claim 19 strengthens this to all degrees. Not published elsewhere as far as found. |
| Marks–Šťovíček, arXiv:1503.04639v2, TeX 373, 409 | Conjecture: ring epimorphisms from functorially finite wide subcategories are universal localizations. | Our C -> R_S agrees with it (Claim 31). It is a universal localization at a finite set of maps, not at a two-term presilting complex. |
| Le Bruyn–Smith (homogenized sl2); Smith's note; Chirvasitu–Smith–Wong (Pacific J. Math. 2018); arXiv:1211.0936 | The homogenized U(sl2) is Koszul AS-regular of global dimension 4. Fat points correspond to finite-dimensional irreducibles; lines to Verma modules. | Confirms the reading of the seed B as a Beilinson-type truncation whose bricks are fat points. No Ext-cancellation or killing construction appears. |

## Conclusion

No checked source contains, implies or contradicts the strong form.
Every published positive Boundedness result needs finite projective
dimension or finiteness of the perpendicular category, and C violates
both. All published refutations are single witnesses with excess one. The
unbounded-excess phenomenon and the infinite all-degree orthogonal family
appear to be new relative to this check. The search was bounded: the
abstract-only items and the Happel chapter beyond its opening pages were
not read in full.

## Canonical implications

None for claims. The ledger may cite this note as the literature boundary
for Claims 19, 29 and 31–33.
