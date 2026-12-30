# Verification of the elliptic Hom-order counterexample

Date: 2026-09-13T17:03:56+09:00
Agent: /root
Status: verified-computationally in the scope below

The [proof](../../threads/fd-atlas-problem-resolution/notes/2026-09-13-170356-hom-order-without-virtual-degeneration.md)
refutes FDA23-066 over C. The computation checks its finite module
presentations over Q. The proof supplies the universal Hom inequality
and the obstruction to every stabilizer.

The [verifier](../../experiments/fd-atlas-problem-resolution/verify_elliptic_hom_obstruction.py)
uses Python 3.12.11 and the qpa-rust Python binding 0.1.0. Its coefficient
field is Q; modules are right modules, matrices act on row vectors,
and paths multiply in traversal order. Extension to C and passage to
the opposite algebra give the Atlas's left-module convention.
The session's QPA preflight passed before these computations.

Commands, from the repository root:

```sh
uv run python experiments/fd-atlas-problem-resolution/verify_elliptic_hom_obstruction.py --output data/fd-atlas-problem-resolution/elliptic-hom-obstruction/certificate.json
uv run python experiments/fd-atlas-problem-resolution/verify_elliptic_hom_obstruction.py --verify data/fd-atlas-problem-resolution/elliptic-hom-obstruction/certificate.json
```

Both completed. QPA computes algebra dimension 53, reconstructs all
14 injective projective presentation maps and their cokernels, and
obtains dimension vector (43,44,131,301,301,172,172), total 1164,
for both endpoints. Outgoing Hom inequalities hold for the seven
simple and seven indecomposable injective target modules; the latter
are equalities and recover all seven endpoint dimension coordinates.

The certificate
contains the algebra, reduced-path projective columns, endpoint
summands, dimensions, and all individual Hom checks. It is the only
data file produced for this construction. The separate proof uses
the same presentations and establishes the unrestricted assertions.
The finite tests alone would not certify those assertions.
