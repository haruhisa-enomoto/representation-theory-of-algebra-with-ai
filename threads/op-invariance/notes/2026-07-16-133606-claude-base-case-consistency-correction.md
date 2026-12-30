Date: 2026-07-16T13:36:06+09:00
Agent: claude
Type: correction
Campaign: universal-op-algebraically-closed
Strand: hom-matrix-pivot

# Correction: the base case is locally consistent; the clash is global

Correcting the plan of `2026-07-16-132926` / `133129` / `133356`:

1. `delta_Y = 0` (at `Z = Y`) would make `id_Y` lift, splitting the
   approximation sequence and putting `Y in add E` directly.  So on a
   genuine violation `delta_Y >= 1`, and the Schur DIAGONAL there is
   `S_E(Y,Y) = delta_Y >= 1 > 0` — POSITIVE.  This matches the failure
   probe exactly (diagonals never go negative) and shows my earlier
   "prove delta = 0" plan was aiming at something false-shaped: the
   inertness lemma as stated cannot hold at `Z = Y`.
2. In the base case (`N' = 0`) the defect identity reads
   `D(Y) = -delta <= 0`: the violation's own column is CLEAN.  Together
   with the row identities and two-sided semicontinuity, the base-case
   configuration is locally consistent with the full numerical package —
   no contradiction lives inside one approximation sequence.
3. The probe's off-diagonal negativity is therefore FED BY THE KERNEL:
   in general `D(Y)_Z = -delta_Z - D(N')_Z`, so the fake trace
   overshoots at `(Z, Y)` exactly when the kernel's non-`E` part carries
   defect at `Z` exceeding the lifting obstruction (`-D(N')_Z >
   delta_Z`).  The Schur hypothesis bounds `D(N')_Z <= 0` but its
   MAGNITUDE is what transmits failure from the kernel's columns to the
   violation's column.
4. Corrected proof shape for the general knitting converse: a GLOBAL
   descent.  Assume the full package and a violation; follow the chain
   `Y -> N' -> (approximations/trace sequences of N'-summands) -> ...`;
   the feed identity propagates defect magnitudes along the chain, and
   the proof must exhibit a descent measure (dimension, tau-fan depth,
   or relative-projective resolution length in the claims 55-65
   structure) that strictly decreases until a column is forced negative,
   contradicting Schur.  Equivalently: in the `add E`-relative exact
   structure, a violation would force an infinite strictly-descending
   chain of relative syzygies outside `add E`, impossible in a
   representation-finite category.  The relative-syzygy descent is the
   correct formal home (relative global dimension of the `E_R` structure
   with `R = add E` — again claims 55-65/62 territory, now with the
   right statement: the numerical package forces FINITE relative
   resolutions, a violation forces them infinite or defect-negative).

Next discriminator: verify the feed mechanism empirically (for
failing-column cases, the kernel's `N'`-part carries the matching
defect), then formalize the relative-syzygy descent.

## Proposed ledger changes

- Supersede the "relative-conflation inertness" statement of note 133356
  by the relative-syzygy descent plan above; facts 1-3 of that note and
  the identities of 132926/133129 remain proved and feed the descent.
