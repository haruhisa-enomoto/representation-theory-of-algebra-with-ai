# Computation: Guo--Igusa general-`k` counterexample

Date: 2026-08-17T00:51:35+09:00
Agent: Codex (GPT-5)
Status: verified-computationally over `GF(2)`, `GF(3)`, and `GF(5)`

## Question and scope

The computation audits the six-dimensional local algebra

```text
A = k<x,y>/(x^2,y^2,yxy)
```

and its unique simple right module `S`.  It verifies the exact module
calculations supporting

```text
2-sub-ddell A = 0 < 2-ddell A
```

over `GF(2)`, `GF(3)`, and `GF(5)`.  The linked mathematical note proves the
zero-valued `2-sub-ddell` certificate uniformly over every field; the stable
second-syzygy obstruction is certified over the three displayed fields.

## Conventions and encoding

- QPA finite-dimensional right modules are used.
- Paths multiply left-to-right.
- The canonical basis is `1,x,y,xy,yx,xyx`.
- The inclusion `S -> A` sends the simple basis vector to `yx`.
- `I=D(A)` denotes the unique indecomposable injective right module.
- QPA's exact `is_nth_syzygy(2)` operation implements its source-faithful
  direct-summand criterion for second syzygies.

## Implementation

- Program:
  `experiments/paper-conjecture-resolutions/verify-guo-igusa-general-k-counterexample.py`
- Backend: `qpa` Python binding to the source-faithful Rust QPA port; the
  `qpa` smoke profile passed before the computation.
- Incidental checkout provenance:
  `d4ffd709c8bbe9e82be2413cd05c5d20c85aaf99`.
- Runtime: CPython 3.12.11 under uv 0.11.28.
- Exact command from the repository root:

```text
UV_CACHE_DIR=/tmp/pcr-qpa-cache uv run python experiments/paper-conjecture-resolutions/verify-guo-igusa-general-k-counterexample.py
```

- Seed or nondeterminism: none.

## Output

- Local machine-readable certificate:
  `data/paper-conjecture-resolutions/guo-igusa-general-k-counterexample.json`
- Certificate verifier:
  `experiments/paper-conjecture-resolutions/verify-guo-igusa-general-k-counterexample.py`
- Expected invariants over each of the three fields:

```text
dim A = 6
S is a first syzygy but not a second syzygy
dim A/(yx) = 5
E(A/(yx)) = D(A)^2 has dimension 12
dim(D(A)^2/(A/(yx))) = 7
Omega D(A) = U^3 with dim U=2
Omega^2 S = U^2 direct-sum V with dim V=3
```

## Result

The verifier passes over all three recorded finite fields.  In particular,
`Omega(D(A)^2)=U^6` is a direct summand of `Omega^2(S^3)`, giving the
length-two zero-valued `2-sub-ddell` certificate, while the unique simple is
not a stable second syzygy.

## Canonical implications

Together with the field-independent sub-derived certificate in the linked
note, this gives three exact field-specific counterexamples and refutes the
general-`k` part of Guo--Igusa Question 5.1(1).
