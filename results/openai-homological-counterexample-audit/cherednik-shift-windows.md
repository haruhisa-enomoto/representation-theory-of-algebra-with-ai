# Eighteen quadratic Cherednik shift windows

Date: 2026-10-19
Agent: /root

The [proof note](../../threads/openai-homological-counterexample-audit/notes/2026-10-19-162349-quadratic-cherednik-shift-windows.md)
defines the 47-relation triangular source presentation, the finite
windows, both module families, and the all-m graded obstruction.

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/openai-homological-counterexample-audit/check_cherednik_shift_windows.py
```

This deterministic verifier has no external data input. Backend:
qpa-rust 0.2.1 over Q, Python 3.12; SymPy 1.14.0 is used only for Cartan
matrix operations. Modules are right modules and path products follow
traversal order. QPA computes the quadratic perpendicular, all quotients
and bases, and the terminal module's projective dimension.

The exact scope is l=4,5,6,7 and every upward return jump j=1,...,l-1.
All eighteen expected algebra dimensions passed; ten are below 336.
The verifier checks zero/one-return path degrees against each actual
quotient basis. In all eighteen cases, h_- G^(-1)(KG^(-1))^(2l) is zero
and the corresponding positive vector is nonzero. The proof note uses
these two checks to exclude all M_m^+ and all M_m^- with m>=1, rather
than extrapolating from sampled projective dimensions.

On the 257-dimensional case, the actual module M_0^- has dimension
vector (0,1,2,1,2,1,0,1) and projective dimension three over both the
base and the extension. This is the only terminal projective dimension
computed by this verifier; passing a graded test elsewhere is not
reported as finite pd.

The local output is
`data/openai-homological-counterexample-audit/cherednik-shift-windows.json`.
It records runtime and script provenance, the complete triangular source,
the quadratic dual relations, all Cartan matrices and residue vectors,
and the terminal module's arrow matrices. It remains untracked.
No finitistic dimension of these algebras is determined.
