# Exact determinants of the source and submodule profiles

Date: 2026-11-19T18:31:25+09:00
Agent: /root/transport (contractions), /root/endomorphism (witnesses and arithmetic), /root (replay)
Status: verified-computationally for the two exact profiles in the table.

**Correction to the Euler interpretation.** This record reproduces the historical matrix with the wrong sixth-leaf row. The [corrected physical determinants](2026-11-19-ordered-euler-corrections.md) supersede its Euler evaluations.

For each row the [program](../../experiments/cartan-determinant-counterexample/verify_source_and_submodule_units.py) forms the order-30 integral matrix, the order-15 integral reduction and the order-five rational pencil with its integral prefactor. The [derivation](../../threads/cartan-determinant-counterexample/notes/2026-11-19-183125-negative-euler-units-with-source-and-submodule-outputs.md) identifies their determinants with the Euler determinant. The source multiplicities refer to increasing and decreasing edges in that order. Each increasing edge also has two source-to-submodule outputs.

| Source multiplicities | Swapped decreasing edges | Order 30 | Order 15 | Order 5, including prefactor | Leading minors of orders 13 and 14 in the order-15 matrix |
|---|---|---:|---:|---:|---|
| (1, 0) | 2→1, 4→1, 4→2 | −1 | −1 | −1 | −21473811897, −1950466399 |
| (1, 2) | 2→1, 3→2 | −1 | −1 | −1 | −17479053405, −2520049089 |

Run from the repository root with Python 3.12.11 and SymPy 1.14.0.

```sh
uv run python experiments/cartan-determinant-counterexample/verify_source_and_submodule_units.py > data/cartan-determinant-counterexample/2026-11-19-source-and-submodule-units.json
```

The local certificate records both full source-to-sink multiplicity matrices, all leading minors in the integral reduction, and the rational numerator, denominator and prefactor in the smallest calculation.
