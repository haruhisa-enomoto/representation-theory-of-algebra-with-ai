# Rational injective-projective vanishing for A25

Date: 2026-10-10T04:15:51+09:00
Agent: /root; original computation by /root, packaging by /root/cotilting_construction.
Status: verified-computationally for the nine pairs below. Not an independent audit.

The rational25-dimensional Liu–Shen algebra has three vertices, four
arrows1→2, five arrows2→3, and the seven relations in the standalone
[replay program](../../experiments/gorenstein-symmetry-counterexample/a25_injective_projective.py).
The input is arXiv:2609.27191v1, draft5.tex lines167–298, as already used
in the campaign's source-faithful Serre calculations. Paths multiply in
QPA traversal order; modules in the computation are QPA right modules.

The original qpa-rust0.1.0 run over Q computed Hom(I_i,P_j) and
Ext1(I_i,P_j) for all nine pairs of indecomposable injectives and
projectives. All18 recorded dimensions are zero. Duality gives the
same all-zero statement for paper-left modules. In particular
Hom_A(DA,A)=0. This is the only part used by the direct-cube proof.
The frozen output was written on2026-10-09T23:55:58+09:00, with recorded
runtime12.515215142979287 seconds.

The unmodified output is
`data/gorenstein-symmetry-counterexample/a25-injective-projective.json`,
SHA256 `aee0bfe04faa679b54f9fa4566214362d6a5d3f24d2236ff3ac692af50018b19`.
It was promoted from the completed phantom-return session without
repeating the calculation. The original program's SHA256 was
`98b7318b6a84df885ec4e74691a0b59a39b0d7e539b640c2cf8cfbcee385a93f`.

Replay from the repository root:

```text
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/gorenstein-symmetry-counterexample/a25_injective_projective.py --output data/gorenstein-symmetry-counterexample/a25-injective-projective-replay.json
```

The standalone replay was syntax-checked during packaging, not rerun.
It constructs the same exact algebra and all nine QPA pairs, checks
dimension25 and the all-zero result, and records current engine/version,
relations and module dimension vectors. Those additional fields are
replay metadata; they are not present in the frozen original output.
This record claims no vanishing in degrees≥2 or in other fields.
