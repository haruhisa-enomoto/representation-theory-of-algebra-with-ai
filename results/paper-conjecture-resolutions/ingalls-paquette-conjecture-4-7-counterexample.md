# Computation: Ingalls--Paquette Conjecture 4.7 counterexample

Date: 2026-08-09T23:10:58+09:00
Agent: codex
Status: verified-computationally

## Question and scope

The computation verifies one exact counterexample candidate to Conjecture 4.7
of Ingalls--Paquette, *Homological behavior of idempotent subalgebras and Ext
algebras*, arXiv:1703.08725v2, source lines 253--261, over each of `Q`, `GF(2)`,
and `GF(5)`.

It checks the four-vertex algebra

```text
A=k(1-a1->2-a2->3-a3->4-a4->1)/(a1 a2, a2 a3 a4)
```

and `e=e1+e3+e4`.  The computation has exactly these three coefficient-field
scopes.  The linked mathematical note proves field independence directly from
the monomial projective resolutions.

## Conventions and encoding

- QPA finite-dimensional right modules are used, matching the paper.
- Paths multiply left-to-right: `a1*a2` traverses `a1` and then `a2`.
- Certificate vertex numbers are mathematical one-based indices; Python list
  positions are zero-based only inside the verifier.
- `Gamma=(1-e)A(1-e)` retains vertex `2`.
- The selected Yoneda module is `S_e=S1+S3+S4`.
- Pairwise degree-`d` Ext is computed by QPA dimension shifting as
  `Ext^1(Omega^(d-1) S_i,S_j)`.
- QPA's `ext_algebra_generators(5)` computes Ext bases, all lower-degree
  Yoneda products, and complements modulo the product span.  Equality between
  its positive-degree dimensions and generator counts therefore certifies
  that all positive products have zero span in this example.

## Implementation

- Program:
  `experiments/paper-conjecture-resolutions/verify-ingalls-paquette-conjecture-4-7-counterexample.py`
- Backend: `qpa` Python binding to the source-faithful Rust QPA port; the
  required Python-QPA smoke profile passed on 2026-08-09.
- Incidental checkout provenance:
  `d4ffd709c8bbe9e82be2413cd05c5d20c85aaf99`.
- Runtime: CPython 3.12.11 under uv 0.11.28.
- Exact command from the repository root:

```text
UV_CACHE_DIR=.research-scratch/paper-conjecture-resolutions/uv-cache uv run --no-sync python experiments/paper-conjecture-resolutions/verify-ingalls-paquette-conjecture-4-7-counterexample.py
```

- Seed or nondeterminism: none.

## Output

- Local machine-readable certificate:
  `data/paper-conjecture-resolutions/ingalls-paquette-conjecture-4-7-counterexample.json`
- Certificate verifier:
  `experiments/paper-conjecture-resolutions/verify-ingalls-paquette-conjecture-4-7-counterexample.py`
- Expected invariants, identically over all three fields:

```text
dim A = 12
gldim A = 3
gldim Gamma = 0
projective dimensions of (S1,S2,S3,S4) = (3,2,1,1)
Yoneda dimensions through degree 5 = (3,2,1,1,0,0)
Yoneda minimal-generator counts through degree 5 = (3,2,1,1,0,0)
gldim Y(e) = infinity
```

The verifier also checks that the sandwiched corner on vertices `2,4` is the
four-dimensional radical-square-zero two-cycle, as required for compatibility
with Klapproth's later stronger-hypothesis theorem.

## Result

The certificate verifies successfully over `Q`, `GF(2)`, and `GF(5)`.  In
particular, QPA finds a minimal degree-three self-extension generator of `S1`.
The resulting Yoneda algebra is the seven-dimensional radical-square-zero
algebra with that loop, and QPA returns infinite global dimension.

## Canonical implications

Together with the field-independent resolution proof in the linked note, this
certifies a counterexample over every field and refutes Ingalls--Paquette
Conjecture 4.7.
