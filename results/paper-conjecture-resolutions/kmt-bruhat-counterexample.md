# Computation: KMT 1-Gorenstein Bruhat counterexample

Date: 2026-08-11T00:16:21+09:00
Agent: codex
Status: verified-computationally for arXiv:2501.09447v1; does not address v2

## Question and scope

The computation verifies one counterexample to the first open question in v1 of
Klász--Marczinzik--Thomas, *Auslander regular algebras and Coxeter matrices*,
arXiv:2501.09447v1, TeX lines 775--819.  It reconstructs the same
29-dimensional cyclic Nakayama algebra over `Q`, `GF(2)`, and `GF(5)` and
checks, using right modules, that the algebra

1. has global dimension `7`;
2. is 1-Gorenstein;
3. is not Auslander regular; and
4. in a non-increasing-grade ordering of its simples, has a Coxeter
   factorization `C=P U` with `P` a permutation matrix and `U` upper
   triangular.

The computation has exactly these three field scopes.  The linked
mathematical note proves field independence from the uniserial path-module
calculation.

## Conventions and encoding

- QPA finite-dimensional right modules are used, matching the paper.
- Paths multiply left-to-right.
- The quiver is the oriented cycle
  `1-a1->2-a2->3-a3->4-a4->5-a5->6-a6->1`.
- The four monomial zero-relations are `a1 a2 a3 a4`, `a2 a3 a4 a5`,
  `a3 a4 a5 a6 a1`, and `a5 a6 a1 a2 a3`.
- The resulting Kupisch series is `(4,4,5,6,5,5)`.
- Simples are reordered as `(S2,S6,S1,S3,S4,S5)`, whose grades are
  `(3,1,0,0,0,0)`.
- If `W` is QPA's Cartan matrix, its rows are the dimension vectors of the
  right projectives.  The paper has `omega=W^T`, so its Coxeter convention is
  `C=-W W^{-T}`.
- The v1 source's displayed implication in the introductory definition of
  “admissible” has its indices reversed.  The verifier uses non-increasing
  grade, as stated immediately afterward and used in the paper's main proof
  and worked example.  ArXiv:2501.09447v2 corrects this typo.

## Implementation

- Program:
  `experiments/paper-conjecture-resolutions/verify-kmt-bruhat-counterexample.py`
- Backend: `qpa-rust` 0.1.0 Python binding to the source-faithful Rust QPA
  port; the `qpa` smoke profile passed on 2026-08-11.
- Incidental checkout provenance:
  `d4ffd709c8bbe9e82be2413cd05c5d20c85aaf99`.
- Runtime: CPython 3.12.11 under uv 0.11.28.
- Exact command from the repository root:

```text
UV_CACHE_DIR=/tmp/pcr-uv-cache uv run --no-sync python experiments/paper-conjecture-resolutions/verify-kmt-bruhat-counterexample.py
```

- Seed or nondeterminism: none.

## Output

- Local machine-readable certificate:
  `data/paper-conjecture-resolutions/kmt-bruhat-counterexample.json`
- Certificate verifier:
  `experiments/paper-conjecture-resolutions/verify-kmt-bruhat-counterexample.py`
- Decisive invariants, identically over all three fields:

```text
dim A = 29
gldim A = 7
grades(S1,...,S6) = (0,3,0,0,0,1)
pd(I1,...,I6) = (0,7,0,0,0,6)
I^0(A) is projective
I^1(A) = I4 + I6, with pd I6 = 6
ordered Coxeter left pivots = (6,5,2,3,4,1)
```

The verifier also checks all simple projective resolutions, all eight terms
of the minimal regular injective coresolution, the Cartan convention, the
exact ordered Coxeter matrix, and the displayed factorization `C=P U`.

## Result

The certificate verifies successfully over `Q`, `GF(2)`, and `GF(5)`.
Projectivity of `I^0(A)` proves the 1-Gorenstein hypothesis.  The summand
`I6` of `I^1(A)` has projective dimension `6>1`, so the Auslander condition
fails.  The distinct row pivots give `C=P U`, hence a Bruhat decomposition
with left upper-triangular factor equal to the identity.

## Canonical implications

Together with the field-independent uniserial calculation in the linked note,
this refutes the 1-Gorenstein Bruhat-converse question in
arXiv:2501.09447v1 over every field.  ArXiv:2501.09447v2 replaces that question
by a `2`-Gorenstein acyclic-quiver version.  The witness is cyclic and has
`pd I^1=6`, so it does not address v2, the separate bounded-poset question, or
the later acyclic-algebra results.  See the
[`scope-correction audit`](../../threads/paper-conjecture-resolutions/notes/2026-08-11-155106-kmt-v2-scope-correction.md).
