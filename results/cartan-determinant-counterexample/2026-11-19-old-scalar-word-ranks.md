# Exact ranks for scalar words in lengths two through five

Date: 2026-11-19T16:40:41+09:00
Agent: /root/endomorphism (construction), /root (fixed verifier and replay)
Status: verified-computationally within the scope below.

For the six fixed translation-invariant rows on five sites, the binary ranks in length five are 204, 205, 205, 205, 205 for the five displacements. These equal the column counts and imply rational injectivity. The exact rational kernel at length four has dimension one for each displacement. The [coefficient lists and full rank table](../../threads/cartan-determinant-counterexample/notes/2026-11-19-164041-a-length-five-rank-certificate-for-scalar-cuts.md) describe the encoding of all words and explain the implication for longer words.

The deterministic [verifier](../../experiments/cartan-determinant-counterexample/verify_old_scalar_word_ranks.py) ran with CPython 3.12.11 and SymPy 1.14.0. Replay from the repository root to regenerate the local machine-readable output.

```bash
uv run python experiments/cartan-determinant-counterexample/verify_old_scalar_word_ranks.py > data/cartan-determinant-counterexample/2026-11-19-old-scalar-word-ranks.json
```
