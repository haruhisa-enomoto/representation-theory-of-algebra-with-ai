# Ordinary module tensor obstruction over F_5

Date: 2026-09-10T10:40:08+09:00
Agent: /root
Status: verified-computationally for the single presentation over F_5

The [mathematical note](../../threads/homological-implications/notes/2026-09-10-104008-an-ordinary-module-tensor-obstruction.md)
specifies the algebras, modules and stable-adjunction criterion. The exact
scope is one pair of algebras of dimensions 3 and 10, their tensor
product of dimension 30, and the displayed right modules over F_5.

Run from the repository root:

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/homological-implications/verify_tensor_module_delooping_obstruction.py
```

The engine is qpa-rust 0.1.0, accessed through `import qpa`; field and
path conventions are recorded in the note and program. The generated
certificate is local and ignored by Git:

`data/homological-implications/tensor-module-delooping-obstruction/certificate.json`.

Check a saved certificate with:

```bash
uv run python experiments/homological-implications/verify_tensor_module_delooping_obstruction.py --verify data/homological-implications/tensor-module-delooping-obstruction/certificate.json
```

The verifier reconstructs this single presentation and its canonical
stable-adjoint candidates; it performs no search. It checks the positive
second-syzygy summand condition for Omega_B N and the negative condition
for K=Omega_C(U tensor N). For the latter, End(K) has dimension 9,
Hom(K,H) dimension 146, and Hom(H,K) dimension 172, where
H=Omega^2 Sigma^2 K direct_sum P(K). Every one of the 25,112 basis-map
products has zero source-vertex matrix; the identity does not. This is
the explicit obstruction to a stable second-syzygy retract. The saved
certificate records the intermediate dimension vectors and these exact
invariants, and verification compares them with a fresh QPA calculation.

The initial scratch call to QPA's `is_nth_syzygy(2)` was stopped after
about eighteen minutes when its resident memory approached 19 GB. It
returned no answer for the tensor module and contributes no evidence.
The completed verifier instead uses `transpose`, `nth_syzygy`, exact Hom
bases and composition to apply the stable-adjunction criterion. This is
a different mathematical construction through the same QPA engine, not
an independent software implementation.

The calculation refutes the proposed ordinary module tensor inequality.
It does not settle the derived-delooping level of the tensor algebra:
the proved alternatives remain 1 and 2, with opposite Findim equal to 1.
