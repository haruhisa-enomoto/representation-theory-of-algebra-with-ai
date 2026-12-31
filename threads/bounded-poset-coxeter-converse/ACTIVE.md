# Active state: bounded-poset Coxeter converse (dormant handoff)

Status: dormant (last work 2026-12-31; parent `terminal-ideas-campaign` completed; see [`LEDGER.md`](LEDGER.md)).
Last updated: 2026-12-31T19:25:17+09:00 by Codex

## Exact live subtarget

Let `P` be a finite bounded poset with vertices in a linear-extension order.
For `x` put `D_x=P minus upward-closure(x)`. Claim 2 identifies the Coxeter
row and the terminal injective support through the upper links
`L_(x,y)=Delta((D_x)_(>y))`:

```text
C_(x,y) = -chi_tilde(L_(x,y)),
terminal labels = labels attaining the largest nonzero cohomology degree.
```

Let `p(x)` be the earliest label with nonzero Coxeter entry and let `T` be the
union of all terminal-label sets. Prove:

```text
if T is not the full vertex set, then max(vertex set minus T)
does not belong to image(p).
```

This implies that bijectivity of `p` forces `T` to be all vertices. The dual
form of claim 1 then makes `KP` Auslander regular and closes the missing
converse. The stronger finite-data target is `p(x)` belonging to the terminal
support of `P(x)` whenever `p` is bijective.

## Work strata

1. **Terminal-coverage extraction — closed.** The induction in
   arXiv:2608.03856v1 needs only coverage of projectives by possibly
   decomposable terminal terms. Recorded as claim 1.
2. **Upper-link translation — closed.** Claim 2 expresses every Bass
   multiplicity and Coxeter entry by reduced upper-link cohomology.
3. **Coxeter-to-coverage bridge — partial.** Claim 3 makes pivots intrinsic
   and gives 2-Gorensteinness. Claim 4 proves the converse with pointwise
   terminal equality in order dimension at most two. Claim 5 settles the converse for
   Boolean completions through rank six and reduces it to simple
   perfection at arbitrary Boolean rank. The general bridge
   remains unresolved. Prove the maximal-missing-label
   lemma, the pointwise strengthening under bijectivity, or a Hall/rank
   substitute in the upper-link model.
4. **Failure-directed exact search — conditional.** If stratum 3 exposes a
   genuinely false lemma, search its minimal failure shapes with the QPA
   engine and preserve a certificate for any campaign counterexample.
5. **Audit status.** Independent audits remain deferred by standing research conventions.

## Current evidence and cautions

- Exact `GF(2)` bounded-poset data through eleven vertices satisfy the campaign
  equivalence for every linear extension. All 381 Coxeter-good representatives
  at sizes ten and eleven have a unique terminal label in each row and satisfy
  pointwise pivot-terminal equality; QPA also classifies all 381 as Auslander
  regular over `GF(3)`. The maximal-missing-label lemma was checked on every
  linear extension of every bounded poset through eleven vertices. These are
  finite results.
- Random larger QPA samples satisfying the Coxeter condition have been
  Auslander regular. This is diagnostic only.
- A seven-vertex non-Auslander-regular example shows that an injective label
  can occur in two coresolution degrees and cancel in the Coxeter Euler sum.
  Therefore `p(x)` need not equal the terminal label of `P(x)`.
- Claim 2 localizes the only remaining issue: reduced Euler characteristic can
  cancel even when upper-link cohomology is nonzero. The likely proof needs an
  extremal or Hall argument showing that a pivot permutation prevents those
  cancellations from hiding a globally missing top-degree label.

## Route switching rule

Continue the extremal and rank formulations while they create new structural
constraints. Switch to exact counterexample search if a concrete failure mode
survives those constraints. If expected value clearly declines, record the
obstruction and return allocation to the
[`terminal-ideas-campaign`](../terminal-ideas-campaign/LEDGER.md) for a pivot.
