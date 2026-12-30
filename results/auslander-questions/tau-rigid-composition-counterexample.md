# QPA verification of the AUS-043 counterexample

Date: 2026-09-07T11:13:56+09:00
Agent: codex

Status: verified-computationally over exactly Q and F_2. The accompanying mathematical note proves the result over every field.

The presentation is the seven-dimensional radical-square-zero algebra on vertices 1,2,3 with arrows a:1→2, b:2→1, c:1→3 and d:2→3. M and N have dimension vector (1,1,0), with sole nonzero arrow maps a=1 and b=1 respectively.

Engine: Python binding of the source-faithful QPA Rust port, package `qpa-rust` 0.1.0. The session's `qpa` preflight passed. QPA uses right modules, row-vector actions and traversal-order path products; these represent the same quiver representations as the proof's left modules with composition-order products. No engine revision is needed for compatibility.

Exact commands from the repository root:

```text
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/auslander-questions/verify_tau_rigid_composition_counterexample.py
uv run python experiments/auslander-questions/verify_tau_rigid_composition_counterexample.py --verify data/auslander-questions/tau-rigid-composition-counterexample.json
```

Both generation and certificate verification passed. The certificate is `data/auslander-questions/tau-rigid-composition-counterexample.json` (ignored local data); the tracked verifier deterministically regenerates all mathematical inputs and checks. Date and engine-version metadata need not match when verifying a certificate.

In each field the expected checked invariants are:

| Invariant | M | N |
|---|---|---|
| Dimension vector | (1,1,0) | (1,1,0) |
| Top | S_1 | S_2 |
| Radical | S_2 | S_1 |
| Endomorphism dimension | 1 | 1 |
| Projective dimension | 1 | 1 |
| First syzygy | P_3=S_3 | P_3=S_3 |
| Projective cover | P_1 | P_2 |
| Translate | (0,1,1), d=1 | (1,0,1), c=1 |

M and N are not isomorphic. The matrices `(dim Hom(X,τY))` and `(dim Ext¹(X,Y))`, indexed by M,N, are both the 2×2 zero matrix. The projective resolutions terminate after degree one. The translate checks compare isomorphism classes with explicit arrow representations, not just dimension vectors.

This is a direct verification of a specified witness, not a search or a census. It establishes no all-field conclusion by itself and does not check the larger arbitrary-r family. The explicit proof is [here](../../threads/auslander-questions/notes/2026-09-07-111356-nonprojective-tau-rigid-composition-counterexample.md).
