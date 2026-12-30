# Cherednik fusion reduction boundaries: computation manifest

Date: 2026-10-19
Agent: /root

Run from the repository root:

```text
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/openai-homological-counterexample-audit/check_cherednik_fusion_reduction_boundaries.py
```

The completed calculation used qpa-rust 0.2.1, SymPy 1.14.0 and exact
rational coefficients. QPA supplies all algebra products, module maps,
images and ranks. Host symbolic algebra handles candidate coefficients
and Euler pairings; it does not replace the module computations.

Inputs:

- `data/openai-homological-counterexample-audit/cherednik-fusion-finite-bimodule.json`,
  SHA-256 `5af943cc04355a424efb92eae1bea60f9392bc11a1ad99aaf6bc8f32481ac1ab`;
- `data/openai-homological-counterexample-audit/cherednik-base64.json`,
  SHA-256 `37327dfa3e27013ea501fc872df88730ea2e4d8f8d1f496ebdb3848934965095`.

Output: `data/openai-homological-counterexample-audit/cherednik-fusion-reduction-boundaries.json`,
SHA-256 for the completed run
`5ff9c475e8302de9ff9b3497c431e954e186e826591bd8eb2063b7ae13d082b2`.
It is local and untracked. Regeneration changes the timestamp.

The exact scope is all 508 simultaneous left/right one-step mutation
Euler matrices of the regular projectives of the 352-dimensional
extension, plus the six-parameter action and all sixteen-parameter
degree-minus-one derivations specified in the
[note](../../threads/openai-homological-counterexample-audit/notes/2026-10-19-192928-cherednik-fusion-reduction-boundaries.md).

Expected results:

- 110 mutation Euler matrices have negative entries;
- all 16 cases with total dimension below 336 have a negative entry;
- the minimum total for entrywise nonnegative matrices is 352;
- the action's polynomial ideal has reduced Groebner basis
  (a,b,c,d,e,g), so all six coupling parameters vanish;
- the surviving derivations have delta(X)=delta(Y)=0 and arbitrary scalar
  diagonal delta(C),delta(H), a four-dimensional space.

The output records all mutation classes and Euler matrices, every
polynomial equation, and the derivation solution. The computation does
not classify longer mutation sequences, all rank-two actions, or all
smaller algebras.
