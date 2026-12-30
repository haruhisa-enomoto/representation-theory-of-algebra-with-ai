# Seven-object finite τ-category weak-kernel check

Date: 2026-09-14T09:43:41+09:00
Agent: /root
Status: verified-computationally over GF(2), one explicitly specified mesh category

The [mathematical note](../../threads/enomoto-questions/notes/2026-09-14-094341-finite-tau-minimal-weak-kernels-stable-socle.md)
gives the category, its three τ meshes and a field-independent path proof.
The category algebra has dimension 20. QPA works with right projectives over
its opposite algebra, so the projective at i represents C(−,U_i).
Products and map composition use QPA's traversal order.

Engine: QPA Rust port through Python bindings, qpa-rust 0.1.0.
The session's qpa preflight passed. The graph arithmetic uses the existing
finite AR reconstruction library. No alternate module engine was implemented.

From the repository root:

```text
uv run python experiments/enomoto-questions/finite_tau_weak_kernel_check.py --out data/enomoto-questions/finite-tau-weak-kernel-check.json
uv run python experiments/enomoto-questions/finite_tau_weak_kernel_check.py --verify data/enomoto-questions/finite-tau-weak-kernel-check.json
```

Both commands passed. The verifier reconstructs this fixed algebra and checks
all certificate entries; it does not repeat a search. The certificate is local
and ignored by Git. The checked generator and verifier are the same program.

For the minimal right add U₁-approximation of U₂:

- source: U₁;
- minimal weak kernel: U₀;
- uncorrected translated-socle candidate: 2U₀;
- ambient representable socle: S_U₁⊕S_U₃;
- image/trace socle: S_U₁;
- quotient socle: S_U₃².

All seven representable dimension vectors agree with the τ-quiver ladders.
This example refutes omitting the stable-socle correction, not reconstruction
from the τ-quiver itself. General reconstruction remains open.
