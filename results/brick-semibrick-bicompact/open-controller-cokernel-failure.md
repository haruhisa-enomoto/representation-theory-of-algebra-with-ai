# Rigid open controllers do not make the cokernel tests sufficient

Date: 2026-11-11T10:09:30+09:00
Agent: OpenAI Codex

The deterministic fixed-witness verifier uses qpa-rust 0.2.1 and Python 3.12.11
over Q, F2 and F5, with right modules and row actions. A is the path algebra
on arrows a1,a2:0->1, b:0->3, c:2->1 and d:2->3, with no relations.
The four controller matrices are specified in the verifier; there is no search
or random seed.

Generate the local certificate from the repository root:

```text
uv run python experiments/brick-semibrick-bicompact/verify_open_controller_cokernel_failure.py --write
```

Without `--write`, the program compares exact recomputation to the saved
certificate. The successful run checks:

- The identity Hom matrix, the full Ext matrix, self-rigidity and cross-Ext vanishing.
- Joint faithfulness and a dimension-vector determinant of absolute value one.
- Dimensions (A,E,E/A)=(9,21,12), with E=Mat_3(k) times Mat_2(k)^3.
- The cokernel vectors (4,4,3,1) and (1,7,1,3), their stated decompositions,
  both torsion-membership tests and both regular-module memberships.
- The tensor dimension dim(E tensor_A E)=21 and C tensor_A C=0.
- Two distinct orthogonal brick witnesses of dimension four.
- Tor_1(E,E) dimension 48 and Tor_1(C,C) dimension 60.

Local untracked certificate:
`data/brick-semibrick-bicompact/open-controller-cokernel-failure.json`.

The [proof note](../../threads/brick-semibrick-bicompact/notes/2026-11-11-100930-open-orbits-do-not-repair-the-cokernel-converse.md)
establishes the all-field scope, open orbits over algebraically closed fields,
minimum witness dimension four, infinite witness family and two-sided derived
spanning. The computation does not establish an unrestricted witness bound.
This refutes an intermediate converse, not Asai's conjecture.
