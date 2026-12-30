# Restrictions to subalgebras containing the radical square

The exact computation excludes the original family N_m, for every m>=0,
on every proper unital subalgebra of A containing rad(A)². In particular
it excludes that family on every unital 335-dimensional subalgebra.
This is not a bound on the finitistic dimensions of those subalgebras.

- Run: 2026-10-19, agent /root.
- Engine: qpa-rust 0.2.1 over Q; SymPy handles only Cartan linear algebra.
- Convention: right modules, QPA traversal products; C_ij counts paths
  from i to j by length.
- Input: `data/openai-homological-counterexample-audit/gamma336-verification.json`.
- Input SHA-256: `638a48207502a1297d45cb1846ab15d126f84893edd356be5d0392627f5b518b`.
- Output: `data/openai-homological-counterexample-audit/gamma336-subalgebra-restrictions.json`.

Regenerate from the repository root:

```bash
uv run python experiments/openai-homological-counterexample-audit/check_gamma336_subalgebra_restrictions.py
```

If the input is absent, generate it with
`uv run python experiments/openai-homological-counterexample-audit/verify_gamma336.py`.
Its runtime metadata can change its file hash; the checker records the
actual input hash and reconstructs the algebra from the presentation.

The 52 vertex partitions have 1,099,597 proper arrow-dimension profiles:
104975, 563760, 409304, 21529, and 29 profiles for respectively five,
four, three, two, and one blocks. They cover dimensions 304 through 335.
These are profiles of continuous families of subspaces, not a count of
isomorphism classes or sampled algebras.

The checker verifies C_B(0)=I. This makes a nonintegral evaluation of
h_B(z) C_B(z)^(-1) at z=2 an obstruction to Laurent-polynomiality.
Exactly five profiles require full rational-polynomial calculation;
all five have non-Laurent Euler coordinates. The output includes the
partition counts, dimension histogram, all five fallback calculations,
the 51 radical-preserving cases, and the eight codimension-one
arrow-space formulas. It records engine versions and the checker hash.

The [proof note](../../threads/openai-homological-counterexample-audit/notes/2026-10-19-173457-radical-square-subalgebra-obstruction.md)
supplies the subalgebra classification up to inner conjugacy, the
evaluation lemma, and the all-m implication. The data file remains
local and untracked. No whole-algebra finitistic-dimension claim follows.
