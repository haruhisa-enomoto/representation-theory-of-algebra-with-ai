Date: 2026-07-16T13:07:31+09:00
Agent: claude
Type: computation
Campaign: universal-op-algebraically-closed
Strand: hom-matrix-pivot
Related strands: tau-mesh-calculus, auslander-coordinates

# The swap-avoid law: a complete canonical bijection on inward A3

## The law

For `E` in `Q - S` (quotient-closed, not submodule-closed) define the
candidate partners

    F = (E - X) + V,   V = cl_S(E) - E  (E's Sub-violation set),
                       X = cl_Q(F) - F  (F's Fac-violation set, mutuality),

filtered by **defect avoidance**:

    F  is disjoint from  supp top Omega^2(B_E^cov)   (E's submodule-side
                                                      defect support),
    E  is disjoint from  supp top Omega^2(B_F^contra) (F's quotient-side
                                                       defect support).

The violation swap is the exchange datum; the defect avoidance is the
selection datum.  Conceptually the avoidance encodes the invertible-pair
legality of [I3] section 6 — the transport must land away from the
homological failure sites, the numerical shadow of "middle layers avoid
the wall".

## Measured

| control | `|Q - S|` | unique | ambiguous | none | injective | full bijection |
|---|---:|---:|---:|---:|---|---|
| inward A3 | 11 | **11** | 0 | 0 | yes | **YES** |
| lollipop r3 | 9 | 3 | 0 | 6 | yes | no |
| string 2-cycle | 71 | 33 | 7 | 31 | no | no |

On inward `A3` — the campaign's minimal chirality witness, where every
rigid statistic, every slide matching, and every previous normalization
law failed — the swap-avoid law is a COMPLETE canonical size-preserving
bijection `Q - S -> S - Q` (hence, with the identity on `Q cap S`, a
canonical bijection `L_Q -> L_S`).  The resolution of the two 3-by-3
ambiguity blocks is exactly by defect-support avoidance, sigma-equivariantly.

On the loop-carrying controls the swap SHAPE is too narrow ("none"
dominates on lollipop): partners there are not single-stage mutual swaps,
consistent with every previous loop-sector finding; the staged
(ladder-ordered) version remains the open construction, now with a
working single-stage law to extend.

## Reproduction

Inline probes (exact arithmetic; closure families from the
trace/joint-kernel oracles; defect supports via
`lib/python/subcat/auslander_category.py` on the QPA hom bases, GF(2)
scope); measured outputs quoted above; to be promoted to a permanent
experiment at the next consolidation together with the staged extension.

## Proposed ledger changes

- Record under O14: the swap-avoid law gives a complete canonical
  bijection on inward A3 (first complete canonical correspondence on a
  non-self-opposite control); partial with exact failure counts on
  lollipop and the string 2-cycle; the staged/ladder-ordered extension is
  the open construction for the loop sector.
