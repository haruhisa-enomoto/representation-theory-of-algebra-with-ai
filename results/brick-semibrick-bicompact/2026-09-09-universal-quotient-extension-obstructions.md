# Universal quotient-extension obstruction checks

Date: 2026-09-09T14:10:35+09:00
Agent: codex
Status: verified-computationally

The [proof note](../../threads/brick-semibrick-bicompact/notes/2026-09-09-141035-both-universal-extension-tests-are-essential.md)
gives all-field arguments. This computation audits the displayed modules
and maps for n=2,3,4,5 over GF(2), GF(3), and GF(5), and the separate
six-dimensional tensor-product example over those three fields.

Command, from the repository root:

```bash
uv run python experiments/brick-semibrick-bicompact/verify_universal_quotient_extension_obstructions.py --output data/brick-semibrick-bicompact/2026-09-09-universal-quotient-extension-obstructions.json
```

Engine: QPA Rust Python binding, package `qpa-rust`, version `0.1.0`.
Modules are right modules; path products follow traversal order; integer
matrices act on row vectors. The program specifies every quiver, relation,
module and map and uses QPA for all algebra and module operations.

All checks passed. For the family of dimension n+2:

- B is a brick with Ext^1(B,B)=0 and Ext^1(B,I)=k.
- End(E_r) has dimension r; Ext^1(E_r,B)=0 for all 1<=r<=n.
- Ext^1(E_r,I) has dimension one exactly when r<n.
- E_r is tau-rigid exactly when r=n, and E_n is P_s.
- The displayed injections I -> E_(r+1) have cokernel E_r.
- Ext^2(B,I) has dimension one. The syzygy projection lifts through
  the self-extension of I exactly when n>=3, confirming the zero
  Yoneda product in those cases.

For the tensor-product example, Ext^1(B,B)=Ext^1(B,I)=k,
Hom(I,B)=Ext^1(I,B)=0, and its universal extension E satisfies
Ext^1(E,I)=0 but Ext^1(E,B)=k. Its endomorphism space has dimension two.

Local output:
`data/brick-semibrick-bicompact/2026-09-09-universal-quotient-extension-obstructions.json`.
This ignored JSON file records the package version, fields, scope and
per-module invariants. Regenerate it with the command above. No enumeration
of all modules or computational assertion over an algebraically closed
field is made.
