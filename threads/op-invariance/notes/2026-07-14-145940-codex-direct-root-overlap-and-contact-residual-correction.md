Date: 2026-07-14T14:59:40+09:00
Agent: codex
Type: correction
Campaign: universal corank five
Strand: occurrence-current conservation
Related strands: boundary-moment current; factor-tau ladder death geometry

# Correction: multiple direct roots have overlapping principal intervals

## 1. Correction to the direct-root scope

The fixed-base identity

```text
kappa_B=(r+3u)/6
```

in
`2026-07-14-145527-codex-nonprojective-root-seat-principal-stokes-table.md`
is correct.  The last paragraph of its Section 5 overstates how much of the
multiple-direct-root correction it contains.

If a five-support has two projective direct roots `P,R->q`, there are two
actual good two-bases

```text
B_P={P,q},       B_R={R,q}.                            (1.1)
```

The negative `N_(2,2)` term is correctly present in each fixed-base table
when its two next coordinates are coavailable.  However, the principal
intervals above `B_P` and `B_R` overlap.  In particular the good base
`{P,R,q}` and any common upper base must not be counted once for each root
witness.  Thus one may not sum the two values `kappa_(B_P),kappa_(B_R)`
without an additional root-pair inclusion-exclusion cell.

For the clean control with both roots feeding `q`, `tau(a)` outside, and no
other contact, each fixed-root interval is the `(2,1)` row and has value
`5/6`.  Their common good three-base `{P,R,q}` has localized weight `1/2`.
The union of the two root-seat intervals therefore has value

```text
5/6+5/6-1/2=7/6,                                     (1.2)
```

not `5/3`.  The remaining good bases below `q` contribute `-1/6`, giving
the full support value `1` in this control.  This exact calculation shows
both required decorations:

```text
root-pair overlap above q;
lower independent-root current below q.               (1.3)
```

The old `-binom(|R_h|,2)` in `Ext_2(h^+)` removes double counting of the
support by two direct root witnesses.  In the localized-curvature current,
its replacement is not just the negative degree-two base term: it is the
literal overlap of the two principal feasible intervals, together with
the separately indexed lower-root bases.

Accordingly, read Section 5's multiple-root sentence as follows:

- for one fixed direct root, the four-row table retains the correct
  coavailability subtraction;
- for two direct roots, add the root-pair overlap/lower-root cells (1.3)
  before comparing the total current.

## 2. Completed contact audit and exact residual

The nonprojective root-seat current now has three disjoint levels of
bookkeeping.

1. **One fixed good two-base, hook preserved.**  The principal identity
   `(r+3u)/6` is complete, including `S/L/A` activation or repair.
2. **Several direct root bases.**  Their principal intervals overlap as in
   (1.1)--(1.3).  A root-pair Cech term is mandatory; witness-level
   subtraction alone is not a current allocation.
3. **Hook-destroying or root-stem contacts.**  An arrow into `a` or `d`
   leaves the hypothesis that the hook endpoint is unavailable, while a
   reverse/fixed/return arrow can change the actual good-base tests without
   destroying the hook.  These use the existing finite
   middle-feeder/endpoint/fixed/fold morphology, but their localized
   `N_(e,r)` weights have not been computed.

Thus the precise residual after the principal Stokes theorem is

```text
root-pair overlap and lower-root allocation;
sigma pairing of the -1/6, +1/2, +2/3 principal charges;
localized weights at hook-destroying and reverse/fixed/return contacts.
                                                               (2.1)
```

No further unclassified support count remains inside one clean fixed-base
hook-preserving interval.

## Proposed ledger changes

- Retain the fixed-base principal Stokes table as proved.
- Do not state that its `(2,1)` row alone handles multiple direct roots;
  record the literal root-pair overlap and lower-root current as an open
  allocation interface.
- Use (2.1) as the exact residual of the nonprojective root-seat attack.
