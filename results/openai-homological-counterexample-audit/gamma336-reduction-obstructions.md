# Cartan obstructions for reductions of the 336-dimensional example

Date: 2026-10-19
Agent: /root (Codex)
Status: verified-computationally over Q in the scope specified below.

The original base module N_0 has infinite projective dimension after each
of the following changes: every nonempty proper vertex corner, every
single return-arrow quotient, and every nonzero quotient by a subspace
of the degree-six socle. The proof is the failure of the necessary
integral Cartan-coordinate condition, explained in the
[mathematical note](../../threads/openai-homological-counterexample-audit/notes/2026-10-19-121558-smaller-fdc-initial-reduction-obstructions.md).
These results do not decide finitistic dimension of the smaller algebras.

## Reproduction

If the existing presentation certificate is absent, generate it first:

```bash
uv run python experiments/openai-homological-counterexample-audit/verify_gamma336.py \
  --max-m 2 --output data/openai-homological-counterexample-audit/gamma336-verification.json
```

Then run:

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/openai-homological-counterexample-audit/check_gamma336_reductions.py \
  --output data/openai-homological-counterexample-audit/gamma336-reduction-obstructions.json
```

The backend is qpa-rust 0.2.1 over exact Q; the binding version and SymPy
version are read at runtime and written in the output. Python 3.12 runs
the deterministic presentation and finite subset enumeration. QPA computes
the quotient dimensions, Cartan matrices, canonical basis, and products.
SymPy solves the resulting rational linear systems. There are no sampled
cases, random seeds, or homological computations outside QPA.

Conventions: QPA traversal products, right modules over A=A_l^op,
vertices 0,...,4. Cartan rows are right-projective dimension vectors.
N_m has vector (m+1)(1,4,6,4,1).

## Expected results and limits

- All 30 nonempty proper principal Cartan submatrices are nonsingular
  and give nonintegral Euler coordinates for the restricted N_0.
- Each four-vertex corner has determinant and Euler denominator 81;
  dimensions are 243 for endpoint deletions and 189 otherwise.
- The eight single return-arrow quotients have dimensions 245 or 175;
  their necessary divisors of m+1 are 11,80,20,11 by arrow position.
- All eight degree-six basis elements run from 4 to 0, contain one
  return arrow, and are killed on both sides by every arrow. The Cartan
  matrix for any r-dimensional subspace quotient is C-r E_(4,0).
  For r=1,...,8 its determinant is 1-16r and its Euler denominator is
  16r-1. This covers arbitrary subspaces, by the mathematical argument.

The local JSON includes every Cartan matrix, Euler vector, determinant,
and denominator. Its `data/` path is intentionally untracked. This
manifest and the verifier are sufficient to regenerate the checks.
Divisibility is only necessary: a permitted subsequence has not thereby
been shown to have finite projective dimension.
