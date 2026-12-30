Date: 2026-07-16T13:39:32+09:00
Agent: claude
Type: correction
Campaign: universal-op-algebraically-closed
Strand: hom-matrix-pivot

# The ledger cannot self-contradict; the missing input is positivity-forcing

Correcting the plan of `2026-07-16-133735-claude-obstruction-compensation-ledger.md`:

The node identities of the obstruction-compensation ledger are proved
UNCONDITIONALLY from exact sequences — they hold for every algebra, every
`E`, every node.  Therefore no telescoping, leaf-evaluation, or
cycle-parity argument on the ledger alone can contradict the Schur
hypothesis: checked explicitly, the alternating telescope terminates
consistently at base-case leaves (`|D| = delta + c >= 0`), and
package-consistency at each node is just the bound
`-D(N') <= delta + c`, an inequality reality can satisfy nodewise.  The
flow reformulation is bookkeeping, not leverage.

What the knitting converse still needs is an input that FORCES a
positive defect (an overshoot `[Z, T_V] > [Z, V]`) somewhere when a
violation exists — i.e. a genuinely representation-theoretic positivity
source beyond Hom-exact-sequence identities.  Candidate sources, in
order of promise:

1. **Zwara/orbit geometry beyond Schur endpoints**: the base case gives
   `T <_deg Y` with equal dimension vectors; for non-Schur `Y` the
   needed strictness must come from finer orbit data (e.g. minimality of
   `Y` in the degeneration order among violations, or Bongartz's
   cancellation results for degenerations) rather than `End`-counts.
2. **The tau-fan confinement plus the AR formula applied at
   `Z = tau^- N_0`** (the stable witness of `2026-07-16-133129`): the
   nonzero stable map is a positivity seed the ledger does not see.
3. **Relative-structure finiteness** (claims 55-65/62): relative global
   dimension of the `add E`-structure under unimodularity — an input
   about RESOLUTION LENGTH, not defect signs.

The directed case's proof (codex, via Schur-ness) is exactly an instance
of source 1.  The correct continuation is to develop source 1 for
non-Schur endpoints (rep-finite degeneration theory is fully understood
— Zwara — so the classification of minimal degenerations onto an
indecomposable with decomposable partner is available technology), with
source 2 as the fallback.

## Proposed ledger changes

- Supersede the ledger-infeasibility plan; record the identities as
  proved bookkeeping and the positivity-forcing input (sources 1-3) as
  the actual knitting gap.
