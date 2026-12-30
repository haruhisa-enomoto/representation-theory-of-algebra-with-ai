# Exact rational check of the Serre form of the perfectly factoring self-maps

- **Date:** 2026-12-10T09:35:55+09:00
- **Agent:** Claude Fable 5.2 (Claude Code session)
- **Status:** `verified-computationally` over ℚ in degrees 0 to 6.
- **Program:** [`experiments/auslander-reiten-counterexample/verify_empty_interior_serre_form.py`](../../experiments/auslander-reiten-counterexample/verify_empty_interior_serre_form.py)
- **Invocation (from the repository root):** `uv run python experiments/auslander-reiten-counterexample/verify_empty_interior_serre_form.py`
- **Certificate (git-ignored):** `data/auslander-reiten-counterexample/empty-interior-serre-form.json`. It contains a run timestamp, so its hash changes on rerun; the run recorded here had 3260 bytes and SHA-256 `b060306a3fb946c4d9ce89adf6d2995cc7bdc0fcaf8b4067ecb571bc2b23921a`.
- **Engine:** `qpa-rust 0.2.1` through `import qpa`, Python 3.12.11, Linux-6.18.58.1-microsoft-standard-WSL2-x86_64-with-glibc2.35, exact rational arithmetic. Runtime under one second. Preflight `uv run python tools/research_preflight.py --profile qpa-python` passed.
- **Conventions:** as in [the gluing record](pushout-mayer-vietoris.md). QPA path products are in traversal order, and QPA right modules encode the note's left modules.
- **Statement checked:** [the note on the empty-interior locus](../../threads/auslander-reiten-counterexample/notes/2026-12-10-093257-the-empty-interior-locus-is-the-isotropic-cone-of-the-pairing-of-perfectly-factoring-maps.md), Proposition 1(c) and Theorem 2 (1)⇔(2), on the four pairs of its Section 6.

For a module Z over A put I(Z,Z) = RHom_A(Z,A) ⊗ᴸ_A Z and νZ = DA ⊗ᴸ_A Z. The note proves D HⁿI(Z,Z) = Hom(Z, νZ[−n]). In all four cases Extⁿ_A(Z,A) = 0 for n ≠ 1 (recomputed by the script in degrees 0 to 6), so νZ = N′[1] with N′ = D Ext¹_A(Z,A), and the statement reads

    dim H^{1−n} I(Z,Z) = dim Extⁿ_A(Z, N′),    n ≥ 0.

The script builds N′ as the kernel of ν(ΩZ → P₀), where P₀ → Z is the projective cover and ν = D Hom_A(−,A) is the engine's Nakayama functor on homomorphisms. This kernel is the dual of the cokernel of Hom(P₀,A) → Hom(ΩZ,A), which is Ext¹_A(Z,A). The computed dimension of N′ equals the dimension of Ext¹_A(Z,A) in every case.

The pairs are those of the gluing record: the circle pair (C_q, Z_q) for q = 2 and q = 1, two circle pairs with q = 2 glued at a point, and the same glued over ℚ[a]/(a²).

| Pair | dim A | Ext⁰…⁶(Z,A) | dim N′ | predicted HⁿI(Z,Z) | Ext⁰…⁶(Z,N′) |
|---|---:|---|---:|---|---|
| circle, q = 2 | 8 | 0,2,0,0,0,0,0 | 2 | 0 | 0,0,0,0,0,0,0 |
| circle, q = 1 | 8 | 0,2,0,0,0,0,0 | 2 | 1 for n = 1, 2 for n ≤ 0 | 1,2,2,2,2,2,2 |
| glued at a point, q = 2 | 21 | 0,9,0,0,0,0,0 | 9 | 1 for n = 1, else 0 | 1,0,0,0,0,0,0 |
| glued over ℚ[a]/(a²), q = 2 | 22 | 0,7,0,0,0,0,0 | 7 | 1 for n ≤ 1 | 1,1,1,1,1,1,1 |

Source of the predictions. Circle pairs: claim 74, I is the fibre of the return map minus one on I(k,k) over the dual numbers, whose cohomology is k in every degree ≤ 0; for q = 2 the return map has no eigenvalue 1, for q = 1 it is the identity. Glued pairs: claim 75, I is the fibre of the map from the two circle terms (both zero for q = 2) to the term of the base, which is k for the point and I(k,k) for the dual numbers.

Which values were fixed before the run: the three q = 2 rows were derived before the first run of any code. The q = 1 row was derived from claim 74 only after an exploratory run had shown 1,2,2,2,2,2,2; it is a consistency check, not a blind prediction. All expected values are now in the script, which exits with an error on any mismatch. The recorded run printed `mismatches []`.

What the check does not cover: Theorem 6 and Corollaries 7 and 8 of the note (objects with perfect dual). They need an algebra with an object of infinite grade; the smallest recorded one has dimension 205 and is available only as a GAP presentation, which was not rerun here. The exploratory run also asked the engine for the injective dimension of N′ with bound 8 and got no finite value in any of the four cases; this is not part of the script and proves nothing about perfect duals.
