# Finite layered τ-quiver weak-kernel reconstruction

Date: 2026-09-14T10:19:46+09:00
Agent: /root
Status: verified-computationally over GF(2), three explicitly specified categories

The [proof](../../threads/enomoto-questions/notes/2026-09-14-101946-finite-tau-weak-kernels-via-layered-meshes.md)
reconstructs minimal approximation weak kernels in finite split τ-categories
by a finite layered mesh cover. This computation compares that algorithm
with direct calculations in three specified mesh categories.

Engine: QPA Rust port through its Python bindings, qpa-rust 0.1.0.
Field: GF(2). Modules: right modules over the opposite category algebra;
right projectives represent C(−,U). Path products use QPA's traversal order.
The qpa preflight passed. Both comparison routes use the same QPA engine;
their distinction is direct construction versus layered construction and
folding, not independence of the algebra engine.

From the repository root:

```text
uv run python experiments/enomoto-questions/finite_tau_layered_kernel_check.py --out data/enomoto-questions/finite-tau-layered-kernel-check.json
uv run python experiments/enomoto-questions/finite_tau_layered_kernel_check.py --verify data/enomoto-questions/finite-tau-layered-kernel-check.json
uv run pytest -q tests/test_finite_tau_mesh_qpa.py
```

The certificate stores each quiver, its intrinsic translation, all mesh
relations, and source/weak-kernel/uncorrected-socle multiplicities for every
support and target. Its precise finite scope is:

| Category | Objects | Algebra dimension | l, with J^(l+1)=0 | Cover objects | Support/target pairs | Nonzero approximations with correction |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| A₂ window, d=1 | 6 | 11 | 1 | 24 | 384 | 0 |
| Seven-object acyclic example | 7 | 20 | 3 | 70 | 896 | 10 |
| Cyclic D₄ mesh quotient | 7 | 37 | 4 | 91 | 896 | 6 |

All 2,176 comparisons passed. The source multiplicities also agree with
the previously established graph formula. The A₂ window is the directed
six-vertex line with all two-arrow paths zero; every answer is additionally
checked against its elementary path calculation. Cover representable
dimensions are checked against τ-ladders in every model.

For the cyclic example the categorical arrows are

```text
0→1, 0→2, 1→3, 2→3, 3→4, 3→5, 3→6, 4→0, 5→0, 6→0;
τ(0)=3, τ(1)=4, τ(2)=5, τ(3)=0, τ(4)=1, τ(5)=2; τ(6) is undefined.
```

All six defined translations impose their usual
sum-of-paired-paths mesh relation. This is the quotient obtained by removing
one leaf from the two-period repetition mesh of D₄. It has oriented cycles,
and the six nonzero corrections test more than the simple-socle case.

The six unit tests additionally cover retained add M kernel summands,
identity/zero approximations, parallel-arrow mesh pairings, an acyclic
quiver without a length function, a cyclic radical-square-zero example,
and semisimple components. The earlier seven-object correction is checked
over GF(3) as well. The full census itself has only the stated GF(2) scope.

The data file is local and ignored by Git. No computational check of a
nonstandard realization is claimed; the proof's finite functor and
minimality argument establish that part of the theorem.
