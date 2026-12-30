# Structural checks for two finite finitistic dimensions

Date: 2026-10-19
Agent: /root

The finite checks support the [proof that the 61- and 139-dimensional
return subalgebras have finitistic dimensions 2 and 3](../../threads/openai-homological-counterexample-audit/notes/2026-10-19-141627-short-return-finitistic-dimensions.md).
The computation does not enumerate arbitrary modules; the universal upper
bounds are proved in that note.

Run from the repository root:

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/openai-homological-counterexample-audit/check_short_return_finitistic_dimensions.py --output data/openai-homological-counterexample-audit/short-return-finitistic-dimensions.json
```

Backend: qpa-rust 0.2.1, Python 3.12, exact Q. Modules are right modules;
path products follow traversal order. The run is deterministic. The input is
`data/openai-homological-counterexample-audit/gamma336-verification.json`,
SHA256 `638a48207502a1297d45cb1846ab15d126f84893edd356be5d0392627f5b518b`,
whose regeneration command is in [gamma336-verification.md](gamma336-verification.md).
The output records the runtime version, input and script hashes, complete
subalgebra/core presentations, sharpness syzygy vectors, and core structure.

The verifier obtains interval dimensions 67 and 183. Restriction of their
regular modules gives faithful subalgebras of dimensions 61 and 139: the
finite containing algebras have dimensions 87 and 153, and annihilator
dimensions 26 and 14. Both quotients after deleting the lower sinks have
the same presentation, checked in both directions, with dimension 31,
Cartan matrix `[[11,2],[15,3]]`, Hilbert function `(2,7,12,10)`, and a
24-dimensional square-zero return ideal.

The core's projectives and their radicals restrict to projectives over
the five-arrow Kronecker subalgebra. Their dimension vectors are
`(11,2), (15,3)` and `(10,2), (15,2)`, respectively. For the inflated
upper Kronecker projective Q, the syzygy has dimension `(10,2)` and lies
in add Q. Q is nonprojective and has dimension `(5,1)`, so this checks
Omega Q = Q². Multiplication by s gives an injection P_0 -> P_1 with a
nonprojective cokernel of dimension `(4,1)` and projective first syzygy.

The exterior base modules have projective dimensions exactly 2 and 3:

| Algebra dimension | Minimal syzygy dimension vectors, starting with the module |
|---|---|
| 61 | (6,4,1); (8,11,2); (7,0,0) |
| 139 | (4,6,4,1); (16,24,11,2); (10,1,0,0); (1,0,0,0) |

Only the final vector in each row represents a projective module. All
listed assertions passed. The local JSON is ignored by Git, as required;
the tracked verifier and this manifest provide its regeneration record.
