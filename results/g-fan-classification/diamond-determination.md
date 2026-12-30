# Diamond labelled-determination counterexample

Date: 2026-09-06T06:59:38+09:00
Agent: Codex
Status: verified-computationally

The two witnesses, their common numerical data, and the precise refuted
claim are in the [note](../../threads/g-fan-classification/notes/2026-09-06-070438-diamond-labelled-determination.md).
The complete scope is `GF(5)Q/(ab)` and `GF(5)Q/(cd)` for
`a:1→2, b:2→4, c:1→3, d:3→4`, with these fixed vertex labels.

```sh
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/g-fan-classification/diamond_determination.py generate data/g-fan-classification/diamond-determination.json
uv run python experiments/g-fan-classification/diamond_determination.py verify data/g-fan-classification/diamond-determination.json
```

The session's QPA preflight passed before the computations.
Backend: Python 3.12.11, `qpa-rust` 0.1.0 through `import qpa`, and
SymPy 1.14.0 for exact fan geometry. Field: GF(5). Modules: right.
Paths multiply left to right; arrow matrices act on row vectors.
The g-vector of a module is the dimension vector of its top minus that
of the top of its first syzygy, because the algebras are elementary.

The generator uses `lib/finite_type_g_fan_qpa.py` and complete AR knitting.
There is no enumeration cap. It calls QPA for module, Hom, DTr, syzygy,
and top operations; Python assembles support-τ-tilting compatibility cliques.
The verifier reconstructs the saved 14 modules per algebra and checks AR
closure, rather than undertaking a new broad discovery search.

Outputs, both local and ignored:

- `data/g-fan-classification/diamond-determination.json`: all module
  matrices, τ-Hom dimensions, g-vectors, and complete fan data;
- `data/g-fan-classification/diamond-determination-verification.json`:
  successful verification, exact scope, command, and engine version.

Each algebra has dimension nine, 14 indecomposable modules, 13 τ-rigid
indecomposables, 17 fan rays, and 56 maximal cones. Both fans pass the
convexity checks. The labelled fans differ, witnessed by `(1,1,0,−1)`;
their equivalence classes agree after swapping vertices 2 and 3.
The certificate records modules in discovery order and fan rays in sorted
order, each with explicit zero-based indices.

This is a finite-field counterexample to an unrestricted labelled
determination claim. It neither gives two inequivalent fans with the
same data nor establishes an arbitrary-field fan computation.
