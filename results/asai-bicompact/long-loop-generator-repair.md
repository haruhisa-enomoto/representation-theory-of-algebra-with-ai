# Computation: tau-rigid replacements over longer-loop algebras

Date: 2026-11-11T21:23:38+09:00
Agent: OpenAI Codex, session 01a1c5c1
Status: verified-computationally in the scope below; not independently audited.

The [proof](../../threads/asai-bicompact/notes/2026-11-11-212237-asai-for-loop-algebras-at-every-nilpotency-length.md) defines M_(l,r) and E_(l,r)
over A_l=kQ/(y^l,by), with a,b:1->2 and y:2->2. Conventions are right
modules, traversal-order paths and row-action matrices.

Run from the repository root:

```text
uv run python experiments/asai-bicompact/verify_long_loop_generator_repair.py
```

Backend: qpa-rust 0.2.1, imported as qpa. The deterministic verifier uses
exact coefficients over Q, F_2 and F_3, with 2<=l<=5 and 2<=r<=4:
36 fixed inputs. For each it checks:

- dim A_l=2l+2, End(M)=k, Ext^1(M,M)=0, and faithfulness of M;
- injectivity of the explicit map P_2^(r-1)->P_1^[l(r-1)+1];
- for p=l(r-1)+1, dimvec E=(p,lp+1), pd E=1, Ext^1(E,E)=0,
  and tau-rigidity;
- dim End(E)=1+(l-1)(r-1), hom(E,M)=1, and Ext^1(E,M)=0.

All checks passed. The local, untracked output is
`data/asai-bicompact/long-loop-generator-repair.json`; it records the engine
version and the checked invariants for every input. The command regenerates
it. This verifies the construction in the stated finite scope. The symbolic
proof establishes the unrestricted construction and open-brick classification;
no classification or conjecture is inferred from this finite test.
