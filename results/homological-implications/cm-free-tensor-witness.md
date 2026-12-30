# Exact check of the CM-free tensor witness

Date: 2026-09-11T01:24:53+09:00
Agent: /root
Status: verified-computationally over Q and F_2

The algebra A has basis e,f,a,b, identity e+f, products ea=ae=a,
eb=bf=b, and radical square zero. Set Lambda=A tensor A^op.
The symbolic proof and the exact prior Kvamme source match are in
[the proof note](../../threads/homological-implications/notes/2026-09-11-012453-cm-free-tensor-counterexample-and-prior-source.md).
This computation is not a new conjecture resolution.

The verifier uses Rust QPA through Python, package `qpa-rust` version 0.1.0.
The session's `qpa` preflight passed. It constructs A^op tensor A with QPA's
tensor-product algorithm and uses right modules, thereby encoding left
Lambda-modules. Paths multiply in traversal order. Vertices are ordered
(1,1), (1,2), (2,1), (2,2), with 1 the loop vertex.

The factors have dimension four and their tensor product dimension sixteen.
On the projective at (1,1), the two maps are left multiplication by x+y
and x-y, where x and y are the loops from the first and second factors.
The verifier constructs their algebra duals using QPA's projective-star
operation; it does not substitute vector-space duality.

For each coefficient field, the check gives:

| Invariant | Value |
| --- | --- |
| Projective term | (4,2,0,0) |
| Both original kernels and images | (2,1,0,0) |
| Dual projective term | (4,0,2,0) |
| Both dual kernels and images | (2,0,1,0) |
| Cokernel top | (1,0,0,0) |
| Cokernel projective | false |
| Ext^1 of the loop simple into the regular module, right A and right A^op | 2,1 |

Both compositions vanish in each of the original and dual complexes.
Together with the displayed dimensions this verifies exactness of a full
period, which repeats. The independent symbolic proof establishes the
construction over every field. No assertion about all modules is inferred
from this finite computation.

Generate the local certificate from the repository root:

```bash
uv run python experiments/homological-implications/verify_cm_free_tensor_witness.py --output data/homological-implications/cm-free-tensor-witness.json
```

Recheck the saved certificate:

```bash
uv run python experiments/homological-implications/verify_cm_free_tensor_witness.py --verify data/homological-implications/cm-free-tensor-witness.json
```

The data file is local and ignored by Git. The program contains the full
presentation, maps and expected invariants needed to regenerate it.
