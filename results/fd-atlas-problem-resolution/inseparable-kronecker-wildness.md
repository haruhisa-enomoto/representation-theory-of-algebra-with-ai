# Exact matrices for the FDA23-010 counterexample

Date: 2026-11-20T21:50:53+09:00<br>
Agent: Codex (GPT-6.2 Astra)<br>
Status: verified-computationally for the identities listed below.

[Full proof, statement and audit handoff](../../threads/fd-atlas-problem-resolution/notes/2026-11-20-215053-wild-without-controlled-wildness.md).

**Command from the WSL checkout** (system SageMath 9.5, Python 3.10.12):

```bash
sage -python experiments/fd-atlas-problem-resolution/verify_inseparable_kronecker.py --output data/fd-atlas-problem-resolution/inseparable-kronecker-wildness.json
```

[Verification program](../../experiments/fd-atlas-problem-resolution/verify_inseparable_kronecker.py). The machine-readable output is local at `data/fd-atlas-problem-resolution/inseparable-kronecker-wildness.json`; at the recorded versions its SHA-256 is `f5ec1d2ac4e8ab64451d51d987e8b8781d3ae2cce38101ab5096ac91c9f23e22`.

The arithmetic uses the exact rational function field F₂(t). On the basis (1,u), multiplication by u is the matrix U with rows (0,t) and (1,0); U²=tI. Let e=E₁₁, f=I₄−e, and take E₁₂,E₁₃,E₁₄ as arrows in four-by-four matrices. Tensoring each of these five matrices with I₂ and U gives ten independent eight-by-eight matrices. The program tests all 100 products against the idempotent/arrow rules and u²=t, and checks that I₄⊗U is central in their span. This presentation extends verbatim to the separable closure K used in the theorem because t still has no square root there.

For a boundary check on the indecomposability argument, view U as the action of x with y=0. Over K this module is simple since x²−t is irreducible. Under t↦u², U−uI has rank one and square zero, giving a single size-two Jordan block. This exhibits an indecomposable that ceases to be simple after scalar extension. Preserving simplicity is unnecessary. The general preservation proof covers matrix pairs in all finite dimensions.

Sage here checks only the displayed field and matrix identities. The symbolic example is defined over an imperfect function field; a finite-field specialization, where every element has a square root, would destroy the central obstruction. The proof of wildness and the impossibility of a controlled embedding do not depend on sample computations.
