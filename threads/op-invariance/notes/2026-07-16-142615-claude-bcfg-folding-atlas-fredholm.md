Date: 2026-07-16T14:26:15+09:00
Agent: claude
Type: experiment+theory
Campaign: universal-op-algebraically-closed
Strand: hom-matrix-pivot

# BCFG folding, the feasibility atlas, and Fredholm kills

Machine arbiter for note `2026-07-16-140739`: permanent experiment
`experiments/op-invariance/folded_cartan_mobius_verification.py`
(exact arithmetic; self-checks hard-abort; all passed).

## 1. Moebius fold RESOLVED — my hand bookkeeping error withdrawn

The fold is well-defined and perfectly uniform (constancy of row-orbit
sums verified mechanically on every case).  What I failed to anticipate
by hand: folding by a tree automorphism produces the VALUED Cartan
matrices of Lie-theoretic folding:

    A_{2m-1}/flip -> B_m-type   (A3: [[2,-2],[-1,2]], det 2)
    D_n/swap      -> C-type     (det 2)
    E6/flip       -> F4         (det 1)

Untwisted folds all equal Cartan(Delta) exactly (self-check).  So the
orbit-level integrality obstruction in twisted sectors is mod-2 (B/C)
and VOID for E6/flip (F4 is unimodular).

## 2. Resonance criterion verified exactly

det K(quotient) = 0 iff h | n*m_j for some exponent m_j — exact match
on every untwisted case run (A2-A4, D4-D5, E6-E8; n up to 4-6).
Twisted quotients are generically resonant (nearly all dets 0; lone
exception D5/swap n=2, det 8).

## 3. Feasibility atlas — the Poisson layer does NOT kill D/E (negative)

For nonsingular quotients, U = 0 candidates are the columns of K^{-1}
(integral + nonneg + delta(y) >= 1 required).  Findings:

- Tube controls: ZERO integral columns everywhere (mechanical
  reconfirmation of the tube exclusion theorem).
- n = 1 quotients have K = Cartan(Delta), so survivors are the integral
  columns of the INVERSE CARTAN = fundamental-coweight columns: D4's
  survivor is the highest root (1,2,1,1) at the trivalent node; E7 has
  4 survivors; E8 all 8 (unimodular Cartan).
- E8 is maximally stubborn: ALL columns survive at n = 1, 2, 3; 24/32
  at n = 4.  D4: only n = 1 survives (n = 3, 5 die by
  integrality/positivity; n even is resonant).
- Small-u search (support <= 2, entries <= 3 — truncated): feasible
  (y, u) pairs are ABUNDANT in E-sectors (E8 n=2: 84; n=3: 186).
- I checked by hand that the D4 n=1 survivor also PASSES the odd
  middle-mass parity of note 135125 (middle mass 3 at the center, 2 at
  leaves).  So Poisson + parity together are insufficient for D/E.

## 4. Fredholm kills (singular quotients)

Solvability of K delta = e_y - u needs the source orthogonal to
ker K^T.  At U = 0:

- E6/flip: ZERO passing sources at every n tested (1, 2, 3) — the
  F4-folded Moebius sector of E6 is dead at U = 0 outright.
- Resonant untwisted with dim ker >= 2 die completely: A2 n=3, A3 n=4,
  A4 n=5, D4 n=6 — no passing source at all.
- A-Moebius: only isolated sources pass (mostly on/near the fold line),
  e.g. A3/flip n=1: single passing source.

## 5. The binding constraint is now REALIZABILITY

The surviving sectors (D4 n=1, E6/E7/E8 small n, isolated Moebius
sources) are synthetic translation quivers; whether they occur as
stable components of actual representation-finite standard algebras is
CLASSIFIED (Riedtmann; Asashiba's types (Delta, f, t) for the
self-injective case).  If the classification's translation lengths
exclude small n for D/E tree classes (as the frequency-times-(h-1)
shape suggests), the survivors above are unrealizable and gate A's
periodic corner closes for self-injective standard algebras.  NEXT
UNIT: pin the exact admissible (Delta, n, phi) list from the
references, rerun the atlas on realizable cases only; separately the
hammock-support and E-side (H_EE unimodularity, complementarity in an
actual module category) layers remain available for whatever survives.

## Proposed ledger changes

- Record the BCFG folding law (proved mechanically + Lie folding), the
  resonance verification, the atlas abundance (negative: Poisson+parity
  insufficient for D/E), and the Fredholm kills (E6/flip dead at U=0);
  realizability cross-cut promoted to the sweep's active front.
