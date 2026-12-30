# Ext semisimplicity: finite-type boundary example

Date: 2026-09-07T12:20:15+09:00
Agent: codex

Status: verified-computationally over F_2. The all-field proof is in the
[mathematical note](../../threads/auslander-questions/notes/2026-09-07-122015-ext-semisimplicity-and-representation-type.md).

The algebra has a loop x at vertex 1, an arrow b:1→2, and relation x²=0.
It has dimension five. The QPA computation exhausts its Auslander–Reiten
queue and finds seven indecomposables. The pairs consisting of dimension
vector and endomorphism dimension are

```text
(0,1;1), (1,0;1), (1,1;1), (2,0;2),
(2,1;1), (2,1;2), (2,2;2).
```

For P=(k²,k²; x=J_2,b=1), the map (J_2,J_2) squares to zero and acts
nontrivially on soc P=(0,k²). QPA also verifies that τ^(-1)P is
C=(k²,0;x=J_2), that τC≅P, and dim Ext¹(C,S_2)=2. The note proves the
nonsemisimple Ext action directly from the projective cover.

Engine: Python binding of the source-faithful QPA Rust port, package
`qpa-rust` version 0.1.0. Field F_2; right modules, row vectors and path
products in traversal order. The session's qpa preflight passed. A
preliminary knitting attempt over Q stopped because the current module
decomposition routine requires a finite field; no rational census is
claimed. The subsequent exact F_2 census completed.

Generate and verify the certificate:

```text
uv run python -m experiments.auslander-questions.verify_ext_semisimplicity_counterexample
uv run python -m experiments.auslander-questions.verify_ext_semisimplicity_counterexample --verify data/auslander-questions/ext-semisimplicity/finite-type-counterexample.json
```

The [verification program](../../experiments/auslander-questions/verify_ext_semisimplicity_counterexample.py)
delegates all algebra/module operations to QPA and uses the shared knitting
orchestrator. The machine-readable output is
`data/auslander-questions/ext-semisimplicity/finite-type-counterexample.json`.
