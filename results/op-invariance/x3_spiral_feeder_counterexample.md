# Counterexample to candidate Lemma X'''

Date: `2026-07-12T23:46:37+09:00`

Command: `bash tools/uv-run python experiments/op-invariance/x3_spiral_feeder_counterexample.py`

The algebra is representation-finite by the no-band string certificate (20 indecomposables).

The complete QPA mesh record is identical over `GF(2)` and `GF(3)`; the no-band string description is field-independent.

With QPA's one-based module indices, module `P=3` is strict projective and feeds `w=13`. The descent predecessor is `tau^-1(w)=9`, while `tau^2(w)=9 != P`. Thus the asserted spiral-feeding exclusion is false on a genuine finite-type AR quiver.

The periodic tau-cycle containing `w` is `[9, 13, 16]`.

This does not refute corank four or OP in this algebra:

- `B4_Q = B4_S = 2`;
- `K4_Q = K4_S = 23`;
- the common corank-four coefficient is `45`;
- `R_Q(A)=R_S(A)=R_Q(A^op)` with profile `[1, 4, 11, 25, 48, 80, 119, 160, 195, 218, 224, 212, 185, 149, 110, 74, 45, 24, 11, 4, 1]`.

The failed proof step was the attempted exclusion of an external strict-wall feeder into a periodic descent spiral. Here the descent correction occurs once on each side, so aggregate balance survives even though the claimed local classification does not.
