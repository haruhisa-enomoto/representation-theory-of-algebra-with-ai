# Parabolic gate and two-walk certificate

Date: 2026-07-13 12:36 JST

Script: `experiments/op-invariance/parabolic_gate_twowalk_certificate.py`.

Scope: all 15 oriented overlaps on 1<=e<=4 vertices, 0<=k<=2, 1<=m<=2 (90 exact contractions).

Conventions: right modules; ORT complement convention |C_w|=D-length(w); R^k is the equioriented entering arm, L^m the equioriented leaving arm; exterior support means the exact set of kept roots meeting the leaving arm.

All exact parabolic-gate checks pass: **True**.
All outgoing-cut source-deletion checks pass: **True**.
All exact graded profile checks pass: **True**.

For each direct ORT label `w`, the checker standardizes its
terminal `e+1` values to the left-parabolic component `u`.
It then compares the literal sets of allowable leaving-arm
exterior root subsets over `C_w|overlap` and `C_u`; equality
is stronger than equality of their fiber polynomials.

The independently contracted profile is checked against

```text
[e+k+1]!_q [e+m+1]!_q / [e+1]!_q.
```

This is a bounded exact Weyl-group certificate, not the proof
of the unbounded parabolic gate lemma.
