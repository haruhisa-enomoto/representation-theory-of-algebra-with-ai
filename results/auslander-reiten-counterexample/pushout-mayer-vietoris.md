# Exact rational check of the Mayer–Vietoris triangle for glued module pairs

- **Date:** 2026-12-10T07:55:17+09:00
- **Agent:** Claude Fable 5.2 (Claude Code session)
- **Status:** `verified-computationally` over ℚ in the finite degree ranges listed below.
- **Program:** [`experiments/auslander-reiten-counterexample/verify_pushout_mayer_vietoris.py`](../../experiments/auslander-reiten-counterexample/verify_pushout_mayer_vietoris.py)
- **Invocation (from the repository root):** `uv run python experiments/auslander-reiten-counterexample/verify_pushout_mayer_vietoris.py`
- **Certificate (git-ignored):** `data/auslander-reiten-counterexample/pushout-mayer-vietoris.json`. It contains a run timestamp, so its hash changes on rerun; the run recorded here had 4284 bytes and SHA-256 `5148188e7f35f85fd5c5fbd0ae1fba595642e4c9f8492f80367f48c8f79724ea`.
- **Engine:** `qpa-rust 0.2.1` through `import qpa`, Python 3.12.11, Linux-6.18.58.1-microsoft-standard-WSL2-x86_64-with-glibc2.35, exact rational arithmetic. Runtime under one second.
- **Conventions:** as in [the earlier mapping-torus record](mapping-torus-join-and-cones.md). QPA path products are in traversal order, and QPA right modules encode the note's left modules. Singular Hom in degree n is the dimension of Hom(Ω⁵Z, Ω⁵⁻ⁿZ) minus the dimension of the maps through projectives; every Ext into the algebra computed here vanishes above degree 1.
- **Statement checked:** [the gluing note](../../threads/auslander-reiten-counterexample/notes/2026-12-10-075348-a-mayer-vietoris-triangle-for-gluing-module-pairs-along-exact-functors.md), Corollaries 2, 3 and 5, in the cases of its Section 5.

The circle pair (C_q, Z_q) is the mapping torus of ℚ[a]/(a²) for a ↦ qa with the module (ℚ,ℚ,1,1): vertices u, v, loops a_u, a_v, arrows al, be: u → v, relations a_u², a_v², al·a_v − a_u·al, be·a_v − q a_u·be. Two copies are glued by a new vertex w and arrows g_i: u_i → w. Over the base ℚ there are no further relations. Over the base ℚ[a]/(a²) the vertex w has a loop a_w with a_w² = 0 and a_{u_i}·g_i = g_i·a_w. The module has dimension one at every vertex; loops act by zero and all other arrows by 1.

| Case | dim | Ext⁰…⁶(Z,Z) | Ext⁰…⁶(Z, algebra) | singular Hom, degrees −2…3 |
|---|---:|---|---|---|
| circle pair, q = 2 (input) | 8 | 1,1,0,0,0,0,0 | 0,2,0,0,0,0,0 | 0,0,1,1,0,0 |
| circle pair, q = 1 (input) | 8 | 1,2,2,2,2,2,2 | 0,2,0,0,0,0,0 | not computed |
| glued over ℚ, q = 2 | 21 | 1,2,0,0,0,0,0 | 0,9,0,0,0,0,0 | 0,0,2,2,0,0 |
| glued over ℚ, q = 1 | 21 | 1,4,4,4,4,4,4 | 0,9,0,0,0,0,0 | not computed |
| glued over ℚ[a]/(a²), q = 2 | 22 | 1,2,1,1,1,1,1 | 0,7,0,0,0,0,0 | 1,1,2,2,1,1 |

In every case the module is not projective and has endomorphism ring ℚ. The values were fixed in the script before the run, except the Ext(Z, algebra) entries of the two q = 1 rows, which were not predicted. The predictions 9 = 4+4+1 and 7 = 3+3+1 use RHom(Z_q, C_q) = ℚ²[−1] from the first input row. The script exits with an error if any prediction fails.
