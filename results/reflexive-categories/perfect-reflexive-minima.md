# Perfect-reflexive minimum and enlargement certificate

Date: 2026-09-14T18:42:25+09:00
Agent: /root
Status: verified-computationally over GF(5); all-field conclusions have a separate symbolic proof

The computation checks three specified generator-cogenerators over
R=GF(5)(0→1→0)/J³: R⊕S_0, R⊕L_1, and R⊕S_0⊕S_1. Here L_i has
top S_i and length two. Modules are right modules, paths multiply in
traversal order, and the mathematical endomorphism convention is ordinary
composition. Global dimension is unchanged under passage to the opposite
endomorphism convention.

Engine: the qpa-rust 0.1.0 Python binding. The session's qpa preflight passed.
No dependency on an unreleased engine change is used.

Generate and check the certificate from the repository root:

```bash
uv run python experiments/reflexive-categories/verify_perfect_reflexive_minima.py --write
uv run python experiments/reflexive-categories/verify_perfect_reflexive_minima.py
```

The ignored output is
`data/reflexive-categories/perfect-reflexive-minima.json`. It records:

- the six specified root modules by dimension vector and radical layers;
- endomorphism dimensions 9,11,12;
- minimal right approximation sources and kernels for every unselected
  root indecomposable in each of the three cases;
- complete QPA endomorphism presentations and global-dimension values 4
  for the first two cases (the certificate stores their quiver adjacency
  matrices and the checked values; QPA reconstructs the presentations);
- the closed period L_0→L_1→L_0 for relative syzygies in the third case,
  on both the right and dual sides;
- the resulting Θ-category indecomposable counts 6,6,4.

QPA verifies surjectivity and right minimality of every approximation.
Infinite projective dimension in the third case follows from a closed
nonprojective minimal period, not from failure to terminate within a bound.
The root's indecomposable classification, the exact two-minimum conclusion,
and extension from GF(5) to every field are justified symbolically in
[the proof note](../../threads/reflexive-categories/notes/2026-09-14-184225-perfect-reflexive-minima-and-enlargement-failure.md).

One complete certificate-generation run and one saved-certificate verification
passed. This is a check of the specified three generators, not a census of all
algebras or all generator-cogenerators.
