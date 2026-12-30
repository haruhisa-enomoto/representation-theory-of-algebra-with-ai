# Heredity structure of the fixed image repair

Date: 2026-10-24
Constructing agent: /root/graded_realization; promoted verification: /root.
Status: verified-computationally over GF(2) for the stated presentations and
finite computations. The structural deductions are proved/agent and have
not been independently audited or owner-checked.

The fifteen-object graded corner has a complete split heredity chain. In
the right-opposite convention D15=B15^op, successive quotient dimensions are
48,20,5,1,0 and heredity-ideal dimensions are 28,15,4,1. The first ideal in
the singular D14 has dimension 13, while its multiplication source has
dimension 28. The repair removes that fifteen-dimensional defect.

The [proof note](../../threads/cartan-determinant-proof/notes/2026-10-24-045442-image-repair-restores-a-heredity-chain.md)
also supplies a filtered-heredity criterion, the exact weighted
degenerations from ADR(R) and ADR(gr R), and a radical-degree-two invariant
distinguishing D15 from ADR(gr R). These deductions have the field scope
and provenance stated there; they do not establish a universal repair rule.

## Inputs and conventions

- Field: GF(2), exact arithmetic.
- Products are in path traversal order. QPA right modules are used, and
  the certified corner inputs are D14=B14^op and D15=B15^op.
- D14 and D15 are built from their explicit supported presentations in
  the existing [singular-corner](singular-corner.md) and
  [full repair](h15-repair.md) records. This verifier does not reconstruct
  the original endomorphism algebra or independently recheck those proofs.
- The source is R=GF(2)<x,y>/(x^2,y^3,yx-xy^2). QPA constructs gr R,
  ADR(R), ADR(gr R), and gr_rad ADR(gr R) using its supported operations.
- Each heredity test computes T/TeT, verifies eTe=k, and checks
  dim TeT=(dim Te)(dim eT), the exact criterion proved in the note.
- The nonisomorphism discriminator checks that the unique specified
  two-arrow product vanishes in D15 but is nonzero in radical degree two
  of ADR(gr R). The dimensions of the indecomposable projective modules
  are distinct, fixing the vertex correspondence.

## Reproduction

From the repository root:

```bash
uv run python tools/research_preflight.py --profile qpa
timeout --signal=TERM --kill-after=5s 180s uv run python \
  experiments/cartan-determinant-proof/verify_repair_heredity.py \
  --output-dir .research-scratch/cartan-determinant-proof/repair-heredity \
  --certificate data/cartan-determinant-proof/repair-heredity/certificate-GF2.json
```

The [verifier](../../experiments/cartan-determinant-proof/verify_repair_heredity.py)
uses qpa-rust 0.2.1 through `import qpa`, Python 3.12, and a 1536 MiB
address-space guard. It imports no experiment and uses no alternate algebra
or module engine. The preflight passed. The promoted run completed in
0.131314 seconds with peak RSS 41,152 KiB; all expected dimensions and
product assertions passed.

The local certificate is
`data/cartan-determinant-proof/repair-heredity/certificate-GF2.json`,
11,430 bytes, SHA-256
`0a682fa0edcbfca98ed847aabfda2de335ab6dd46b3bb5f690968be6e74119c4`.
It contains the exact presentations, all quotient Cartan matrices, the
heredity dimension tests, the quadratic comparison, and the weights and
arrow correspondence for the theoretical initial-form argument. Runtime
metadata varies on regeneration. Data stays local and untracked.
