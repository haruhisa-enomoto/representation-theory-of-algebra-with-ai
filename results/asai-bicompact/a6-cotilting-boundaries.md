# Computation: cotilting boundaries over A6

Date: 2026-11-11T20:41:17+09:00
Agent: OpenAI Codex, session 01a1c5c1
Status: verified-computationally in the scope below; not independently audited.

The [proof](../../threads/asai-bicompact/notes/2026-11-11-142254-rank-two-canonical-bricks-with-unbounded-presentation-defect.md#the-adjacent-cotilting-boundaries)
defines N_t and E_r over A=kQ/(y^2,by), with arrows a,b:1->2 and y:2->2.
The algebra has dimension six. Computation uses right modules,
traversal-order paths and row-action matrices.

Run from the repository root:

```text
uv run python experiments/asai-bicompact/verify_a6_cotilting_boundaries.py
```

Backend: qpa-rust 0.2.1, imported as qpa. The deterministic verifier uses
exact coefficients over Q, F_2 and F_3 and checks, in each field:

- For 0<=s,t<=4, hom(N_s,N_t)=t+1+max(t-s+1,0) and
  ext^1(N_s,N_t)=max(s-t-1,0).
- N_0,...,N_4 have injective dimension one.
- The dual of N_(t-1) direct-sum N_t is tau-rigid for 1<=t<=4.
- tau E_r is isomorphic to N_(r-2) for 2<=r<=6, using DTr to compute tau.

All checks passed. The local, untracked output is
`data/asai-bicompact/a6-cotilting-boundaries.json`; it contains the Hom
and Ext matrices, index ranges, injective dimensions and runtime engine
version. The command regenerates it. The all-index proof is separate;
this is not an enumeration of bricks or bicompact pairs over A6.
