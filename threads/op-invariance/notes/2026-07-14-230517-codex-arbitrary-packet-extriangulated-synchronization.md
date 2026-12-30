Date: 2026-07-14T23:05:17+09:00
Agent: codex
Type: synthesis
Strand: marked-ideal-factors
Campaign: arbitrary-packet-extriangulated-envelope
Related strands: factor-tau-ladders, exact-rejectivity, shell-interaction, op-induction

# Synchronization: canonical arbitrary-packet extriangulated theory

## Canonical state synchronized

The ledger is synchronized through the arbitrary-packet checkpoint
`2026-07-14-225849-codex-extriangulated-packet-program-checkpoint.md`, with
the later audit/root-gap conclusions incorporated.

The durable package is:

1. Every finite additive killed packet `R` has a canonical extriangulated
   factor

   ```text
   U_R=(mod A,R-conflations)/[R]
   ```

   with projective/injective walls `pi(A,tau^-R)` and `pi(DA,tau R)`.
2. Old walls detect ambient quotient/submodule closure; full
   extriangulated walls detect deflation/inflation closure.  The shell
   equality criteria, top coatom coefficients for nonzero factors, charge
   formulas, and full-wall balance hold without closure assumptions.
3. For an indecomposable projective `P`, the induced structure is exact iff
   `P` is simple.  `k[x]/(x^2)` is the absolute one-simple failure;
   hereditary `A2` is only hereditary-minimal.
4. The intrinsic tau wall equals the E-wall plus killed-middle cut vertices.
   A2 separates the two walls and extriangulated closure from RR; inward A3
   separates intrinsic root visibility from RR even when the walls agree.
5. For `R subset B`, cumulative refinement gives

   ```text
   (E_B/[R])/[B/R]  equivalent to  E_B/[B]
   ```

   as extriangulated categories.  Native unrefined Markov iteration is not
   asserted.

The naked-projective package was adversarially audited.  The core theorems
survive; the audit corrected only global minimality language and the
rank-zero coefficient convention, and supplied the ideal-quotient isoclass
lemma needed by the genuine-shell argument.

## Open boundary

For a finite tau-category, intrinsic root visibility makes the final factor
strict by Iyama's strictness criterion.  To deduce right rejectivity one still
needs the separate condition

```text
S+(final factor) lies on the surviving old plus wall.
```

No proof or counterexample to this implication was obtained.  All 17
projective-deletion controls in A3/A4 over `GF(2)` satisfy
`Root_tau+=>RR`; this remains bounded evidence only.  The reverse implication
is false in inward A3.

Thus O9 now targets this exact `S+` containment gap, followed by transport of
the essential-ladder/cut state through cumulative refinement.  Full OP and
the suspended corank-five campaign remain excluded.

## Ledger actions

- Corrected the current theory map: naked factors do have a canonical
  extriangulated structure.
- Strengthened row 56 with the WIC extriangulated visibility bridge.
- Added rows 62--65 for the arbitrary-packet envelope, universal static
  dictionary, four-wall separation, and cumulative-refinement Fubini.
- Replaced O9 by the intrinsic-root-to-RR discriminator.
- Updated cautions 45--46 and added cautions 51--54.
- Updated the op-invariance thread index row to the new cutoff and
  opportunity.

## Verification

The permanent commands are:

```text
uv run python experiments/op-invariance/naked_projective_exactness.py
uv run python experiments/op-invariance/naked_projective_tau_wall_probe.py
```

Both pass.  The second command covers 17 A3/A4 projective deletions and
stores full accepted-subset certificates over `GF(2)`; the displayed A2 and
inward-A3 separating arguments are structural and field-independent.

## Proposed ledger changes

- None beyond the synchronization actions above.
