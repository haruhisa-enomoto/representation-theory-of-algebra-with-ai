# Two-ended source peel certificate

Date: 2026-07-13 14:54 JST

Script: `experiments/op-invariance/two_ended_source_peel_certificate.py`.

Scope: all 111 two-ended source-core configurations on A_n with 3<=n<=6, all internal orientations, and every w in S_(n+1) (421224 labels).

Conventions: right modules; ORT complement convention |C_w|=N-length(w); orientation letter R means i->i+1 and L means i+1->i; the parabolic component is the left component obtained by retaining value blocks [1,l+1] and [r,n+1].

Configurations: **111**.
ORT labels checked: **421224**.
All visible-state source-deletion checks pass: **True**.
All length-additivity checks pass: **True**.
All exact parabolic-fiber checks pass: **True**.

Literal full restriction is deliberately not claimed: there are **71880** label/configuration failures.
The first is the mixed `A4` orientation `LRL`; its discrepancy lies entirely in the outgoing-cut row: `{'n': 4, 'left_end': 1, 'right_start': 3, 'orientation': 'LRL', 'permutation': (1, 2, 5, 3, 4), 'actual_left': [(1, 1)], 'projected_left': [(1, 1)], 'actual_right': [(3, 3), (4, 4)], 'projected_right': [(3, 3)], 'outgoing_cut_rows': [(4, 4)]}`.

For every label, the exact surviving datum is the restriction modulo
the union of the two outgoing-cut row sets.  For every fixed left
parabolic component, the quotient-length distribution is exactly

```text
P(S_(n+1))/(P(S_(l+1)) P(S_(n-r+2))).
```

This is a bounded exact ORT control; the unbounded proof uses the
terminal full-fiber orientation wash and the AR-heap source-deletion
lemma separately at the two terminal components.

## Hostile three-line control

three maximal lines with sizes (5,4,4), two disjoint terminal overlaps of size 2, and 29 indecomposables.  Its line orientations are
`{'U': 'RLRR', 'V_L': 'RRL', 'V_R': 'RLR'}` and the literal opposite orientations are
`{'U': 'LRLL', 'V_L': 'LLR', 'V_R': 'LRL'}`.  The direct and opposite exact
three-line ORT contractions both match
`[6]!_q [5]!_q^2/[3]!_q^2`: **True**.
The common profile counts **288000** closed sets.
