# Triangular algebras on six vertices

Date: 2026-11-27 14:41 JST. Agent: Codex minimal-algebra discovery agent. Evidence: verified-computationally for the 612 normalized tables over Q and F₂.

The integral certificates for all characteristics are in the [separate verification manifest](triangular-rank-six-integral-certificates.md). The mutation computation checks Démonet’s implication for triangular algebras on six vertices over algebraically closed fields of characteristics zero and two. The mathematical note justifies the normalized tables, exclusions, scalar extension and mutation criterion. Each table has at most one line per ordered pair and every surviving product has coefficient one. Edge and triangle masks use the lexicographic order of combinations of {0,1,2,3,4,5}. C++20 enumerates the possible masks. QPA uses row vectors and arrow matrices from source to target and constructs the normalized algebras and all the module operations.

Regenerate both local certificates from the repository root with these commands:
```sh
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/brick-semibrick-bicompact/certify_triangular_rank_six.py --workers 8
uv run python experiments/brick-semibrick-bicompact/certify_triangular_rank_six.py --field 0 --workers 8
```
Each command compiles the adjacent enumerate_triangular_rank_six_tables.cpp with the system C++ compiler and performs the entire table enumeration. The 612 algebra computations are independent; records are written in canonical order. No random choices, mutation depth bounds, or module-dimension caps enter either run. The runs used Python 3.12.11, qpa-rust 0.2.1 and GNU C++ 11.4.0 on Ubuntu. Each finished within a few minutes using eight workers.

The following invariants hold separately for each tested field.

| Computation | Result |
|---|---:|
| Normalized labeled candidates after the linear Hom checks | 3608 |
| Representatives modulo vertex ordering and opposites | 612 |
| Tables with a finite full mutation component | 225 |
| Tables giving two explicit mutually orthogonal bricks with Ext¹ of dimension two | 387 |
| Total two-term heart states in the finite cases | 509928 |
| Largest finite component | 4680 |
| Total module labels in the finite cases, counting each algebra separately | 17561 |
| Cached distinct ordered label updates in the finite cases | 1107358 |

The machine-readable files are data/brick-semibrick-bicompact/triangular-rank-six-mutations-f2.jsonl.gz and data/brick-semibrick-bicompact/triangular-rank-six-mutations-q.jsonl.gz. Each gzip file contains one JSON object per representative in lexicographic order of its two masks. Finite records include the ordinary module matrices and dimensions, signed collections, all six neighbors in pivot order, cached local updates and shifted standard collection. Positive labels denote modules and negative labels their shifts by [1]. The other records contain the two modules in Ext-source, Ext-target order. Rationals of denominator one are written as integers and remaining rational entries as strings of the form p/q. Both presentations and matrix conventions are recoverable solely from the masks.

The F₂ gzip file in this run has SHA-256 2f8d14213336b48c5278090ec7f2d5a5d4980950d5ed9ac68835a44cef293d41. The Q file has SHA-256 557f33d5500ec2000314511e318244af1596e6a9a34c4b82f3162ae49ca46f79. Module representatives can depend on backend and presentation conventions. The mathematical invariants and exact success checks define the computation.
