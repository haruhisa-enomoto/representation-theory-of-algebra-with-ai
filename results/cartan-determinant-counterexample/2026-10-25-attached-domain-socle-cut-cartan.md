# Exact Cartan arithmetic for the attached-domain socle cut

Date: 2026-10-25T01:33:12+09:00
Agent: /root
Status: verified-computationally for the displayed symbolic matrix assembly
and its specified five-object instance over Q. The actual modules, Hom
spaces and basicness are proved/agent, not independently audited or
owner-checked.

The [strict quotient construction](../../threads/cartan-determinant-counterexample/notes/2026-10-25-013222-one-coefficient-socle-cut-creates-exactly-one-new-path-carrier-map.md)
uses the coefficient module S/k phi, with phi sending c to z=fy and d
to zero. It removes exactly one coefficient-socle vector from the ordinary
cover and creates exactly one new map from the path carrier Z. This is a
specified module operation, not a dimension or parameter search.

The [full Hom calculation](../../threads/cartan-determinant-counterexample/notes/2026-10-25-013222-the-socle-cut-evaluator-is-indecomposable-and-has-a-nonunit-cartan-determinant.md)
proves that the new evaluator is split indecomposable and provides all
entries of the basic source-row Hom matrix, in order P0,P1,P2,Z,E.
The retained annihilator summands are included in that calculation.
The exact integer computation gives:

- five simples and Cartan rank5;
- algebra dimension22920440;
- Cartan determinant−636699;
- old-projective Schur block [[0,1],[3−2d,0]], with d=318351.

The determinant is a negative nonunit, so finite global dimension is
excluded. The new map breaks the preceding singular row relation but
does not give a CDC counterexample. The program verifies the identities
symbolically in d,s and then substitutes d=318351,s=297. Those symbolic
identities concern the displayed matrix; no broader family of actual
modules is certified by the scalar computation.

Regenerate from the repository root:

```text
uv run python experiments/cartan-determinant-counterexample/attached_domain_socle_cut_cartan.py
```

The [program](../../experiments/cartan-determinant-counterexample/attached_domain_socle_cut_cartan.py)
embeds all scalar inputs and writes
`data/cartan-determinant-counterexample/2026-10-25-attached-domain-socle-cut-cartan.json`. No ignored input file is required. No algebra/module operation
or projective-resolution computation is performed.

Backend: Python 3.12.11, SymPy 1.14.0, exact integer arithmetic.
Program SHA256: `6d1a75902938cb4b735efd3c1599989d435fc6b70b6ae17a25b4ceb77cc677f4`.
Output SHA256: `76e77a7c05e67760cfea47bb5f9b13d49481c298d51049e580d32c183c91ad20`.
