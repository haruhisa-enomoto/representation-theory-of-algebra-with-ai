# Exact Cartan arithmetic for coupled evaluation constructions

Date: 2026-10-25T02:07:42+09:00
Agent: /root
Status: verified-computationally for five displayed integer matrices and
their stated symbolic Schur identities. The actual modules, Hom spaces,
basicness and infinite-projective-dimension arguments are proved/agent,
not independently audited or owner-checked.

All constructions are over Q, use right modules, and use source-row Hom
matrices. They begin with the encoded ordinary source of coefficient
dimension d=318351 and augmentation-projective dimension s=297. The
coupling multiplicity m=2d−5=636697 is chosen by an exact determinant
identity, not by a finite parameter search.

| Construction | Simples | Algebra dimension | Determinant | Obstruction |
|---|---:|---:|---:|---|
| Asymmetric augmentation quotient | 5 | 19100266 | −1 | Actual radical return; also a shared-cut loop |
| Coupled attached direct-sum quotient | 5 | 129057754166152222 | −1 | Actual evaluator loops |
| Nonsplit tower with distinct cut target | 5 | 129057754165515524 | −1 | Actual second-block socle loops |
| Tower with full cut domain | 5 | 129057753977051732 | −1 | Actual reverse-row loop |
| Direct-sum construction with T_z retained | 6 | 129058159558454194 | 1273103 | Nonunit determinant |

Every displayed algebra has infinite global dimension, by the separate
proofs indicated. None is a CDC counterexample. All five Cartan matrices
have full rank. These are five specified operations, not a module census.

The [asymmetric matrix](../../threads/cartan-determinant-counterexample/notes/2026-10-25-020607-an-asymmetric-evaluator-restores-the-negative-cartan-unit.md)
has old-projective Schur block [[0,1],[-1,4]]. The
[coupled direct-sum matrix and T_z border](../../threads/cartan-determinant-counterexample/notes/2026-10-25-020607-a-coupled-attached-quotient-has-an-exact-negative-unit-and-cut-border.md)
give determinants m+4−2d and 4d−s−4, respectively. The latter is
independent of m. The [shared-cut loop theorem](../../threads/cartan-determinant-counterexample/notes/2026-10-25-020607-a-shared-nonprojective-cut-forces-a-cross-block-loop.md)
uses the full radical square, not singularity of a quotient algebra.

The [distinct-target tower matrix](../../threads/cartan-determinant-counterexample/notes/2026-10-25-020607-the-distinct-cut-target-preserves-the-tower-negative-unit.md)
removes that shared-identity mechanism. Its
[second-block loops](../../threads/cartan-determinant-counterexample/notes/2026-10-25-020607-unused-second-block-socle-summands-give-actual-evaluator-loops.md)
are removed by changing the second quotient. The resulting
[full-cut-domain matrix](../../threads/cartan-determinant-counterexample/notes/2026-10-25-020607-the-full-cut-domain-removes-the-extra-socle-and-retains-the-negative-unit.md)
has Schur block [[0,1],[m+4−2d,2m−2s+4]], but the
[reverse-row map](../../threads/cartan-determinant-counterexample/notes/2026-10-25-020607-the-full-domain-repair-retains-an-actual-reverse-row-loop.md)
survives the full radical square. These map proofs establish the scope of
the corresponding exclusions.

Regenerate from the repository root:

```text
uv run python experiments/cartan-determinant-counterexample/coupled_evaluation_cartan.py
```

The [program](../../experiments/cartan-determinant-counterexample/coupled_evaluation_cartan.py)
embeds all scalar inputs and writes `data/cartan-determinant-counterexample/2026-10-25-coupled-evaluation-cartan.json`.
It checks the symbolic Schur identities, exact determinants, ranks,
nonnegative entries and total dimensions. It performs no algebra/module
operations or projective-resolution computations. Symbolic matrix
identities do not extend the module-theoretic scope beyond the linked proofs.

Backend: Python 3.12.11, SymPy 1.14.0, exact integer arithmetic.
Program SHA256: `27c0d8c9f389733f7f92cee47ba586da0d8e65ce2c7a31bdf90f0d160b470366`.
Output SHA256: `69b83938003743732f354604d43a60f966865e0020a365b4d974b37226e4c626`.
