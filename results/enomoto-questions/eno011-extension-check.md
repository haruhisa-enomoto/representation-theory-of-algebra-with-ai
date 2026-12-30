Date: 2026-09-14T08:35:27+09:00
Agent: /root
Status: verified-computationally in the exact finite scope below

# Exact verification of the ENO-011 mesh-weight criterion

All 4,240 tested supports agree with actual QPA extensions. Every accepted
support has exact rational weights satisfying the nonprojective mesh
inequalities, zero on that support and positive elsewhere. Every rejected
support has a QPA extension with endpoints inside and a middle summand
outside. No assumption that indecomposable endpoint tests suffice in general
is used: the positive cases have universal weight certificates, and the
negative cases have explicit witnesses.

| Algebra and coefficient field | Indecomposables | All supports | Closed supports | Extension classes between ordered indecomposables, including split |
|---|---:|---:|---:|---:|
| GF(5)[t]/(t⁴) | 4 | 16 | 3 | 72 |
| GF(5)(1→2←3) | 6 | 64 | 35 | 56 |
| GF(5) two-cycle, all length-three paths zero | 6 | 64 | 29 | 68 |
| GF(2) inward D₄, arrows 1→2,3→2,4→2 | 12 | 4,096 | 361 | 173 |
| Total | | 4,240 | 428 | 369 |

All 3,812 rejected supports have a witness. The 137 nonzero extension
classes are stored with their QPA Ext-basis coordinates and full middle
term multiplicity vectors; zero extension classes are split automatically.
All supports, including the empty and full supports, were considered.

## Command and provenance

Run from the repository root:

```bash
uv run python experiments/enomoto-questions/eno011_extension_check.py --graphs data/enomoto-questions/eno018-approximation-check.json --out data/enomoto-questions/eno011-extension-check.json
```

Engine: qpa-rust 0.1.0 through its Python bindings. The `qpa` preflight
passed its GF(5) smoke computation. Exact linear solver: z3-solver 5.0.0.0,
quantifier-free linear rational arithmetic. Returned numerical certificates
are checked using exact Python fractions. No new dependency was added.

QPA uses right modules, row action and traversal-order paths/map
composition. All four examples have split residue division rings. The
AR graphs come from the preserved
[ENO-018 computation](eno018-approximation-check.md), whose manifest gives
their regeneration command. The present run independently exhausts AR
knitting again and matches every AR middle and translation against the
input graph, so the correspondence does not rely on dimension vectors alone.

QPA computes Ext¹(X,Y) as maps ΩX→Y modulo maps extending across a
projective cover. Every combination of the Ext basis over the specified
finite field is enumerated. The nonzero classes are realized as the
cokernel of (inclusion,−representative):ΩX→P⊕Y, using QPA's direct sums,
maps, cokernels and decompositions. The injection and resulting dimensions
are checked. Python only orchestrates these operations and the graph tests.

The completed JSON has `complete: true`, four cases and the table's exact
counts. Its run timestamp is 2026-09-14T08:31:02.453172+09:00. Earlier
development runs stopped on two binding-use errors (integer scalar conversion
and zero-module decomposition); both were corrected before this complete
run. Operational failures write incomplete output and raise immediately.

## Artifacts and scope

- Program: [eno011_extension_check.py](../../experiments/enomoto-questions/eno011_extension_check.py).
- Graph algorithm: [finite_ar_reconstruction.py](../../lib/finite_ar_reconstruction.py),
  `FiniteARGraph.extension_closure_test`.
- Exact local output: `data/enomoto-questions/eno011-extension-check.json`.
- Reused graph input: `data/enomoto-questions/eno018-approximation-check.json`.
- [Proof and literature audit](../../threads/enomoto-questions/notes/2026-09-14-083527-eno011-extension-closure-mesh-weights.md).

The data files are ignored local outputs. The program, source manifests and
counts above permit regeneration without their presence in a clone.
The computation has only the four stated finite-field scopes; the linked
proof establishes the full representation-finite Artin theorem.

Six relevant unit tests passed:

```bash
uv run pytest -q tests/test_finite_ar_reconstruction.py tests/test_finite_ar_extension_closure.py
```

They include the existing approximation tests, unequal B₂ valuations,
cyclic and semisimple boundaries, and an A₃ support whose obstruction
requires two meshes. The targeted Ruff checks also passed.
