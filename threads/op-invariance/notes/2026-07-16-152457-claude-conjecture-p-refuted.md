Date: 2026-07-16T15:24:57+09:00
Agent: claude
Type: refutation
Campaign: universal-op-algebraically-closed
Strand: hom-matrix-pivot

# Conjecture P is FALSE — the projective-trace block is E-layer only

Minutes after demoting Theorem P to a conjecture (note 160244), my own
D6 data refutes the conjecture outright.

## The witness

On the standard (D6, 1/3, 1) algebra (every configuration candidate,
note 151304 data): Y = the stable module at (i, 4), T = P a single
projective-injective.  The residue checks PASSED there, which by
definition means:

    [X, P] <= [X, Y] for ALL X   (delta = H(e_Y - e_P) >= 0),
    dvec P = dvec Y,
    Y indecomposable, nonprojective, Y not iso P.

These are exactly the hypotheses of Theorem/Conjecture P.  A valid
configuration exists, so the statement is FALSE.  There is no
Zwara-level (Hom-order + dimension-vector) obstruction to a
projective-injective in the fake trace.

## What survives

- The partial descent of note 160244 stands as a true lemma about the
  Zwara sequence (one can split P-copies off Z while j(Y) misses P;
  in a terminal configuration soc P <= j(Y)) — the D6 witness simply
  realizes the terminal configuration instead of contradicting it.
- The ACTUAL kill (complete enumeration at m=2) is the E-LAYER:
  every E containing P fails unimodularity or a gate — the End(P) >= 2
  diagonal is the mechanism.  New named target replacing Conjecture P:

  **LEMMA A' (E-layer projective block)**: if E contains a
  projective-injective P, delta|_E = 0, and the numerical trace of the
  violation through E has u_P >= 1, then E cannot pass all of
  {det H_EE = +-1, H_EE^{-1} H_{E,Ec} >= 0, Schur >= 0}.
  Status: verified exhaustively at (D6,1/3,1) m=2; open in general.

## Downstream (corrected again)

1. "Trace lives on the stable component over self-injective algebras"
   is DEAD as a general reduction.  The freq1_full_trace_sweep
   (running) remains the complete verdict for STABLE-supported traces;
   projective-supported traces require per-algebra E-layer kills (done
   at m=2) or Lemma A'.
2. D_{3m} general-m closure now needs: Lemma A' + Lemma B (mouth Schur
   block) — both E-layer statements, matching where the diagnostics
   always pointed.
3. Memory corrected.  Chain: 153021 (false theorem) -> 160244 (proof
   withdrawn) -> THIS (statement refuted).  The numerics caught the
   false theorem within the hour — the residue/E-layer separation in
   the D6 experiment is what exposed it.

## Proposed ledger changes

- Mark Theorem/Conjecture P REFUTED (witness above); record Lemma A'
  as the replacement target; corollary retractions as in 1-2.
