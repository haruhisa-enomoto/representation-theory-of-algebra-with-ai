# Three-vertex monomial algebras of cocenter excess at most one

Date 2026-11-27, Codex minimal-algebra discovery agent. The 194 finite classifications are verified-computationally, using the path-language reduction in the thread note. They cover every possible quotient-minimal monomial counterexample of rank three and cocenter excess at most one. The finite-fan and missing-weight certificates have the same mathematical force over every algebraically closed field.

## Reproduction

From the repository root run

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/brick-semibrick-bicompact/multiplicative-basis-hunt/certify.py cocenter-one --workers 4
uv run python experiments/brick-semibrick-bicompact/multiplicative-basis-hunt/certify.py cocenter-one --workers 4 --verify
```

The first program invocation regenerates all candidates and certificates. The second performs the same candidate enumeration, reads the saved evidence and verifies the cone cover, exact integral determinants, singular pencils and dimension-form obstructions. `--output PATH` overrides the path on either invocation. Generation and verification each complete in seconds on a multicore machine. The run used Python 3.12.11, qpa-rust 0.2.1, NumPy 2.5.1, SymPy 1.14.0 and NetworkX 3.6.1. The compressed JSON Lines output is `data/brick-semibrick-bicompact/rank-three-monomial-cocenter-one.jsonl.gz` (144,092 bytes, SHA-256 `c8a875fd4fe1d7776868a2b239c2e20ed0f90018807b9ad52b63e1300794ce5d`). The output is untracked, and the generation command reproduces its contents.

## Conventions and checks

Vertex labels are 0,1,2. A monomial path is given by its vertex word, read in traversal order; there are no parallel arrows. QPA constructs the bound quiver over the prime field of order 2³¹−1 and returns the path bases and products. Because the defining relations are monomial, every product is integrally zero or one basis path; the integral lift of this multiplication table is the actual integral path algebra quotient in these bases. The signed lattice convention is that the projective Hom from label j to label i has the paths from j to i as basis, with QPA's path product in traversal order. Equivalently these are right projectives over the opposite QPA bound quiver. The left–right choice does not change Démonet.

All random point choices only find witnesses. For finite cases the verifier repeats no random rank decisions: the saved points have entries −1,0,1, and determinants of specified maximal minors are evaluated over the integers. The tangent arrays in this monomial basis at such points have entries 0,±1, so the centered integer lift of the QPA coefficient field computation is exact. The same observation for entries bounded by 60 applies at the fixed base points of the singular pencils. Discovery reuses the larger-prime finite-fan and missing-weight searches in `engine.py`, and the exact pencil proof of `certify.py`. A search cap cannot certify a case; any candidate lacking a complete fan or successful exact obstruction aborts generation. The fixed seed `72261127` reproduces every singular pencil. The unit-ideal checks make even primes dividing an individual full minor harmless.

The counts of single viable words by positive arrow length are `2,4,10,19,26,22,17,16,11,11,0`, up to first-occurrence label normalization. There are 166 labeled allowed candidate words from source 0 to the other vertices and 75 maximal pairwise compatible cliques. Taking all subsets, closing under factors, checking the full language and dividing by the exchange of labels 1 and 2 gives 194 cases of dimensions 5 through 47.

| Outcome | Cases | Exact scope |
| --- | ---: | --- |
| Finite complete fan | 160 | 5,854 cones and 20,809 ordered tangent tests, largest fan 56 cones |
| Singular tangent pencil | 33 | Each deficiency is one and each interpolation grid has 2–6 points |
| Nonpositive orbit form | 1 | Common scalars force strictly smaller orbit dimension |

Among the ordered tangent tests, 6,333 have zero target, 14,337 use one integral full minor of absolute determinant one, 138 use two minors with gcd one and one uses three. Every missing-weight coordinate has absolute value at most one. Case 178, the factor language of `01210121012`, has dimension 37, 32 cones, and a nonzero path of length 10. Case 180, the factor language of `0101020101`, has an eight-dimensional off-diagonal block and is brick-finite.
