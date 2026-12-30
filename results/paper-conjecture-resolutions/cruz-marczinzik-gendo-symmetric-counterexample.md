# Computation: Cruz--Marczinzik gendo-symmetric counterexample

Date: 2026-08-13T01:33:03+09:00
Agent: Codex (GPT-5)
Status: verified-computationally

## Question and scope

The computation verifies an exact counterexample candidate to the final
question in Cruz--Marczinzik, *A new formula for the classical dominant
dimension using bimodules*, arXiv:2508.18398v1, TeX lines 1034--1037.  The
question asks whether every gendo-symmetric algebra `A` of finite global
dimension `g` satisfies

```text
idim_(A^e) A = 2g.
```

The verifier reconstructs the same candidate over `Q`, `GF(2)`, and `GF(5)`.
The linked mathematical note uses the rational computation and scalar
extension to obtain a counterexample over the algebraically closed field
`Qbar`; the finite-field checks are additional coefficient audits.

## Conventions and encoding

Let

```text
C = k(1-a1->2-a2->3)/(a1 a2),
B = T(C),
M = B + C,
A = End_B(M),
```

where `T(C)` is the trivial extension and `C` is regarded as a right
`B`-module through the canonical projection `B -> C`.  QPA finite-dimensional
right modules are used.  Paths multiply left-to-right.  The first three
summands entered into the endomorphism construction are the indecomposable
projective summands of `B_B`; the last three are the indecomposable projective
summands of `C_C`, restricted along `B -> C`.  Thus their direct sum is exactly
`B + C`.

The certificate also records a six-vertex bound-quiver presentation of `A`.
The verifier requires the endomorphism conversion to reproduce its vertices,
arrows, and relation basis exactly before calculating homological dimensions.

## Implementation

- Program:
  `experiments/paper-conjecture-resolutions/verify-cruz-marczinzik-gendo-symmetric-counterexample.py`
- Backend: `qpa-rust` 0.1.0, the Python binding to the source-faithful Rust
  QPA port; the Python-QPA smoke profile passed in this campaign.
- Runtime environment: CPython 3.12.11, uv 0.11.28.
- Exact command from the repository root:

```text
UV_CACHE_DIR=/tmp/uv-cache-homological uv run python experiments/paper-conjecture-resolutions/verify-cruz-marczinzik-gendo-symmetric-counterexample.py
```

- Seed or nondeterminism: none.

## Output

- Local machine-readable certificate:
  `data/paper-conjecture-resolutions/cruz-marczinzik-gendo-symmetric-counterexample.json`
- Certificate verifier:
  `experiments/paper-conjecture-resolutions/verify-cruz-marczinzik-gendo-symmetric-counterexample.py`
- Decisive invariants, identically over all three checked fields:

```text
dim C = 5
gldim C = 2
dim B = 10
dimensions of the six summands of M = (3,4,3,2,2,1)
dim A = 25
projective dimensions of the six simple A-modules = (1,2,3,2,3,4)
gldim A = 4
idim_(A^e) A = 6
pdim_(A^e) D(A) = 6
```

## Result

The certificate verifies successfully over `Q`, `GF(2)`, and `GF(5)`.  Since
`B=T(C)` is symmetric and `M` contains `B`, `A=End_B(M)` is gendo-symmetric.
Nevertheless its regular bimodule has injective dimension `6`, strictly less
than `2*gldim(A)=8`.

## Canonical implications

Together with the scalar-extension argument in the linked note, the rational
calculation gives a gendo-symmetric counterexample over `Qbar` and refutes the
Cruz--Marczinzik question in its algebraically closed setting.
