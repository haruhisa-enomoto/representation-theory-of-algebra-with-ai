# Exact checks of the 336-dimensional square-zero extension

Date: 2026-10-19T11:18:26+09:00
Agent: /root (Codex)
Status: verified-computationally over Q in the finite scope below.

The quotient algebra defined by all 97 quadratic relations in Appendix A
of the supplied *A module-theoretic proof of infinite finitistic dimension
for a square-zero extension* has dimension 336. The exact QPA calculation
confirms its Hilbert series, square-zero return-arrow ideal, and the first
three claimed finite projective dimensions. The unrestricted conclusion
uses the separate [proof audit](../../threads/openai-homological-counterexample-audit/notes/2026-10-19-111823-gamma336-elementary-proof-audit.md).

## Reproduction and conventions

From the repository root:

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/openai-homological-counterexample-audit/verify_gamma336.py \
  --max-m 2 \
  --output data/openai-homological-counterexample-audit/gamma336-verification.json
```

Backend: Python binding to qpa-rust 0.2.1, exact rational field, Python 3.12.
The installed version is read at runtime; no Git revision gate is used.
The preflight passed. QPA performs the quotient, module-relation validation,
projective covers, kernels, and minimal resolutions. Python encodes the
given quiver, relations, and exterior-basis arrow matrices only.

The PDF writes path products right to left and uses left A_l-modules.
The program keeps its directed quiver and reverses each product into QPA
traversal order, obtaining A=A_l^op. Its right modules are the same
representations as the PDF's left modules. Vertices are ordered 0,1,2,3,4.
The coefficient field and all inputs are deterministic; no random seed
or sampled cases occur.

Source PDF SHA-256:
`1b3938cb50b6fd9d53fb69a4b9c2d72ed1abb4a9f4dbae006a7c5b82bdd1a2fd`.

Verifier SHA-256 for this run:
`e813375b4678f87f38d8696b2742ff4e1da05fa14aafd8fb935c2831e8b68965`.

The local JSON certificate includes the complete quiver and relation list,
field and backend version, Cartan matrix, and minimal projective
multiplicities, including a terminal zero term for each module. It is
intentionally untracked. The tracked verifier regenerates and checks it;
the invariants below make the result readable without that local file.

## Verified invariants

There are five vertices, 28 arrows, and 97 defining quadratic relations.
The quotient has dimension 336 and graded dimensions

```text
degree:     0   1   2    3   4   5   6
dimension:  5  28  70  100  85  40   8
```

Exactly 80 canonical path-basis vectors contain no return arrow, and 256
contain one. Every product of two of the latter 256 vectors is zero,
checked in the QPA quotient. The downward-only quotient has dimension 80.
The homogeneous grading identifies the listed layers with radical layers,
so the Loewy length is seven.

The Cartan matrix returned by QPA, with rows the dimension vectors of
the right indecomposable projectives over A=A_l^op, is

```text
 3   2   0   0   0
15  13   2   0   0
30  35  13   2   0
30  50  35  13   2
13  30  30  15   3
```

The module constructors verify all quotient relations for the explicit
arrow matrices. For each of the following modules, the QPA minimal
resolution terminates immediately after the indicated nonzero last term.

| m | Dimension vector | Dimension | pd over Gamma | pd over A |
|---|---|---:|---:|---:|
| 0 | (1,4,6,4,1) | 16 | 4 | 4 |
| 1 | (2,8,12,8,2) | 32 | 4 | 6 |
| 2 | (3,12,18,12,3) | 48 | 4 | 8 |

The last nonzero projective in each case has multiplicity vector
(1,0,0,0,0). These checks provide exact finite agreement with the proof.
They do not establish all m, positive-characteristic behavior, the
opposite-side finitistic dimension, or any minimality among counterexamples.
