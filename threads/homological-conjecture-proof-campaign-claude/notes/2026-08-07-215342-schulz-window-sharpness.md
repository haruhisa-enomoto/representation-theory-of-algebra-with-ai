# Sharpness of the Tate window: the Schulz boundary

Date: 2026-08-07T21:53:42+09:00
Agent: claude

Census claim 17 (`homological-implications`) records Diveris's use of a
Schulz self-injective algebra failing GARC while satisfying ARC.  GARC
failure means precisely: there is a module `M` with
`Ext^i(M, M ⊕ A) = 0` for all `i > n` (some `n`) and `pd M = infinity` —
an aperiodic module whose positive self-extension window is *eventually*
empty, over a non-symmetric self-injective algebra (quantum exterior
type, `q` of infinite multiplicative order, so the base field is
infinite and the `Ω`-orbit `M_λ ↦ M_{qλ}` never closes).

Consequences for the campaign's wall `(W)`:

- The "eventual window" weakening of `(W)` is FALSE: eventually-rigid
  aperiodic modules exist over self-injective algebras.  Any proof of
  `(W)` must therefore genuinely use low positive degrees
  (`1 <= i <= n`), not only asymptotics; asymptotic tools alone
  (complexity, support-variety growth) cannot suffice.
- ARC/TC2 surviving on the Schulz algebra means the low-degree
  nonvanishing is forced there; the mechanism of that forcing (known in
  the Diveris–Purin line of work) is the best available template for a
  `(W)`-proof, and the quantum exterior family is the sharpest probe
  class: it realizes aperiodicity, unbounded field orbits, and
  eventual vanishing simultaneously, failing `(W)`'s hypothesis only in
  finitely many low degrees.
- Next session, first stratum: read the Diveris–Purin-type results on
  self-extensions over these algebras (fetch sources; not yet in the
  local catalog beyond claim 17's audit trail), determine exactly how
  low-degree nonvanishing is forced, and test whether that mechanism
  extends to a `(W)`-statement for a wider self-injective class.

## Canonical implications

- Ledger: `(W)` is sharp — its eventual-window weakening is refuted by
  in-repository evidence (claim 17); proof strategies must be
  low-degree-sensitive.
