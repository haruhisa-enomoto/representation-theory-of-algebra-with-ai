# Exact rational check of the Wang triangle for graded mapping tori

- **Date:** 2026-12-10T07:26:57+09:00
- **Agent:** Claude Fable 5.2 (Claude Code session)
- **Status:** `verified-computationally` over ℚ in the finite degree ranges listed below.
- **Program:** [`experiments/auslander-reiten-counterexample/verify_mapping_torus_wang_triangle.py`](../../experiments/auslander-reiten-counterexample/verify_mapping_torus_wang_triangle.py)
- **Invocation (from the repository root):** `uv run python experiments/auslander-reiten-counterexample/verify_mapping_torus_wang_triangle.py`
- **Certificate (git-ignored):** `data/auslander-reiten-counterexample/mapping-torus-wang-triangle.json`. It contains a run timestamp, so its hash changes on rerun; the run recorded here had 4669 bytes and SHA-256 `0cbab5658102db3c6c6768522005ccfeca669c67900029badce73482f8a1447a`.
- **Engine:** `qpa-rust 0.2.1` through `import qpa`, Python 3.12.11, Linux-6.18.58.1-microsoft-standard-WSL2-x86_64-with-glibc2.35, exact rational arithmetic. Runtime under one second.
- **Conventions:** as in [the earlier mapping-torus record](mapping-torus-join-and-cones.md). QPA path products are in traversal order, and QPA right modules encode the paper's left modules. Singular Hom in degree n is the dimension of Hom(Ω⁵Z, Ω⁵⁻ⁿZ) minus the dimension of the maps through projectives; every syzygy used has index above the last degree with non-zero Ext into the algebra.
- **Statement checked:** [the mapping torus note](../../threads/auslander-reiten-counterexample/notes/2026-12-10-072451-the-mapping-torus-takes-the-fibre-of-the-return-map-on-the-whole-comparison-triangle.md), Theorem 4, Corollary 5 and the examples of its Section 6.

The mapping torus of a graded algebra L with h(x) = q^{deg x}x has two copies of the quiver of L and two arrows al, be between the copies at every vertex, with relations al·x_v = x_u·al and be·x_v = q^{deg x} x_u·be. The module is Z = (S,S,1,1) for a simple S.

| Case | L, grading, q | dim | Ext⁰…⁶(Z,Z) | Ext⁰…⁶(Z, algebra) | singular Hom |
|---|---|---:|---|---|---|
| 1 | B⋉DB for the Auslander algebra B of k[x]/(x²), DB in degree 1, q = 2, S at vertex 1 | 40 | 1,1,1,1,0,0,0 | 0,2,0,0,0,0,0 | degrees −3…4: 0,0,0,1,1,1,1,0 |
| 2 | B, path-length grading, q = 2 | 20 | 1,1,0,0,0,0,0 | 0,0,0,2,0,0,0 | degrees −2…2: 0,0,0,0,0 |
| 3 | B, h = identity | 20 | 1,1,1,1,0,0,0 | 0,0,0,2,0,0,0 | degrees −2…2: 0,0,0,0,0 |
| 4a | ℚ[a]/(a²), q = −1 | 8 | 1,1,1,1,1,1,1 | 0,2,0,0,0,0,0 | degrees −2…2: 1,1,1,1,1 |
| 4b | ℚ[a]/(a³), q = −1 | 12 | 1,1,0,1,2,1,0 | 0,2,0,0,0,0,0 | degrees −2…2: 0,1,2,1,0 |

B has vertices 1, 2, arrows a:1→2, b:2→1 and the relation that a followed by b is zero. B⋉DB has one more arrow c, a loop at 2, with relations a·b, c·c, c·b·a − b·a·c, a·c·b·a, b·a·c·b in traversal order; the computed dimension 40 = 4·10 confirms the presentation.

In every case Z is indecomposable and not projective. All Ext(Z,Z) and singular columns equal the values predicted in the note before the run. The script exits with an error if any prediction fails. The Ext(Z, algebra) column was not predicted in advance, except that it must vanish above degree 1 in cases 1, 4a, 4b; it agrees with Corollary 3(2) of the note.

Scope: these are five finite computations over ℚ. They do not prove the theorem.
