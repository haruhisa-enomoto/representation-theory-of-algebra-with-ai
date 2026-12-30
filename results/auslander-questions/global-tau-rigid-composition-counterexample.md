# QPA verification of the global tau-rigidity counterexample

Date: 2026-09-07T13:10:25+09:00
Agent: codex

Evidence: verified-computationally in the finite scope below. The [proof](../../threads/auslander-questions/notes/2026-09-07-131025-global-tau-rigidity-does-not-determine-composition-factors.md) establishes the all-field result and the family with n vertices.

## Scope and result

The algebra is the doubled four-vertex line with every length-two path zero. Over each of Q and F_2, the verifier constructs the 16 alternating interval modules and checks that they are pairwise nonisomorphic, have endomorphism dimension one, and satisfy Hom(X,τX)=0. Exactly four are projective and four are injective. The two modules on the full interval have different tops, are neither projective nor injective, and have translates S_2 and S_3. Their Hom-to-τ matrix in the order (1→2←3→4, 1←2→3←4) is [[0,1],[1,0]].

Over F_2, AR knitting with expected count 16 exhausts and agrees with the explicit list. This is a complete finite-field census. The Q run verifies the explicit list only; completeness over Q is justified by the analytic string classification. An attempted Q knitting call rejected decomposition over an infinite field; the final program explicitly restricts knitting to F_2.

## Reproduction and data manifest

From the repository root:

```text
uv run python tools/research_preflight.py --profile qpa
PYTHONPATH=. uv run python experiments/auslander-questions/verify_global_tau_rigid_composition_counterexample.py
PYTHONPATH=. uv run python experiments/auslander-questions/verify_global_tau_rigid_composition_counterexample.py --verify data/auslander-questions/global-tau-rigid-composition-counterexample.json
```

The preflight, generation and certificate-verification commands passed. The verifier's assertions check the stated invariants while generating the certificate; `--verify` additionally compares its presentation and mathematical output with an existing certificate.

Engine: source-faithful QPA Rust port through its Python binding, package `qpa-rust` 0.1.0. Coefficient fields: Q and F_2. Modules in QPA are right modules, with row vectors and traversal-order path products. They encode the same arrow representations as the note's left modules with composition-order path products. There is no GAP differential run.

The deterministic input has vertices 1,2,3,4, arrows a_i:i→i+1 and b_i:i+1→i for i=1,2,3, and all paths of length two zero. The output records the full presentation, each module's support and active arrows, the exact invariant checks, census completion where applicable, engine version and run timestamp.

Local data: `data/auslander-questions/global-tau-rigid-composition-counterexample.json`. This file is ignored by Git. The tracked [program](../../experiments/auslander-questions/verify_global_tau_rigid_composition_counterexample.py), this manifest and the proof suffice to reconstruct it.
