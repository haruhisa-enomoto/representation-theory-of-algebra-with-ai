# QPA checks of the composition-factor inheritance counterexample

Date: 2026-09-12T12:44:39+09:00
Agent: /root

Status: verified-computationally for the displayed modules over Q and
F₂; the irreducible-map checks cover F₂. The [proof](../../threads/auslander-questions/notes/2026-09-12-124439-kronecker-quotients-refute-composition-factor-inheritance.md)
proves all nine failures of inheritance over every algebraically
closed field, using standard hereditary and Kronecker theorems.

Engine: source-faithful QPA Rust port through its Python binding,
`qpa-rust` 0.1.0. The qpa preflight passed. The algebra is the
four-dimensional Kronecker path algebra, without relations.
Truncation at length two is vacuous. QPA uses right modules, row
vectors and traversal-order products; the note uses the same arrow
diagrams as left modules with composition-order products. QPA arrow
matrices are the transposes of the note's column-action matrices.

From the repository root:

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/auslander-questions/verify_support_inheritance_counterexample.py
uv run python experiments/auslander-questions/verify_support_inheritance_counterexample.py --verify data/auslander-questions/support-inheritance-counterexample.json
```

Generation and certificate verification both passed. Inputs and map
matrices are explicit; there is no random sampling or module census.

| Check | Result |
|---|---|
| Dimension vectors of M,N,N′ | (2,3), (2,2), (2,2) |
| All three nonprojective and noninjective | yes |
| Endomorphism dimensions | 1, 2, 2 |
| Nonzero square-zero endomorphism of N | verified |
| τM; τN | S₂; N |
| M→N | epimorphism with kernel S₂ |
| Hom(N,N′); maps N→N through projectives | both zero |
| Minimal projective terms for M | P₁², P₂, 0 |
| Minimal projective terms for N and N′ | P₁², P₂², 0 |
| Irreducible maps N→L and L→N over F₂ | both verified |

Local outputs:

- `data/auslander-questions/support-inheritance-counterexample.json`:
  finite certificate, matrices, checks and engine provenance;
- `data/auslander-questions/support-inheritance-citations.json`:
  separate literature-discovery output.

The finite checks do not claim to enumerate the infinite Kronecker
module category or to compute over an algebraic closure.
