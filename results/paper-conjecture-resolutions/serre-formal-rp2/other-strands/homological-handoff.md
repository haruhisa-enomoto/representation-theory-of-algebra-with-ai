# Homological selection and Sun's Serre criterion: bounded handoff

Author: `/root/homological_candidates`, 2026-09-28.
Evidence: source selection and an unresolved constructing route. No new
conjecture resolution, independent proof audit, or owner check is claimed.

## Selected exact target

The pre-existing ninth-campaign formal inventory records Chao Sun,
*Bounded t-structures on the bounded derived category of coherent sheaves
over a weighted projective line*, arXiv:1708.05274v3, entry 11 (zero-based
list position). In
`references/items/arxiv/1708.05274v3/source/arxiv-source.tex:2170–2172`,
the formal conjecture `der equiv all case` asserts Assertion `ass` for
every weighted projective line X. Assertion `ass`, at 2156–2158, says:

For a bounded t-structure on D = Db(coh X), with heart B, the inclusion
B -> D extends to a triangle equivalence Db(B) -> D if and only if the
Serre functor preserves the aisle.

The geometric category has a canonical-algebra derived interpretation;
root explicitly accepted this structural categorical target. The source's
weighted-line discussion fixes an algebraically closed field at line 1032.
Domestic and tubular types are proved in the same source. The remaining
case is wild type, with arbitrary bounded hearts.

This is distinct from the source's final conjecture `conj1` at 2381–2383,
asserting that every Ext-projective-free aisle is a shifted HRS aisle.
That other assertion is a conditional route in the paused
`brick-semibrick-bicompact` thread. It was not resumed here. In particular,
no work on its finite-simple-boundary or bicompact-heart consequences was
undertaken.

## Construction attempted and exact boundary

The source already handles finite-length hearts through silting/tilting
(proof at 2373–2377), and handles any heart whose vector bundles occur in
two consecutive old shifts (`concentrated equiv`, 2347 onward). These are
not new reductions. A counterexample would consequently have to avoid
both conditions, in particular by using a nonlength heart with bundles in
at least three old shifts.

The distinct route considered here was recollement by an exceptional
vector bundle E. Its perpendicular is derived equivalent to the module
category of a finite-dimensional hereditary algebra (`bundle perp`,
source 1330 onward). One could try gluing a nonlength heart on this
perpendicular with the E-factor, and compare right exactness of Serre
with higher-extension effacement in the resulting heart.

The obstacle is already visible in the source's exact reduction formula.
Let i_*: D1 -> D be the perpendicular inclusion and let E and S(E) lie
in B. For Y in B1 = B intersect D1, preservation of the aisle by
S1 = i^! S i_* requires the coevaluation map

    H^0_B(S i_*Y) -> Hom_B(H^0_B(S i_*Y), S(E))^* tensor S(E)

to be an epimorphism. Right exactness of S on D alone does not supply
this surjectivity. Sun proves it if E or S(E) is simple in B
(`der equiv reduction`, source 2244 onward).

Serre duality and the recollement do supply a simple intermediate
extension: the image of the nonzero map E -> S(E) is the simple top of
E and the simple socle of S(E). This is explicitly recorded in the source
after `simple in A_t heart`, around 2315–2319; it is not a new lemma from
this investigation. It does not imply that either endpoint is simple.
Both the kernel and cokernel may be nonzero. Thus simply replacing the
source's simplicity hypothesis with the existence of a simple top would
leave the central epimorphism and derived-full-faithfulness steps unproved.

No concrete glued heart satisfying Serre right exactness and violating
realization was constructed. Nor was the needed general epimorphism or
existence of a suitable simple endpoint proved. The first conjecture
remains unresolved by this strand, independently of the paused second
conjecture.

## Source-status work and limits

Root owns current-version and forward-citation screening. Root reported
correct source identities, complete provider counts SS 6 and OA 4, merged
6 citing works. These counts are root's supplied provenance, not a separate
provider query by this agent.

The locally available citing paper Wu–Zhang, arXiv:2608.28187v1, was checked
only for target status. In
`references/items/arxiv/2608.28187v1/source/main__1_.tex:985`, its sole Sun
citation uses Theorem 4.18 for the description of Euclidean-quiver hearts.
The surrounding application, 955–1003, concerns the stability support
property. Targeted source searches found no statement resolving Sun's
all-weighted-line Serre criterion. This is a bounded source screen, not a
proof audit or a complete current-status conclusion.

The other potentially relevant citation reported by root,
arXiv:2403.07252, *Serre functor and torsion pairs*, was not available in
the local catalog/source tree when checked. It was not fetched by this
agent. Its status comparison remains with root.

## Selection exclusions established during this pass

1. Schmidt arXiv:0801.0651v1, Conjecture 6.1 at source 1635–1637, is
   exactly the recorded HI196 closure. It was released without revisiting
   the proof.
2. CKWW arXiv:2109.11278v3, appendix conjecture at 2365–2367, is distinct
   from the separately owned Keller singular-Hochschild comparison but is
   the same dg universal-localization target already investigated in
   campaign 15. The prior scratch note
   `.research-scratch/homological-implications/2026-09-27-fifteenth-campaign/homological/CKWW-localization-progress.md`
   has a homological-epimorphism lemma and the unresolved identification
   of the localization kernel with the subcategory generated by cones(S).
   No genuinely new mechanism was established here; the route was not
   promoted or replayed.
3. Elagin–Lunts arXiv:1901.09461v2 has separate rationality/nonnegativity
   and equal-Serre-dimension comparison conjectures, but no concrete new
   mechanism was found. Its old upper-Serre-zero boundary was not resumed.
   An anisotropic-conic reading of “irrational curve” was explicitly set
   aside: the intended geometric meaning is unresolved and root rejected
   allocation of that semantic/geometric route.
4. Ingalls–Paquette's idempotent self-orthogonality conjectures are
   already proved in the cited papers. The finite-dimensional and graded
   cases are announced and then proved in arXiv:1405.5429v2 (source 456
   onward); the remaining semiperfect case has an explicit proof in
   arXiv:2111.03311v3, `paper.tex:583–595`, label `proof:ingalls`.
   This is a literature selection correction, not a campaign resolution.
5. Kvamme–Marczinzik arXiv:1805.00274v2 is the already recorded
   Co-Gorenstein/Nakayama gap in `beligiannis-nakayama-audit/LEDGER.md`
   and HI9. The established orthogonality to resolution terms of DA does
   not establish coverage of all projectives. No new route was found,
   and the separately owned gap was not attacked here.

## Artifacts and stop

No canonical state, manuscript, catalog, computation program or data output
was changed. No new source-fetch or citation-provider process was started.
This scratch handoff is the sole artifact. Root requested a bounded stop
while a separate constructing strand developed a concrete candidate; no
other agent's proof was read or rechecked.
