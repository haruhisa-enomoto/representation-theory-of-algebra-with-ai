# First-syzygy transport to single-path quotients

Date: 2026-10-19
Agent: /root

The [proof note](../../threads/openai-homological-counterexample-audit/notes/2026-10-19-143739-first-syzygy-quotient-obstructions.md)
explains the graded test and direct-summand certificates. The scope is the
same 256 canonical return paths as in the earlier screen, now applied
to X_m=Omega_A N_m.

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/openai-homological-counterexample-audit/check_gamma336_syzygy_quotients.py --output data/openai-homological-counterexample-audit/gamma336-syzygy-quotients.json
```

Inputs are `gamma336-verification.json` and `gamma336-graded-reductions.json`
under `data/openai-homological-counterexample-audit/`. Regeneration commands
are in [gamma336-verification.md](gamma336-verification.md) and
[gamma336-graded-reductions.md](gamma336-graded-reductions.md). The verifier
checks the graded input's presentation hash and recomputes the original
and all 62 relevant quotient graded Cartan matrices.

Backend: qpa-rust 0.2.1, exact Q, Python 3.12; SymPy 1.14.0 handles only
Cartan/polynomial linear algebra. Modules are right modules, paths follow
traversal order, and the grading is inherited from path length. The run
is deterministic. The 18 stable-image witness indices are frozen in the
verifier, which checks the resulting maps rather than trusting indices.

All expected results passed:

- 194 first-syzygy Hilbert tests fail; 62 pass.
- The quotients by u_3 and v_3 reject X_1 as a module.
- On 42 eligible quotients, the killed right ideal splits off Omega² X_1
  and has nonintegral Cartan coordinates.
- On the other 18, an endomorphism of Omega³ X_1 has equal ranks after
  one and two applications; its image has nonintegral Cartan coordinates.
- Thus all 60 eligible passing cases have pd X_1 infinite, including
  the eight tested dimension-335 quotients.

The output records runtime versions, input/script hashes, all 256 tests,
the 62 quotient Cartan matrices and eligibility outcomes, and 60 summand
witnesses. Split-ideal witnesses include inclusion, projection and ideal
action matrices. Stable-image witnesses include the endomorphism matrices,
summand dimension vector and Euler vector; the verifier checks equal ranks.

The local output is
`data/openai-homological-counterexample-audit/gamma336-syzygy-quotients.json`.
It stays untracked. No quotient's finitistic dimension is determined.
The m=1 failures do not classify later X_m or exclude an unbounded subsequence.
