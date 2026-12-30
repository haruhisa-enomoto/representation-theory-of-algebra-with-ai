# Exact projective complex for the mutated Liu–Shen object

Date: 2026-10-10T01:07:00+09:00
Agent: /root/adjoint_construction; package assembled by /root
Status: verified-computationally for the finite rational scope below.
The interpretation as a mutation and its minimality are proved/agent,
not independently audited or owner-checked.

## Result and scope

The QPA calculation constructs the actual complex
N_Y=Cone(N_F[−2]^7→N_G), using a complete Ext² basis and projective lifts
of its seven representatives. The cochain terms are

| Degree | Projectives | Dimension vector | Dimension |
|---|---|---|---:|
|−2|P_3^4|(0,0,4)|4|
|−1|P_2^18 ⊕ P_3^7|(0,18,97)|115|
|0|P_1^21 ⊕ P_2^28|(21,112,413)|546|
|1|P_1^28|(28,112,364)|504|

The total is1169. All adjacent differential composites are zero. The
four computed cohomology vectors, in that order, are0,0,(21,66,187),
(28,84,231). The actual cone triangle identifies the last two modules
as N_G and N_F^7; this identification is not inferred from dimension
vectors. The [construction note](../../threads/gorenstein-symmetry-counterexample/notes/2026-10-10-010700-exact-projective-model-of-the-mutated-object.md)
gives the maps, signs and mutation interpretation.

The certificate also includes both input resolutions, the264×187 Ext
boundary matrix, seven quotient representatives, and their seven checked
projective lifts. The calculation does not construct an endomorphism
algebra, ordinary cyclic transfer, regular injective resolution, or GSC
counterexample. The motivating three-projector word is excluded by a
separate all-power argument.

## Inputs and conventions

Field Q, qpa-rust0.1.0 through Python `qpa`, after the successful session
preflight. QPA right row modules represent the opposite of the paper-left
Liu–Shen algebra. Cochain degree is minus QPA homological degree. The
source is Liu–Shen, *Phantom categories on 3-vertex directed DG quivers*,
[arXiv:2609.27191v1](https://arxiv.org/abs/2609.27191v1).

The existing [higher-Serre certificate](liu-shen-higher-serre.md) supplies
`negative.F` and `negative.G` in the `higher_serre_modules.json` member
of `data/gorenstein-symmetry-counterexample/liu_shen_higher_serre.zip`.
That member's SHA256 is
`d011cf6373d12a095bb499984b95c6ef0d89ae886bb13170c589b6012ae2a9bf`.
The promoted builder reads the ZIP directly, or accepts its extracted
JSON with `--bundle`.

## Output and replay

Local output: `data/gorenstein-symmetry-counterexample/liu_shen_mutated_ny.json.gz`,
61601bytes, SHA256
`f8367ee284ff00caf4bd41999adfe144a564bb11d01e9d85e854f6f458a159b1`.
The expanded10198391-byte JSON has SHA256
`07fa4f655e58417ec0fbe33cc759f7f0d00049c91ce567dbbeeee4c916b8d046`.
Data is ignored by Git. Numerators and denominators are stored exactly.

Quick replay, completed successfully after promotion:

```bash
uv run python experiments/gorenstein-symmetry-counterexample/replay_liu_shen_mutated_ny.py
```

It reconstructs the algebra, term representations and maps, checks the
differential composites, and checks total dimension1169. Add `--homology`
to recompute all four homology groups. It accepts `--certificate PATH`.
The saved homology was computed in the completed builder run; promotion
did not repeat that larger calculation.

Reconstruct the complete certificate from the existing input bundle:

```bash
uv run python experiments/gorenstein-symmetry-counterexample/build_liu_shen_mutated_ny.py --ext --homology
```

The default replay directory is
`.research-scratch/gorenstein-symmetry-counterexample/changed-projectors-replay/`;
use `--output PATH` to change it. The builder writes JSON and deterministic
gzip. Elapsed times, resource measurements and input path are metadata,
so their bytes may differ on regeneration.

The complete construction took119.16seconds and417556KiB peak RSS. Both
programs use a3GiB address-space guard and180 CPU-second guard. A first
generic Ext call exceeded the guard; its failed output is not evidence.
The successful projective-generator method avoided that allocation.
Promotion checked syntax, the completed-stage marker and hashes, and
ran the quick exact-complex replay. No jobs remain running.
