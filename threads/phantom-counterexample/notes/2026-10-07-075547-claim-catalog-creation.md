# Claim catalog creation and crosswalk

Date: 2026-10-07T07:55:47+09:00
Agent: claude (refactor helper)
Type: canonical record curation and citation crosswalk; no new mathematical evidence

Until 2026-10-07 this thread kept its durable claims as an inline ledger
table with identifiers `P1`--`P63` (and `P58b`), with `Claim catalog:
inline`. `docs/RECORDS.md` requires a separate `CLAIMS.md` for every
thread that holds durable mathematical claims, so the table moved to
[CLAIMS.md](../CLAIMS.md). The full former table is preserved verbatim in the
[ledger history note](2026-10-07-075518-ledger-history-before-compaction.md).

No owner direction, campaign status, or evidence status changes. Some
compound status strings were shortened where conjectural parts left the
statement; those conjectural parts stay in the cited notes.

## Curation decisions

- Group the claims by subject: the exact KLS algebra; Extension; Serre
  orbits, GARC, periodicity, and Yamagata; Boundedness, presilting, and
  minimal phantom objects; the Liu--Shen model.
- Merge P5 into P21, P9 into P12, P26 with P34, P46 with P47, and P58 with
  P58b, along their lineage.
- Remove P39: the right Auslander--Reiten map characterization is now proved
  by Klász--Kleinau--Marczinzik--Marquardt, arXiv:2608.03856v1, so its finite
  corner census no longer bounds an open question.
- Remove P54: its class-zero mechanism was refuted by P56 (now Claim 50);
  its sweep counts remain in its note.
- Drop temporary conjectures, census counts, mechanisms, and next-step text
  from statements (P42, P43, P44, P45, P49, P50, P51, P53, P58b). They
  remain in the cited notes and in the history note.
- Historical notes keep the old `P` identifiers.

## Old-to-current identifiers

| Old | Current | Note |
|---|---|---|
| P1 | 1 | Tensor-stable additive invisibility |
| P2 | 2 | Spectrum-level Cartan equivalence |
| P3 | 3 | Radical and polynomial invisibility |
| P4 | 10 | Krah--Kalck answers the presilting Rank Question |
| P5 | 15 | merged into Golod--Shafarevich formal-hull gate (with P21) |
| P6 | 11 | Exact folded-corner compiler |
| P7 | 4 | Finitistic and rigidity theorem for the KLS algebra |
| P8 | 12 | One-periodic Extension obstruction |
| P9 | 36 | merged into derived-twist orbit obstructions (with P12) |
| P10 | 13 | Even-period compiler and low-amplitude bar obstruction |
| P11 | 31 | Krah-surface Serre-orbit return bound |
| P12 | 36 | Derived-twist orbit obstructions (with P9) |
| P13 | 7 | Singular Hochschild cohomology of the KLS algebra |
| P14 | 8 | Selfinjective realization and trace obstructions |
| P15 | 26 | Standard Periodicity-compiler closure |
| P16 | 27 | Extreme hyper-Ext GARC-tail obstruction |
| P17 | 29 | Positive-twist and repetitive-orbit obstructions |
| P18 | 30 | Twisted-Kronecker GARC compiler and materiality boundary |
| P19 | 28 | Complete internal phantom GARC-tail obstruction |
| P20 | 14 | Marked-corner smoothness and Koszul-dual boundary |
| P21 | 15 | Golod--Shafarevich formal-hull gate (with P5) |
| P22 | 16 | Complete explicit-object Extension closure |
| P23 | 5 | Injective generation and big finitistic dimension |
| P24 | 37 | Phantom-twisted Boundedness and width obstructions |
| P25 | 38 | Wakamatsu compactness and heart obstruction |
| P26 | 9 | Marked KLS enlargement (with P34) |
| P27 | 17 | All (-1)-curve formal hulls are infinite |
| P28 | 32 | Derived Yamagata trace and locality theorem |
| P29 | 33 | Rank-zero cellwise scalar return |
| P30 | 6 | Exact eventual bimodule period and FAC |
| P31 | 18 | Rational-curve and thickening formal-hull obstructions |
| P32 | 19 | Picard obstruction for relation-dense extension cones |
| P33 | 34 | Uniform return for reflected rank-zero mutations |
| P34 | 9 | merged into marked KLS enlargement (with P26) |
| P35 | 35 | Cyclic-cover nonsplit-descent cap |
| P36 | 20 | Fourth-syzygy splitting in the Extension funnel |
| P37 | 21 | Pagoda finite-H0 gate and central-slice tail |
| P38 | 39 | The v2 tilting wall and singular Boundedness near misses |
| P39 | REMOVED | AR-map corner census; the conjecture is now proved by KKMM arXiv:2608.03856v1. Content: notes/2026-08-05-091633-iwanaga-ar-map-corner-census.md and its manifests |
| P40 | 22 | Marked-theta and acyclic-unfolding returns |
| P41 | 23 | Drift-corner swallowing and coherent funnel closures |
| P42 | 24 | Parity obstruction and odd-P_x design closures (conjecture moved to note) |
| P43 | 25 | Three-vertex routing and sink absorption (conservation conjecture moved to note) |
| P44 | 40 | Drift bi-orthogonality and the one-dimensional Boundedness wall |
| P45 | 41 | Radical-square-zero cliques and the tangent wall |
| P46 | 42 | Minimal phantom objects and same-class pairs (with P47) |
| P47 | 42 | merged into minimal phantom objects and same-class pairs (with P46) |
| P48 | 43 | Two-term glue impossibility |
| P49 | 44 | Three-term minimal patterns |
| P50 | 45 | Class-zero presilting and the silting bridge |
| P51 | 46 | Gentle band objects and the gentle exclusion |
| P52 | 47 | Phantom rigidity (Kalck cross-check also cited by 46) |
| P53 | 48 | Minimal objects are class-zero spherelike objects |
| P54 | REMOVED | class-zero mechanism corrected by P56 (now 50); census in notes/2026-08-05-190000-skew-gentle-orbifold-stratum-opened.md and notes/2026-08-05-210000-covering-criterion-and-p54-correction.md |
| P55 | 49 | Radical-square-zero exclusion |
| P56 | 50 | Skew-gentle covering criterion |
| P57 | 51 | Torus-cover reduction and the bipartite wall |
| P58 | 52 | Skew-group band hunt: sigma-intersection wall (with P58b) |
| P58b | 52 | merged into sigma-intersection wall (with P58) |
| P59 | 53 | Explicit Liu--Shen witness and deformation obstruction |
| P60 | 54 | Liu--Shen projected-projective single-cone obstruction |
| P61 | 55 | Persistent positive self-Homs under Liu--Shen regrading |
| P62 | 56 | Weightwise Euler obstruction to regrading |
| P63 | 57 | Class-zero objects with finite obstructed deformation hulls |

