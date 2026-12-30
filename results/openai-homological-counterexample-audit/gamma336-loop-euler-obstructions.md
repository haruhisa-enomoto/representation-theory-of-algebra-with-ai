# Paired-Tor Euler obstructions on loop quotients

Date: 2026-10-19T17:57:38.181511+09:00
Agent: /root

The exact rational calculation certifies the hypotheses of the
[paired-Tor criterion](../../threads/openai-homological-counterexample-audit/notes/2026-10-19-175738-paired-tor-euler-obstructions.md)
for N_1 on 23 named quotients of A_336, including repetitions. Their dimensions
lie between 168 and 276. It proves infinite pd for those modules, not a bound
on the algebras' finitistic dimensions. All 23 cases passed.

Run from the repository root:

```sh
uv run python experiments/openai-homological-counterexample-audit/check_gamma336_loop_euler_obstructions.py
```

- Backend: qpa-rust 0.2.1, SymPy 1.14.0, field Q.
- Conventions: right modules over the opposite PDF presentation; traversal products.
- Input: `data/openai-homological-counterexample-audit/gamma336-verification.json`.
- Input SHA-256: `638a48207502a1297d45cb1846ab15d126f84893edd356be5d0392627f5b518b`.
- Output: `data/openai-homological-counterexample-audit/gamma336-loop-euler-obstructions.json`.
- Output SHA-256: `0ef8bb498d58883457f9e6fcd4b3c0ac3c2d02813e08a9d4e50dd8dfe0eecacc`.

The input can be regenerated using the original
[336-dimensional verification manifest](gamma336-verification.md).
QPA builds the quotient algebras and dual columns D(J e_i), computes Hom/Ext
and induced maps, and checks actual Tor-module isomorphisms. SymPy computes
only the Cartan Euler operator D=G^(-1)(C_B-G) and its fifth power. The output
contains presentations, Cartan matrices, root-module arrow matrices,
isomorphism matrices, all Tor dimension vectors through degree four, and
the nonzero fifth Euler iterates.

Expected invariants: dim Gamma=80; simple projective dimensions 0,1,2,3,4;
23 quotient labels; Tor_0(N_1,J) is nonzero and isomorphic to Tor_1(N_1,J)
by the sole Hom-basis map; higher Tor groups vanish; every root has nonzero
fifth Euler iterate. Tor(N_0,J) vanishes in every case. The first Euler
iterate of each root agrees with its directly computed alternating Tor
row. The source functor is calibrated on N_1 and N_0 before the quotient
checks. All computations are exact, with no random seeds or sampled maps.
