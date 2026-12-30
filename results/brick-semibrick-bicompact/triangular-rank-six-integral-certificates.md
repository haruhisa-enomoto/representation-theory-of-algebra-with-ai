# Characteristic-independent certificates for triangular algebras on six vertices

Date: 2026-11-27. Agents: OpenAI Codex and its minimal-algebra and curve discovery agents.

The [mathematical argument](../../threads/brick-semibrick-bicompact/notes/2026-11-27-144323-demonet-for-triangular-algebras-on-six-vertices.md) reduces a quotient-minimal counterexample to 612 normalized tables. The [mutation-census manifest](triangular-rank-six-mutation-census.md) gives the complete input-generation procedure and the encoding of every multiplication table. Both characteristic-independent checks use its GF(2) gzip output. From the repository root run

```sh
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/brick-semibrick-bicompact/certify_triangular_rank_six.py --field 2
OPENBLAS_NUM_THREADS=1 uv run python experiments/brick-semibrick-bicompact/verify_triangular_rank_six_integral_fans.py --workers 6
uv run python experiments/brick-semibrick-bicompact/verify_triangular_rank_six_integral_ext_pairs.py
```

The 225 proposed finite fan covers have 509,928 cones in total. Each basis was checked by exact integer multiplication. Every facet was paired across its two incident cones by its signed normal. For each of the 18,911 rays counted separately by table, the generator chose a fixed binary differential. It selected potential pivots modulo two and calculated their full-row determinant over the integers. Every one of the 449,433 ordered compatibility checks has determinant ±1, including empty minors. A proposed inverse may be computed in floating point; the verifier accepts it only on an exact, overflow-guarded integer inverse identity. All seeds, ray coordinates, differentials, cone ray indices, column index sets and signed determinants are recorded.

On the other 387 tables QPA checked that the integer arrow matrices satisfy the relations over ℚ and that dim Ext¹(U,V)=2 in the displayed order. The four integral Hom matrices per table have the required nullities and only unit nonzero Smith factors. Those 1,548 Smith computations preserve brickness and orthogonality in every characteristic. The extension complex gives dim Ext¹(U,V)≥2 under specialization.

The run used Python 3.12.11, SymPy 1.14.0, and qpa-rust 0.2.1. The finite fan certificates reside in `data/brick-semibrick-bicompact/triangular-rank-six-integral-fans.jsonl.gz`, with SHA-256 `e2282dc9909cc7edaeb3526dec157a1d4b7dd4784e636a8ae76ab578ba902b9c`. The integer extension witnesses themselves reside in `data/brick-semibrick-bicompact/triangular-rank-six-mutations-f2.jsonl.gz`, with SHA-256 `2f8d14213336b48c5278090ec7f2d5a5d4980950d5ed9ac68835a44cef293d41`.
