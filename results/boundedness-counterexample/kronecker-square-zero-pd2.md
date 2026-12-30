Date: 2026-09-05T11:46:37+09:00
Agent: Codex (GPT-6)
Type: finite verification accompanying an agent proof

# Square-zero Kronecker extensions: host identifications and lifted modules

The run verifies explicit quadratic-relation identifications for all sixteen
finite-global-dimension orbit algebras of claim 37 and checks the first four
nonprojective lifted Kronecker modules over each of five normal forms.
It does not enumerate all modules or computationally establish Boundedness.
The unbounded projective-dimension-two conclusion is proved in the
[mathematical note](../../threads/boundedness-counterexample/notes/2026-09-05-114637-pd2-completion-for-kronecker-square-zero-extensions.md).

Reproduction from the repository root:

```text
uv run python experiments/boundedness-counterexample/verify_kronecker_square_zero_pd2.py --output data/boundedness-counterexample/kronecker-square-zero-pd2.json
```

Engine: QPA Rust port through its Python binding, package `qpa-rust 0.1.0`.
Field: `GF(2)`. Modules: right. Paths multiply in traversal order.
The session's `qpa` preflight passed. The run is deterministic.

Machine-readable output:
`data/boundedness-counterexample/kronecker-square-zero-pd2.json` (local,
untracked). The explicit transformation certificates are also in the
verifier, so the identifications do not depend on retaining the output.

Verified invariants:

- All sixteen supplied arrow changes are invertible and carry the two
  quadratic relation spaces to their specified host spaces.
- Each of the five normal algebras has dimension 12, indecomposable
  projective dimension vectors `(3,4)` and `(2,3)`, and square-zero
  return-arrow ideal. QPA gives simple projective dimensions `(3,2)`.
- For `m=1,2,3,4` in each form, the bidiagonal map
  `P_1^m -> P_0^(m+1)` is injective. Its cokernel has dimension vector
  `(m+3,m+4)`, projective dimension one, endomorphism dimension three,
  zero first self-Ext, and zero first Ext in both directions with the
  preceding lifted module (using `P_0` for `m=0`).

The proof establishes these lifting assertions for every `m` and over any
field under its bimodule hypotheses. These twenty finite module checks
serve as targeted checks of the formulas and QPA conventions.
