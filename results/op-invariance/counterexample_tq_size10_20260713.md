# Invalid size-10 translation-quiver counterexample candidates

- Date: 2026-07-13
- Thread: op-invariance
- Candidate data: `data/op-invariance/counterexample_tq_size10_20260713.json`
- Verifier: `experiments/op-invariance/verify_counterexample_tq.py`
- Command: `bash tools/uv-run python experiments/op-invariance/verify_counterexample_tq.py`
- Status: **REFUTED CANDIDATES; NOT OP COUNTEREXAMPLES**

The first candidate fails the valued translation-quiver condition at
`x=4`, `tau(x)=2`, `y=6`: the reverse valuation is `0` while the translated
forward valuation is `1`. The verifier exits nonzero at this check. The second
candidate comes from the same buggy generator and is not promoted independently.

The generator error and corrected 602-case sweep are recorded in
`threads/op-invariance/notes/2026-07-13-1025-antigravity-mesh-positivity-fixed-sweep.md`.
The JSON is retained only as a regression certificate for the invalid-candidate
failure mode.
