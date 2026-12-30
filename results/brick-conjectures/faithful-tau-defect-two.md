# A faithful finite-type brick with total τ-defect two

Date: 2026-10-04T18:14:05+09:00
Agent: /root/brick_nogap_search (construction and computation); Codex /root (integration and replay)
Status: verified-computationally over F₅; the linked finite-type certificate
and scalar-extension argument give the example over its algebraic closure

[Mathematical statement, matrices and scope](../../threads/brick-conjectures/notes/2026-10-04-181405-faithful-brick-with-total-tau-defect-two.md).
The witness is a faithful rigid brick of dimension vector (3,2,1,1) over
a nine-dimensional representation-finite algebra. It has
dim Hom(M,τM)=0 and dim Hom(τ⁻M,M)=2. Thus their sum need not be at most
one. Its strict local socle inequality still gives a smaller brick.

## Inputs and exact checks

The [verifier](../../experiments/brick-conjectures/verify_faithful_tau_defect_two.py)
uses qpa-rust 0.1.0 over F₅, right modules, row-action matrices, and
traversal-order paths. It checks the module relations, End dimension one,
zero annihilator, zero self-Ext¹, both τ-Hom dimensions and all recorded
Hom/Ext vectors. It also checks isomorphism with module 20 of the existing
complete split 57-module certificate for the same algebra.

The old certificate is an explicit proof input. Its
[previous verifier and manifest](loop-branch-faithful-brick.md) establish
AR closure and scalar-extension scope. The new verifier checks its hash,
presentation, module count and residue data; it does not rerun that census.
No new representation-finiteness inference is drawn from bounded search.

- New witness: `data/brick-conjectures/faithful-tau-defect-two.certificate.json`.
  SHA-256 `da87489c6966e10915ca9c7ea8dbb3fae97cf680ae7ecbceb61e708e84f3ae61`.
- New replay: `data/brick-conjectures/faithful-tau-defect-two.replay.json`.
- Existing proof input: `data/brick-conjectures/loop-branch-faithful-brick.certificate.json`.
  SHA-256 `2515bfc7ae6ca7bf89aa8b719337ede3d1f9d0de3662ec4f40608ddf8e76cc71`.

## Reproduction

From the repository root, with the existing finite-type proof input present:

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/brick-conjectures/verify_faithful_tau_defect_two.py --generate data/brick-conjectures/faithful-tau-defect-two.certificate.json
uv run python experiments/brick-conjectures/verify_faithful_tau_defect_two.py --verify data/brick-conjectures/faithful-tau-defect-two.certificate.json --output data/brick-conjectures/faithful-tau-defect-two.replay.json
```

The inputs are fixed and deterministic, with no random seed. Final replay
passed in approximately 0.005 seconds. This is certificate replay, not an
independent mathematical audit. No other-characteristic statement or
counterexample to brick no-gap is asserted.
