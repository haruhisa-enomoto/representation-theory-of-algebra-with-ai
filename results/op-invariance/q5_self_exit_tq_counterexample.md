# q5 self-exit balance fails for finite translation quivers

Date: 2026-07-13T19:43:57+09:00

Command:

```bash
bash tools/uv-run python experiments/op-invariance/q5_self_exit_tq_counterexample.py
```

The six-vertex quiver has

```text
tau(y0)=y2, tau(y1)=y3, tau(y2)=y4, tau(y3)=y5,
O: y1->y0, y2->y1, y3->y2, y4->y3, y5->y4,
foreign orbit: y1->y3, y5->y1, y3->y5.
```

It has no loops or multiple arrows and satisfies
`mult(z->x)=mult(tau(x)->z)` at every nonprojective `x`.
The chain `O` has word `[y0,y1,y2,y3,y4,y5]`, so `L=5` and its
parity rails are disjoint.  The proposed rail formula predicts one exit.

At the Q wall `(y4,y3,y2)`, the natural diagonal satellite edge is
`y2->y1`, but the foreign arrow `y1->y3` places `y1` in the excluded
incoming set of the middle vertex.  Thus `M5_Q(O,O)=0`.  At the reversed
wall the natural edge survives, so `M5_S(O,O)=1`.

The three mesh rows at targets `y1,y2,y3` sum to the coordinate functional
`ell(y3)`.  Hence every mesh-additive vector has `ell(y3)=0`; this valid
translation quiver is not AR-realizable with positive composition lengths.

The same verifier checks all 23 eligible chain orbits in the
16 fixed AR meshes and both eligible orbits in the packet-counterexample AR
mesh.  All 25 match the proposed rail
formula.  This is a control, not a proof in AR scope.

The corrected genuine-TQ orbit-class hunt is acyclic by construction, while
this witness uses the oriented triangle `y3->y2->y1->y3`; its existing
aggregate data therefore do not test this obstruction.

**Verdict:** the parity-rail theorem is refuted in the stated pure finite
translation-quiver scope.  AR-scope self-exit equality remains open.
