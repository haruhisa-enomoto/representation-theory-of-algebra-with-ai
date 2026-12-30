# Simultaneous return-loop quotient checks

Date: 2026-10-19
Agent: /root

The [proof note](../../threads/openai-homological-counterexample-audit/notes/2026-10-19-152252-simultaneous-loop-quotients.md)
specifies all 108 labels and the exact 172-dimensional obstruction.

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/openai-homological-counterexample-audit/check_gamma336_loop_ideals.py
```

The input is `data/openai-homological-counterexample-audit/gamma336-verification.json`,
regenerated as described in [the original manifest](gamma336-verification.md).
Its required SHA-256 is
`638a48207502a1297d45cb1846ab15d126f84893edd356be5d0392627f5b518b`.
The deterministic run uses qpa-rust 0.2.1, exact Q, Python 3.12, and SymPy
1.14.0 for Cartan linear algebra only. Modules are right modules over the
opposite of the PDF's algebra; products are in traversal order.

All expected checks passed:

- 11 of 33 all-level labels pass the graded necessary test.
- 39 of 75 partial-level labels pass it. These counts include repetitions
  and one label defining the original 336-dimensional algebra.
- All 50 passing labels give pd N_0=4.
- On the quotient by all u_i s_i,v_i s_i, dim B=172 and a certified
  rank-eight stable image in Omega² N_1 has nonintegral Cartan coordinates.
  Therefore pd_B N_1 is infinite.

The local output is
`data/openai-homological-counterexample-audit/gamma336-loop-ideals.json`.
It contains versions, all added relations, quotient Cartan matrices, Euler
tests, and the actual endomorphism matrices for the stable-image witness.
It remains untracked. The computation determines no new finitistic
dimension and does not classify the later N_m on the passing quotients.
