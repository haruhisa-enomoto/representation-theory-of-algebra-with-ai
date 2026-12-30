# Finite Cherednik fusion bimodule: computation manifest

Date: 2026-10-19
Agent: /root

The computation constructs an ordinary 288-dimensional bimodule J over a
64-dimensional algebra Gamma over Q. Both its left and right projective
dimensions are at most one. The square-zero extension has dimension 352.
It checks the positive-family Tor lowering at m=0,1,2,3, including explicit
module isomorphisms. It does not prove an all-m formula or a counterexample
below dimension 336.

Run from the repository root:

```text
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/openai-homological-counterexample-audit/check_cherednik_fusion_finite_bimodule.py
```

The completed run used qpa-rust 0.2.1 with exact rational coefficients.
The host code assembles presentations and dualizes coordinate matrices;
QPA performs the quotient, module, kernel, cokernel, Hom, Ext and
isomorphism calculations. All products use QPA traversal order. The base
arrows increase level, and the tested modules are right modules.

Input: `data/openai-homological-counterexample-audit/cherednik-base64.json`,
SHA-256 `37327dfa3e27013ea501fc872df88730ea2e4d8f8d1f496ebdb3848934965095`.
Its two-parity quadratic-dual presentation is the input used here; the new
action and derivation are explicit matrices in the checker.

Output: `data/openai-homological-counterexample-audit/cherednik-fusion-finite-bimodule.json`,
SHA-256 for this run
`5af943cc04355a424efb92eae1bea60f9392bc11a1ad99aaf6bc8f32481ac1ab`.
The timestamp changes on regeneration. The output is local and untracked.
It stores the base presentation, all eight right-module rows, their
projective-presentation injections, all 24 left-arrow maps, the four input
modules, Tor modules, isomorphisms, and the 64 Ext² vanishing checks.

Expected invariants:

- dim Gamma=64, dim J=288, extension dimension 352;
- row dimensions of J: 42,42,66,66,30,30,6,6;
- all eight presentation maps injective and all descended left relations zero;
- all Ext²(S,D(J e_v)) zero, for eight simples and eight vertices;
- pd_Gamma N_m=3 for m=0,1,2,3;
- both first Tor groups vanish at m=0 and are isomorphic to N_(m-1) for
  m=1,2,3; all checked higher Tor groups vanish.

The [construction note](../../threads/openai-homological-counterexample-audit/notes/2026-10-19-191051-ordinary-cherednik-fusion-bimodule.md)
gives the formulas, the meaning of the finite checks, and the remaining
size and all-m requirements.
