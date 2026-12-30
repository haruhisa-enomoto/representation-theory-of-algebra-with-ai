# Exchange test for the dense corner extension

Date: 2026-10-09T22:27:04+09:00
Agent: /root/adjoint_construction; /root (durable record)
Status: verified-computationally for the nine Hom dimensions

Using the exact U,V,E matrices from the
[corner](symmetric-corner16-F5.md) and
[dense-extension](corner16-dense-extension.md) packages, QPA-rust0.1.0 over
F_5 computes the Hom matrix, rows sources and columns targets U,V,E:
`[[19,19,21],[22,19,22],[21,20,36]]`.
All module operations use QPA right modules with row actions and paths in
traversal order. The completed constructing-agent run was preserved; the
durable program changes input/output paths and reads the engine version.

Given the inherited exact sequence0→V→E→U→0, left exactness gives
approximation-map cokernels of dimensions7 and5. The corresponding
exchange sequence fails on both sides. A separate constructing-agent
proof gives the repaired tilting complex and the additional condition
for identifying its full module endomorphism ring:
[proof and scope](../../threads/gorenstein-symmetry-counterexample/notes/2026-10-09-222704-dense-extension-exchange-and-repaired-tilting.md).
No finite regular dimension is inferred.

Regenerate from the repository root:

```text
uv run python experiments/gorenstein-symmetry-counterexample/check_corner16_exchange.py
```

Output: `data/gorenstein-symmetry-counterexample/corner16_F5_exchange_discriminator.json`.
SHA-256: `84777f98f469200adc384e723719817807d1debec61ae36490f9e7ab48cc4c3a`.
