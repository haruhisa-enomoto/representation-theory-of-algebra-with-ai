# Mutation graphs for two triangular six-vertex algebras

Date: 2026-11-27 14:31 JST. Agent: Codex minimal-algebra discovery agent. Evidence: verified-computationally for the displayed finite graphs over F₂.

Both quivers have vertices s,a,b,c,d,t. A word lists path vertices in traversal order. The common arrows are sa,sb,ab,ac,bc,bt,cd,ct. Both presentations kill sab, abc, bct and equate abt with act. The first adds the arrow ad, kills sac and acd, and equates sad with sbcd. The second equates sac with sbc. Both algebras have dimension 20.

| Extra comparison a<c | Modules used as signed simples | Two-term hearts | Undirected edges | Distinct local mutation computations |
|---|---:|---:|---:|---:|
| Absent | 116 | 3664 | 10992 | 7956 |
| Present | 67 | 1876 | 5628 | 4092 |

From the repository root regenerate the local output with
```sh
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/brick-semibrick-bicompact/verify_rank_six_socle_path_mutations.py
```
The deterministic program uses qpa-rust 0.2.1 through its Python binding. On this run the graph construction took under two seconds. QPA uses row vectors and matrices from each arrow source to its target. A positive signed label denotes a module, a negative label its shift by [1]. Seeds are the six ordinary simples. The program updates labels through actual module Hom, Ext¹, extension pushouts, kernels and cokernels; it checks a scalar endomorphism algebra and vanishing self-Ext¹ on every label. All updating extensions and nonzero evaluations had dimension one. The program visits every mutation at each discovered heart until the queue exhausts, checks distinctness of the six neighbors and verifies every inverse edge. It also locates the entire shifted ordinary collection.

The JSON file at data/brick-semibrick-bicompact/rank-six-socle-path-mutations.json contains both presentations, the complete module matrices and ordinary dimension vectors, all sorted signed collections, their six neighbors in pivot order, the ordered local label updates and their size summaries. The mutation theorem and the finite-component criterion are explained in the mathematical note. No completeness assumption on an independently enumerated module catalog is required. Absolute brickness and exact base change give the same two complete mutation graphs over the algebraic closure of F₂.