## Removed entries, verbatim

These rows are copied verbatim; their relative links resolve from the
thread directory, not from this note.

- Former row: | P39: Iwanaga near-miss corner and minimal-deformation boundary | verified-computationally | Over `GF(2)`, the 10- and 11-vertex Iwanaga generator-cogenerator near misses have well-defined nonbijective right AR maps, and none of their 3,070 nonzero vertex corners is a counterexample or unresolved.  In the 10-vertex host every nonzero diamond-coefficient deformation has the same collision; the monomial boundary that reroutes the missing terminal simultaneously deletes the Auslander violation and first gate.  A minimal sink repair has a decomposable terminal term, while the canonical `+S2` completion repairs the permutation but is Auslander--Gorenstein.  The corner conclusion transfers to the algebraic closure of `GF(2)`. | [Iwanaga census and deformation note](notes/2026-08-05-091633-iwanaga-ar-map-corner-census.md); [scalar-extension theorem](../ar-map-counterexample/notes/2026-07-21-110658-scalar-extension-invariance.md); [census manifest](../../results/phantom-counterexample/ar-map-iwanaga-corner-census.json); [deformation manifest](../../results/phantom-counterexample/ar-map-iwanaga-deformations.json) |
- Former row: | P54: skew-gentle orbifold stratum opened | width-3 sweep + five-term unfoldings closed; class-zero mechanism found; construction gap identified | Circle around two punctures on a skew-gentle orbifold model is gradable (puncture winding 1) and has identically-vanishing K_0 class (loop letters cancel every vertex pairwise) -- the first structural class-zero mechanism.  Host 1 (I={ab}) width-3 sweep: 38,371 cases, floor (2,1,1), zero hits.  Host 2 (I={ab,bc}) five-term unfoldings: same-tag = C + C[-1] (decomposable), mixed-tag class nonzero (chi = 4 = Euler check; new general-length chain engine validated both ways).  Epsilon-turn analysis: invertible turns contract, degenerate turns disconnect -- the naive unfolding cannot glue; the true circle object needs the Burban-Drozd triple construction of arXiv:2212.10369 (now in references/). | [Orbifold note](notes/2026-08-05-190000-skew-gentle-orbifold-stratum-opened.md) |
