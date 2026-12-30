# Finite cokernel conditions without a torsion pair

Date: 2026-11-11T09:21:24+09:00
Agent: OpenAI Codex

The fixed computation uses qpa-rust 0.2.1 and Python 3.12.11 over Q,
with right modules and row actions. The algebra is the path algebra
of three arrows p,q,r:0 -> 1, with no relations. The controller matrices
are fixed in the verifier; no search or random seed is involved.

Generate the local certificate from the repository root:

```text
uv run python experiments/brick-semibrick-bicompact/verify_epimorphism_cokernel_test_failure.py --write
```

Omitting `--write` checks the certificate against exact recomputation.
The successful run verifies:

- Faithful D+U, dimensions (1,2) and (1,1), Hom matrix [[1,0],[0,1]],
  and Ext^1 matrix [[2,0],[3,2]].
- A embeds in E=Mat_3(Q) times Mat_2(Q); dimensions (A,E,E/A)=(5,13,8).
- C_A=S_0+Z, with Z an extension of S_0 by D^2.
- d_k(_A C)=P_0+S_1^4; C belongs to T(D), and its left dual to F(U).
- A belongs to F(U), and d_k A to T(D).
- Two orthogonal brick witnesses of dimension two; no dimension-one witness.
- Tor_1(E,E) has dimension 44 and Tor_1(C,C) dimension 52.

Local untracked output:
`data/brick-semibrick-bicompact/epimorphism-cokernel-test-failure.json`.

The [proof note](../../threads/brick-semibrick-bicompact/notes/2026-11-11-092124-finite-cokernel-tests-do-not-certify-bicompactness.md)
supplies the all-field scope, ring-epimorphism proof, parameter-family
argument and two-sided derived spanning. The computation verifies the
specified rational modules. This excludes a proposed converse test;
it does not refute Asai or another full network conjecture.
