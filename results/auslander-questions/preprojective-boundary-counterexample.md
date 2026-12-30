# Finite certificate for the preprojective-boundary counterexample

Date: 2026-09-09T22:39:57+09:00
Agent: /root

Status: verified-computationally over Q and F_5 for the finite objects and
invariants below. The unrestricted counterexample over C is proved/agent
in the [mathematical note](../../threads/auslander-questions/notes/2026-09-09-223957-successor-closed-preprojectives-need-not-be-strong.md).

The algebra is A=B[I_2²], where B is the Kronecker algebra 1⇉2 and
I_2 is its preinjective of dimension (3,2). The note supplies the explicit
bound quiver and proves that A satisfies the global no-irreducible-map
hypothesis of AUS-051 but has a nonstrong member of P_1.

## Commands and artifacts

Run from the repository root with the project's uv environment:

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/auslander-questions/verify_preprojective_boundary_counterexample.py --output data/auslander-questions/preprojective-boundary/certificate.json
uv run python experiments/auslander-questions/verify_preprojective_boundary_counterexample.py --verify data/auslander-questions/preprojective-boundary/certificate.json
```

The session preflight passed. Generation and verification both completed
successfully over both fields. The verifier loads the saved module
matrices, checks the quotient relations through QPA's checked constructor,
and verifies their isomorphism with the independently reconstructed
almost split cokernel. It also compares every recorded finite invariant.
The JSON records the presentation, field, engine version, witness matrices,
completion status and invariant data. Generation checkpoints each completed
field and writes an explicit incomplete status on an exception.

- Program: [verify_preprojective_boundary_counterexample.py](../../experiments/auslander-questions/verify_preprojective_boundary_counterexample.py).
- Data: `data/auslander-questions/preprojective-boundary/certificate.json`.
- Engine: `qpa-rust 0.1.0`, through its Python `qpa` binding.
- Fields: exact Q and the prime field F_5.
- Modules: right modules, row-action arrow matrices, vertices ordered 0,1,2.
- Paths: multiplication in traversal order.
- Endomorphisms: the ordinary End_A(T) is the opposite of QPA's
  row-composition endomorphism presentation used in this calculation.

## Verified finite statements

Write P_0 for the new projective, X=I_2, T=P_0⊕I_2⊕I_3 and M
for the cokernel of the minimal left almost split map starting at X.
Both exact field runs verify:

| Object or invariant | Result |
|---|---|
| dim A; global dimension | 15; 2 |
| dim P_0 | (1,6,4) |
| pd T; dim Ext¹_A(T,T) | 1; 0 |
| Hom-dimension matrix of (P_0,I_2,I_3) | ((1,0,0),(2,1,0),(4,2,1)) |
| dim ordinary End_A(T); global dimension | 11; 1 |
| Projectives of ordinary End_A(T) | (1,2,4), (0,1,2), (0,0,1) |
| Almost split middle term starting at X | P_0²⊕I_1², dimension (2,16,10) |
| dim M; dim End_A(M) | (2,13,8); 1 |
| Top of M | (2,1,0) |
| Old restriction of M | I_2³⊕I_1² |

The old restriction is an actual submodule of M with dimension
(0,13,8). Its image in the old simple quotient of top M is nonzero.
The mathematical note proves that its indecomposable summands belong
to P_∞, that M belongs to P_1, and that all partition-preprojectives
are closed under irreducible successors. No finite census is claimed
for these infinite-scope assertions.

## Execution corrections

Development runs exposed two Python API-call errors and an incompatible
finite-field text serialization. These were corrected using the binding's
actual Hom-basis API, common QuiverAlgebra constructor and scalar
representatives; the final generation and replay commands above passed.
An explicit tilting-completion call was unnecessary: projective dimension,
Ext vanishing and the three distinct brick summands already check the
hypotheses of the tilting criterion used in the proof.

A separate disposable probe tried to calculate much deeper irreducible
successors and failed on an approximately 180 GB allocation request.
It was stopped by that terminal failure and was not rerun. Neither its
partial output nor any successor-depth extrapolation enters this
certificate or the global proof.
