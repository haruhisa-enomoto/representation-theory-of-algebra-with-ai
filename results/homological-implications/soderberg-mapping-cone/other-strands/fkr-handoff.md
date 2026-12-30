# FKR structural strand: exact new lemma, conjecture still open

Author: `/root/paper_candidates`, 2026-09-28. Stopped at the lead's
request while a disjoint constructing strand approaches completion.
No independent proof or counterexample audit was performed.

## Target and source boundary

Flores–Kimura–Rognerud, *Combinatorics of quasi-hereditary structures*,
arXiv:2004.04726v3, `references/items/arxiv/2004.04726v3/source/main.tex`,
Conjecture `conj-qh-lattice-poset` at lines 3157–3159: for every finite
poset P, the quasi-hereditary-structure poset of its incidence algebra is
a lattice iff P has no induced crown Z_n, even n≥4.

This is a pre-existing target in
`.research-scratch/homological-implications/2026-09-27-seventeenth-campaign/fresh/catalog-conjectures.txt:37–41`.
The current campaign reused the twenty-fifth source/status screen and
found no internal closure or competing allocation. That prior root screen
checked the published identical Conjectures 1.8/6.4, DOI
10.1016/j.jcta.2021.105559. Its citation graph is
`data/homological-implications/quasihereditary-lattice/citations.json`:
SS13, OA5, 14 merged, with both provider queries complete. Relevant later
sources 2507.16575v1 and 2210.17104v2 did not supply the general incidence
conjecture's closure in that screen. This is reused bounded coverage,
not a fresh exhaustive priority check. No provider query or source fetch
was made here.

The source's active theorem at lines 3165ff assumes the incidence algebra
is hereditary. Its different tree-quiver conjecture excerpt at line 3584
belongs to inactive old writing inside the `\if()` block starting at 3580;
the active source already proves that tree-quiver criterion. It is not a
fresh eligible conjecture.

## New constructing result

The full proof is frozen in `fkr-root-order.md`, SHA256
`c58d14aa906dd4e8547289264484b47fbaccd2b4887f4d6e9ab5485c66950ad2`.

For a quasi-hereditary weight order w, let r_w(i,x) be the maximum in
that weight order of the poset interval [i,x]. Then, over every field,

    [w_1]≤_QH[w_2]
    iff r_{w_2}(i,x)≤_P r_{w_1}(i,x) for every i≤_P x.

The root maps are intrinsic to quasi-hereditary structures. The proof
supplies the necessary criterion for a thin projective quotient to have
a standard filtration, so it compares the actual filtration order rather
than only inclusions between standard supports. Evidence level:
`proved/agent`, not independently audited or owner-checked.

## Remaining gap

In a crown-free poset every interval is a lattice. A common lower bound
in quasi-hereditary order must have roots above the pointwise joins of
the two input root maps. Those joins need not themselves form a valid
root map, already on the four-element diamond. The note records a forced
repair mechanism on the smaller interval ending at each newly required
join. No proof establishes that all these repairs have a unique least
valid completion. This is the unresolved global compatibility/leastness
step. The general induced-crown obstruction outside hereditary incidence
algebras is also not proved by this strand.

No new finite-module computation or larger poset census was run. One
read-only host operation intersected standard-support sets from the
previous size-five QPA data and recovered the diamond obstruction;
the example and the new lemma are proved symbolically in the note.

Owned new files are only this handoff and `fkr-root-order.md` under the
twenty-seventh scratch directory. No new data outputs, canonical edits,
manuscript changes, or commits were made. FKR remains open; it must not be
counted as this campaign's resolution.
