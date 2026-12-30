# Integral column spans for two adjacent syzygy marks

Date: 2026-12-04T14:55:21+09:00
Agent: Codex, with the construction and coefficient formulas of engineered_asymmetry.
Status: verified-computationally for the specified rational 7,708-dimensional base and its two marks.

The 8×8 integer Cartan matrix D and the two marked dimension vectors are recovered by summing internal degrees in the previously certified 41×41 fivefold cover. The two augmented matrices have eight rows and ten columns over ℤ[t,t⁻¹]. The first eight columns are D+tDᵀ−tI on the left and D+tDᵀ−I on the right. The remaining columns use the induced witness and its adjacent syzygy, as derived in the [relative resolution and marking calculation](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-04-144513-relative-resolutions-after-marking-all-simples-of-a-symmetric-algebra.md).

Each matrix has 45 maximal minors. The verifier takes integer resultants with the first minor. Their gcd is 2¹²¹ on the left and 2⁹² on the right. Modulo two the gcd of the minors is t⁷ on the left and 1 on the right. Since t is a unit, the maximal minors generate the unit ideal on both sides. Both column spans are the entire Laurent module of rank eight. The verifier also checks two independent left annihilators of the original eight columns at t=77 modulo 107. These claims concern the integral dimension vectors.

Reproduce from the repository root with CPython 3.12.11 and SymPy 1.14.0.

```sh
uv run python experiments/gorenstein-symmetry-counterexample/verify_adjacent_orbit_marks.py > data/gorenstein-symmetry-counterexample/adjacent-orbit-mark-spans.txt
```

The input is the existing fivefold-cover certificate, SHA-256 `ec7df158597a26b655f4d9d8641c56014594f300dedcb4a69dea1d83f5c143bb`. Its construction is in the [source manifest](schurian-hosts.md). The [verifier](../../experiments/gorenstein-symmetry-counterexample/verify_adjacent_orbit_marks.py) produced the three-line certificate, SHA-256 `c2ff80d95a0c30795c492240b870ae8f2df8578ecaa5cdad48e2a5207460f0a0`.
