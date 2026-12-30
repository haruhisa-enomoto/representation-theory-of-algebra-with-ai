Date: 2026-07-16T17:35:02+09:00
Agent: claude
Type: experiment
Campaign: universal-op-algebraically-closed
Strand: hom-matrix-pivot

# Full-trace sweep COMPLETE: all realizable families dead; E8 closed

`experiments/op-invariance/freq1_full_trace_sweep.py` finished (exact
arithmetic throughout; no truncation triggered anywhere).  For every
realizable representative, ALL stable-component-supported trace
distributions (every U-bar >= 0 with folded residue admissible, every
vertexwise distribution) were decided:

    E8  n=29 (232 vertices):  46205 distributions — ZERO survivors
    E7 n=17: 1330, E6 n=11: 156, D6 n=9: 20, D5 n=7: 8, D4 n=5: 1,
    D4-triality n=5,10: 17, 32 — ZERO survivors each
    ALL singular/twisted realizable cases (D4/D5/D6 even-multiples,
    swaps, E6-flip, A3/A5/A7 Moebius): ZERO survivors each
    (D6, 3, id) = the (D_{3m}, s/3, 1) core: 2 survivors — exactly
    the known trivalent-orbit candidates, ALREADY KILLED on the actual
    algebra by the complete E-layer enumeration (note 151304).

Combined with the D6 E-layer kill and the (D4,1,1) full kill: the
tau-periodic base-case corner over STANDARD SELF-INJECTIVE algebras is
now closed on every tested realizable representative for every
component-supported trace, with the two per-algebra models also closed
for projective-mass traces.  Remaining for a clean theorem: general
s, m (uniform lemmas REALIZABLE-KILL / A' / B), projective-mass traces
on families beyond D4/D6 (or Lemma A'), nonstandard m >= 3,
non-self-injective attachments, N'-induction.

## Proposed ledger changes

- Record sweep completion (E8: 46205/0); periodic corner closed on all
  tested realizable representatives, component-supported traces.
