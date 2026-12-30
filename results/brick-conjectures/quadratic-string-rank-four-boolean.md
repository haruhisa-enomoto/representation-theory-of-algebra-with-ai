# Rank-four quadratic string Boolean certificates

Date: 2026-09-11T14:25:04+09:00
Agent: /root
Status: verified-computationally over F5; all-field transfer proved/agent

Every representation-finite quadratic string algebra with four simples has
a symmetric Boolean decomposition of its wide lattice. The complete family
has 2,971 presentations up to vertex permutation and opposite. The original
[gentle package](gentle-rank-four-boolean.md) covers 268 of them; this package
covers the remaining 2,703. Loops and oriented two-cycles are included.
The [proof](../../threads/brick-conjectures/notes/2026-09-11-142329-quadratic-string-wide-lattices-and-field-transfer.md)
explains the finite-family scope and field transfer. This is a proper class
of algebras and does not resolve Enomoto's general conjecture.

The new certificate has 2,703 full Boolean blocks, 31,600 diamonds and
15,215 middle-rank singletons. All certificates passed solver-free checking.
The verifier also checks all input modules with QPA for the defining
relations, indecomposability and pairwise nonisomorphism, compares their count
with the exact string automaton, and recomputes all Hom spaces. Thus it does
not merely trust the saved AR catalog or the Boolean search solver.

## Commands

Run from the repository root:

```sh
uv run python tools/research_preflight.py --profile qpa
PYTHONPATH=. uv run python experiments/brick-conjectures/quadratic_string_boolean.py --generate
PYTHONPATH=. uv run python experiments/brick-conjectures/quadratic_string_boolean.py
uv run python -m pytest tests/test_finite_boolean_decomposition.py -q
```

Generation reuses and verifies already completed certificate rows, then
continues any missing rows. Verification performs no Boolean search. A failure
to extend the prescribed full block would stop the generator and would not
by itself refute the general conjecture.

Inputs are the four `rank-four-quadratic-string-*-gf5.json` files and the
`rank-four-finite-gentle-gf5.json` file under `data/g-fan-classification/`.
Their exact generation commands and exhaustive family boundary are in the
[original input manifest](../g-fan-classification/rank-four-finite-quadratic-string.md).

Local ignored outputs produced in this session:

- `data/brick-conjectures/quadratic-string-rank-four-boolean.certificate.json`
- `data/brick-conjectures/quadratic-string-rank-four-boolean.verification.json`

Software: Python 3.12.11; QPA Rust Python package `qpa-rust` 0.1.0; exact F5;
right modules; traversal-order path products; zero-based vertex paths for
monomial relations. The search uses Z3 5.0.0; the verifier does not invoke it.
The successful complete verification took 93.6 seconds. Three targeted tests
of the shared poset search/check boundary passed.

The first verification finished the mathematical checks but failed while
writing metadata because the installed distribution is named `qpa-rust`,
not `qpa`. The corrected program reads that version before starting work;
the subsequent complete verification succeeded. The initial direct pytest
entry point did not include the repository on its import path; the displayed
`python -m pytest` command passed.

The constructive search was first run as
`PYTHONPATH=. uv run python .research-scratch/brick-conjectures/boolean/quadratic_string.py`.
Its completed block rows were copied into the durable certificate and
verified by the maintained command above. No broad search was repeated merely
to reproduce the same witnesses. To regenerate without these local outputs,
use the displayed generation command after generating its input catalogs.
