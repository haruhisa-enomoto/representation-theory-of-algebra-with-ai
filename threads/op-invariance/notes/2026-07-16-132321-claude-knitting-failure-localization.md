Date: 2026-07-16T13:23:21+09:00
Agent: claude
Type: computation
Campaign: universal-op-algebraically-closed
Strand: hom-matrix-pivot

# Numerical failure at non-closed sets localizes at violation rows/columns

## Measured (exact rational arithmetic, GF(2) Hom data)

For every NON-quotient-closed subset `E` of the cyclic/loop controls, the
first failing numerical condition of claim 93 was classified:

| control | unimodularity fails | U-positivity fails | Schur fails (given both hold) |
|---|---:|---:|---|
| `k[x]/x^2` | 1 | 0 | — |
| cyclic C3 `rad^2` | 1 | 27 | 9, ALL off-diagonal at a violation row/column |
| lollipop `r3` | 62 | 45 | 1, same localization |
| string 2-cycle | 240 | 1649 | 63, same localization |
| `res7_k2` | 10 | 34 | 4, same localization |

Zero false positives (criterion exactness reconfirmed); zero
Schur-failures at a diagonal; zero away from violations.  With
`S_E(Z,Y) = [Z,Y] - [Z,T_Y]` (the formal-trace pairing), the empirical
law is:

> **Sharpened knitting target.**  If `E` is not quotient-closed but
> `H_EE` is unimodular with `U_E >= 0`, then some violation `Y` (a member
> of `cl_Q(E) - E`) has a strictly negative Schur entry in its row or
> column: the fake trace `T_Y` overshoots the true Hom somewhere
> (`[Z, T_Y] > [Z, Y]`), or dually in the row form.

This is stronger leverage than the End-dimension inequality of
`2026-07-16-131909-...md` (which is its diagonal shadow): the proof may
choose WHERE to exhibit the overshoot, and the violation supplies an
actual epimorphism `E' ->> Y` whose right-approximation property gives
`[X, E_Y] >= [X, Y]` for all `X in E` — structure the directed proof
never used.  Note also `[T_Y, T_Y] = [T_Y, Y]` always (previous note), so
the Hom-order saturates at `Z = T_Y`; the overshoot must be found
elsewhere, and rep-finiteness (Auslander determination, nondegeneracy of
the Hom pairing on the split Grothendieck group) plus `w = [Y] - [T_Y]
!= 0` with `Hw >= 0`, `Hw|_E = 0` is the exact remaining configuration
to refute when `Y in Fac(add E)`.

## Proposed ledger changes

- Record under O14/claim 93: the general knitting converse's target is
  the violation-localized Schur negativity above
  (`verified-computationally` on the five stated controls, exhaustive
  over all non-closed subsets); the End-dimension inequality is its
  diagonal shadow.
