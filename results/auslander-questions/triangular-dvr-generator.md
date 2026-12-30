# Finite checks for the triangular-ring generator

Date: 2026-09-12T09:44:36+09:00
Agent: /root

Status: verified-computationally over F₂ at exponents 2, 3 and 4.

These checks test the explicit generator used in
[the AUS-012 proof](../../threads/auslander-questions/notes/2026-09-12-094436-triangular-matrices-over-prime-power-rings-have-representation-dimension-three.md).
The prime-power theorem is analytic. The computation does not use
mixed-characteristic coefficients and proves no unrestricted statement.

| Exponent n | dim T₂(F₂[t]/tⁿ) | Summands of H_n | dim End(H_n) | gl.dim End(H_n) |
|---|---:|---:|---:|---:|
| 2 | 6 | 8 | 56 | 3 |
| 3 | 9 | 12 | 169 | 3 |
| 4 | 12 | 18 | 518 | 3 |

The engine is the source-faithful QPA Rust port, through its Python
binding, package `qpa-rust` version `0.1.0`. The session preflight
`uv run python tools/research_preflight.py --profile qpa` passed.
Modules are right matrix modules, with row actions and paths multiplied
in traversal order. The quiver has loops u at s and v at t, an arrow
a:s→t, and relations uⁿ=vⁿ=0 and ua=av. A triple [a,b,c] in the
proof is encoded by dimensions [a,b], nilpotent Jordan blocks on
the loops, and the arrow sending t^i to t^(i+c). Zero-dimensional
arrow actions are omitted as required by QPA.

At n=2 and n=3 the engine constructed complete bound-quiver
presentations of the endomorphism rings and computed global
dimension through degree three. At n=4 the complete-presentation
route was slow and was terminated after the direct QPA calculation
of all eighteen simple resolutions completed. Its result was not
used. The direct routine is
`MatrixModule.projective_resolution_of_simple_module_over_endo`,
using radical approximations in the original module category.
The requested length four allows it to certify projective dimension
at most three. Its projective dimensions, in the displayed triple
order in the output, are:

```text
2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 2, 3, 2, 3, 2, 2, 2, 2.
```

The n=4 endomorphism dimension is also computed by summing all
pairwise Hom dimensions supplied by QPA. No host-language module
or resolution implementation is used.

The maintained experiment is
[verify_triangular_dvr_generator.py](../../experiments/auslander-questions/verify_triangular_dvr_generator.py).
The executed durable n=4 command was:

```bash
uv run python experiments/auslander-questions/verify_triangular_dvr_generator.py --n 4 --out data/auslander-questions/triangular-dvr-generator/checks-n4.json
```

To reproduce all three cases, use:

```bash
uv run python experiments/auslander-questions/verify_triangular_dvr_generator.py --n 2 3 4 --out data/auslander-questions/triangular-dvr-generator/reproduced.json
```

The earlier n=2 and n=3 runs used the same construction and
endomorphism-presentation calls in the scratch predecessor
`check_window.py`, with arguments `2` and `3`. Their successful
outputs were transcribed into the audit record without repeating
those computations. The initial direct n=4 probe was also followed
by the durable command after adding the total Hom-dimension check.

Produced local data files:

- `data/auslander-questions/triangular-dvr-generator/checks-n4.json`:
  exact triples, dimensions, all simple projective dimensions,
  remaining syzygy dimensions, engine version and completion status.
- `data/auslander-questions/triangular-dvr-generator/audit.json`:
  earlier finite checks with their provenance; the abandoned
  presentation attempt; and all three citation-provider reports.

The Auslander title audit completed OpenAlex pagination but received
HTTP 429 from Semantic Scholar. OpenAlex indexed the matched work
with a 1995 date rather than the original 1971 date. The direct
Holm–Hu arXiv-only OpenAlex lookup failed to identify the target;
the published DOI lookup then completed. These reports preserve
limited discovery coverage and do not certify exhaustive priority.

No new source original was modified. Holm–Hu’s versioned arXiv
source and PDF were fetched through the repository helper. Its
module diagrams and the original Auslander question were rendered
through the repository tool, with derivatives retained under
`references/derived/pages/`.
