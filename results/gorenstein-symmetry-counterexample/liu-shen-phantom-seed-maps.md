# Exact projective seed maps for the finite phantom model

Date: 2026-10-10T00:34:59+09:00
Agent: /root/regular_ext_construction; package assembled by /root
Status: verified-computationally for the finite seed scope below.
The assembly and generation theorem is proved/agent, not independently
audited or owner-checked.

## Result and scope

Over Q, the program constructs the minimal projective resolutions of
the Liu–Shen exceptional modules E,F,G over the ordinary25-dimensional
algebra, exports their actual differentials and augmentations, and
exports the Nakayama images of their two resolution differentials.
The projective terms, in resolution degrees0,1,2, have dimensions:

| Module | P0 | P1 | P2 |
|---|---:|---:|---:|
| E |54|60|12|
| F |18|18|3|
| G |18|12|1|

The run checked the expected dimension vectors, zero projective terms
in degree3, and zero products of adjacent differentials before and after
Nakayama. The two accessed middle Nakayama terms have identical serialized
module matrices. It also exported the three indecomposable projectives
and injectives. These are seed-map computations, not a computation of the
expanded phantom generator or its endomorphism dg algebra.

The [finite projective construction](../../threads/gorenstein-symmetry-counterexample/notes/2026-10-10-003459-finite-projective-model-of-the-whole-phantom.md)
assembles these inputs by three actual evaluation cones. Its total
dimension137798 and generation of the whole phantom are theoretical
conclusions using the inherited Ext tables. The expanded object and
endomorphism algebra have not been materialized.

## Input and conventions

Source: Liu–Shen, *Phantom categories on 3-vertex directed DG quivers*,
[arXiv:2609.27191v1](https://arxiv.org/abs/2609.27191v1), local source
`references/items/arxiv/2609.27191v1/source/draft5.tex`, lines167–298.
The standalone program embeds the seven relations and three modules.
It uses qpa-rust0.1.0 through Python `qpa`, after the successful QPA
preflight. Matrices use right rows over the opposite of the paper-left
algebra; transposition gives the paper-left column convention.

Each sparse matrix stores its row and column dimensions and entries
`[row,column,numerator,denominator]`, with zero-based indices. All
coefficients are rational. The sorted relation/module input hash is
`7eb94ccf1bd1df1d5693d42726778ba82b334066c1cb9f36acb7c2a7e91a7a9a`.

## Output and replay

Local output: `data/gorenstein-symmetry-counterexample/liu_shen_phantom_seed_maps.json`,
34943 bytes, SHA256
`e2e43aee364a8d280c3449cb3c1cedb4ea9ae2a6f05e54294ed3e908e21838d0`.
It is ignored by Git. Recreate it from the repository root with

```bash
uv run python experiments/gorenstein-symmetry-counterexample/check_liu_shen_phantom_seed_maps.py
```

Use `--output PATH` to save elsewhere. Discovery completed before
promotion. Promotion changed the output default, checked syntax and
validated the saved data schema, dimensions and input/output hashes;
it did not repeat the module computations. No independent mathematical
audit is claimed, and no regular injective dimension is certified here.
