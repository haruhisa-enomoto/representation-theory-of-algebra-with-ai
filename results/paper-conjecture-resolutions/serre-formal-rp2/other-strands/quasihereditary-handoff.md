# Flores–Kimura–Rognerud incidence-algebra lattice conjecture

2026-09-28; constructing agent `/root/paper_candidates`. Status: open; no
counterexample and no general proof obtained. This strand stopped after the
bounded pilot at the lead's request. No independent mathematical audit was
performed or commissioned.

## Eligible recorded target

The pre-existing inventory
`.research-scratch/homological-implications/2026-09-27-seventeenth-campaign/fresh/catalog-conjectures.txt:37–41`
records the two occurrences of the same conjecture in Manuel Flores, Yuta
Kimura and Baptiste Rognerud, *Combinatorics of quasi-hereditary structures*,
arXiv:2004.04726v3. The local primary source is
`references/items/arxiv/2004.04726v3/source/main.tex`.

Conjecture `conj-qh-lattice-poset`, lines3157–3159 (intro repeat547–549): for
every finite poset P, the poset of quasi-hereditary structures of its
incidence algebra is a lattice if and only if P has no full/induced crown
Z_n, for even n≥4. This is an algebraic classification assertion about
standard-filtered subcategories. It is not the previously closed Fei target.
An exact-title/author/source search in canonical thread records found no
closure or separate allocation. Root performs the current-literature screen.

Source distinctions essential for reuse:

- Lines3154ff define incidence algebras by the interval basis. The field is
  arbitrary (fixed-field convention at3058).
- Theorem `thm-qh-lattice-poset` at3165 proves the assertion when A(P) is
  hereditary. The source's diamond-free criterion is at3283–3295.
- The inventory's apparent tree/D4 conjecture at3584 is **commented old
  writing**, inside `\if()` beginning3580. Do not select it as a current
  conjecture. The active tree theorem uses all the specified oriented
  extended-D quivers, not only D4.
- The order on quasi-hereditary structures is
  a≤b iff F(Δ_b)⊆F(Δ_a), source887–893.
- The standard-surjection criterion (`lem-surj-Dec`,908ff) has its converse
  only under the hereditary hypothesis. Comparing standard supports is
  insufficient for general incidence algebras.

Root's source-only return: published Conjectures1.8 and6.4 retain the same
arbitrary-incidence statement, DOI10.1016/j.jcta.2021.105559. Provider screen
SS13/OA5 yielded14 merged records, stored at
`data/homological-implications/quasihereditary-lattice/citations.json`.
Root found no matching settlement; the two closest inspected continuations
were2507.16575v1 (tilting approach, linear quadratic Nakayama specialization)
and2210.17104v2 (connectedness by adjacent transpositions). This is a bounded
status check, not a priority guarantee. See root's own source record for its
precise acquisition/current-version details.

## Constructing route and finite pilot

The first candidate was the four-element diamond0<1,2<3. Its incidence
algebra has14 quasi-hereditary structures and the computed order is a
lattice. A tempting pair from support comparisons fails to be a
counterexample: the alleged lower standard-filtered category lacks a
filtration of one of the relevant length-two standards. That incorrect
comparison was discarded before any result was asserted.

For a total order≼ on P, the standard at i has support

    D_i={x≥i : y≼i for every y in the interval[i,x]}.

This follows by quotienting the thin projective P_i by the traces of the
projectives at weights above i. Each P_i is one-dimensional on its upset
and has identity structure maps. A submodule of any thin subquotient is
specified by a support upset in that subquotient. Thus a standard filtration
can be found exhaustively by enumerating these candidate flags and using
QPA to construct each inclusion/cokernel and compare the factor to a
standard module. The script does that; it does not substitute support
containment for the quasi-hereditary order.

Every quasi-hereditary structure has a total-order representative. Source
Proposition `simple-def-qh` at765ff permits testing total orders by the
existence of standard filtrations of every projective: total orders are
adapted, and these thin standards have the required diagonal multiplicity.
For two resulting structures, testing that each standard of b has an
a-standard filtration is equivalent to F(Δ_b)⊆F(Δ_a), by extension closure.

The host program generates all naturally labelled finite posets, reduces
by exact combinatorial isomorphism, and enumerates orders/flags. The
source-faithful QPA backend constructs each incidence quotient algebra,
projective, submodule inclusion, quotient factor and module isomorphism
test. QPA uses right modules with left-to-right path concatenation. The
coefficient field is **GF(3)**. Preflight
`uv run python tools/research_preflight.py --profile qpa` passed; backend
`qpa-rust0.1.0`, Python binding from `<local-path>`.

Computed pilot results:

| Poset size | Isomorphism classes | Contains an induced crown | Matches conjecture |
|---|---:|---:|---:|
|5|63|11|63|
|6|318|108|318|

For each class, all standard-module classes arising from total orders were
enumerated. The resulting finite order was tested for unique joins and
meets; a nonlattice witness search stops at its first failure. No class
contradicted the conjecture. This is a finite exploration only; neither
arbitrary sizes nor other coefficient fields are certified here. These
counts are not a general resolution and should not be recorded as one.

No test beyond six elements was started. A possible future structural route
would require proving that an appropriate deletion/insertion of a beat
point preserves lattice structure, or extending the source's interval
embedding argument beyond hereditary incidence algebras. Neither lemma
was established. Mere crown-free dismantlability is not a completed
representation-theoretic reduction.

## Owned scratch files and reproduction

All paths below are in this directory; no canonical files were edited.

```
uv run python .research-scratch/homological-implications/2026-09-28-twenty-fifth/papers/search_small.py 5 .research-scratch/homological-implications/2026-09-28-twenty-fifth/papers/n5.jsonl
uv run python .research-scratch/homological-implications/2026-09-28-twenty-fifth/papers/search_small.py 6 .research-scratch/homological-implications/2026-09-28-twenty-fifth/papers/n6.jsonl
```

SHA256:

- `probe_incidence.py`: `12b5588b5507dedc78d61ed1067abac94ab6846ba36c8150140f3856bd4a9999`
- `search_small.py`: `7ef66e62d0a3b84d70a452433b6e5db3787a43fe195fb7aa4de73b7903b388e0`
- `n5.jsonl`: `31d5a14892e40646f1bac712fe1d836036e7a233ea287c6260995f2fcc018075`
- `n6.jsonl`: `d9beb891950fb5e1e2a69d025c6493979d23291ec074a49fc53317c4e0a60704`

The five-element run used2089 QPA quotient constructions and15341 QPA
factor-isomorphism tests; the six-element run used20201 and355738,
respectively. No data/ output was created by this constructing agent; the
root-owned citation JSON above is separate literature evidence.
