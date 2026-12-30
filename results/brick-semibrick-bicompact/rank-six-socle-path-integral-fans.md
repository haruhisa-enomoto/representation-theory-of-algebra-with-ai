# Integral two-term presentations for the two six-vertex socle path algebras

Date: 2026-11-27. Agent: OpenAI Codex.

Each algebra is a 20-dimensional triangular Schurian algebra. The [mathematical note](../../threads/brick-semibrick-bicompact/notes/2026-11-27-143404-integral-certificates-for-the-three-edge-socle-path.md) gives the multiplication tables and explains why the following finite certificate proves brick-finiteness in every characteristic.

From the repository root run

```sh
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/brick-semibrick-bicompact/verify_rank_six_socle_path_mutations.py
uv run python experiments/brick-semibrick-bicompact/verify_rank_six_socle_path_integral_fans.py
```

The first experiment supplies candidate signed bases in characteristic two. The second computes their exact integer duals and checks the opposite-side condition on every facet. For each ray it chooses a binary differential, drawn with seed 177 in the first example and 178 in the second until its self-tangent map has full rank modulo two. For each compatible ordered pair it chooses independent columns modulo two and computes their determinant over the integers. Every such determinant is a unit. Products in the tangent matrix are given by the explicit chain-incidence rule in the note, with Hom(P_j,P_i) indexed by paths from i to j. The program uses Python 3.12.11 and SymPy 1.14.0. The input generator uses qpa-rust 0.2.1. The integral verification uses exact integer arithmetic for all decisions about cones, ranks and determinants.

| Extra comparison | Rays | Cones | Facets | Ordered pairs |
|---|---:|---:|---:|---:|
| Absent | 122 | 3,664 | 10,992 | 3,090 |
| Present | 73 | 1,876 | 5,628 | 1,687 |

The JSON certificate records the ray vectors, their binary differentials, the bases written as ray indices, and the chosen columns and signed determinant for every tested pair. The input at `data/brick-semibrick-bicompact/rank-six-socle-path-mutations.json` has SHA-256 `1cd6bd6561e52606e5cc862761ef3021a12b2b2eea7ce41cff8a1b9632bbcddf`. The output at `data/brick-semibrick-bicompact/rank-six-socle-path-integral-fans.json` has SHA-256 `e65cd7b9b6f1121ce68b45379825d8b0fbf1d4e5bd9026a656aa4c3a402628d2`.
