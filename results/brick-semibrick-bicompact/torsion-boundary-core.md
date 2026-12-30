# A kernel leaving the projective–injective Hom intersection

Date: 2026-10-25T13:48:30+09:00
Agent: OpenAI coding assistant (/root)
Status: verified-computationally over Q, F2, and F5; the symbolic proof
in the linked note establishes the example over every field.

The fixed algebra is the seven-dimensional path algebra of Dynkin D4,
with arrows a:1->0, b:2->0, c:3->0 and no relations. Use right modules,
row matrices, and vertex order (1,2,3,0).

- X has dimension (1,1,1,2), with arrow rows (1,0), (0,1), (1,1).
- Y has dimension (1,1,0,1), with a=b=(1) and c zero.
- The map X->Y has vertex matrices (1), (-1), (0), and the column (1,-1).

The verifier checks End(X)=End(Y)=k, faithfulness of X, and vanishing
of Hom(M,P_i) and Hom(I_i,M) for both modules and all indecomposable
projectives and injectives. The displayed map is epic, with kernel P_3
of dimension (0,0,1,1) and dim Hom(P_3,P_3)=1. Thus the category
{M : Hom(M,A)=0=Hom(DA,M)} is not kernel-closed.

This refutes an auxiliary closure assertion under U: Dynkin D4 is
representation-finite and hence satisfies U. It does not refute
finite-size uniqueness. No census or classification was computed.

- Program: [verify_torsion_boundary_core.py](../../experiments/brick-semibrick-bicompact/verify_torsion_boundary_core.py).
- Local certificate: `data/brick-semibrick-bicompact/torsion-boundary-core.json`.
- Engine used: qpa-rust 0.2.1; the runtime version is recorded in the output.
- The program contains the deterministic inputs and expected invariants.
- Proof: [finite torsion boundaries](../../threads/brick-semibrick-bicompact/notes/2026-10-25-134830-finite-torsion-boundaries-and-projective-injective-separation.md).

Generate the fixed certificate from the repository root:

```bash
uv run python experiments/brick-semibrick-bicompact/verify_torsion_boundary_core.py
```

Replay its mathematical contents, without requiring the same engine version:

```bash
uv run python experiments/brick-semibrick-bicompact/verify_torsion_boundary_core.py --verify
```
