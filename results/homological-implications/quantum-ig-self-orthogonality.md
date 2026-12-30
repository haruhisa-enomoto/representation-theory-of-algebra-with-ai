# Quantum Iwanaga–Gorenstein self-orthogonality counterexample

Date: 2026-09-11T11:04:23+09:00
Agent: /root
Status: verified-computationally over Q in the exact finite scope below.
The all-degree counterexample is proved/agent in the linked note.

The [proof](../../threads/homological-implications/notes/2026-09-11-110423-iwanaga-gorenstein-self-orthogonality-counterexample.md)
constructs B=End_S(S⊕C) for the quantum exterior algebra at q=2,t=1,
and its one-dimensional right simple L at the C vertex. B has dimension
ten and two simple modules. Both regular injective dimensions are exactly
two. The complete symbolic proof establishes Ext_B^{>0}(L,L)=0 and
pd_B L=∞; finite Ext checks alone do not establish either assertion.

## Engine, conventions and exact commands

Engine: qpa-rust 0.1.0, reached through its Python binding `import qpa`.
Field: Q, exact rational arithmetic. Modules are right modules with row
matrices; paths multiply in traversal order. Paper-left S-modules are
encoded as right S^op-modules. The QPA native endomorphism presentation
is used, and the proof's anti-duality covers either endomorphism
multiplication convention. No GAP process is used.

The session preflight passed:

```bash
uv run python tools/research_preflight.py --profile qpa
```

Build from the four-dimensional quantum exterior construction, then reload
the frozen presentation and simple-module matrices independently:

```bash
uv run python experiments/homological-implications/quantum_full_rank_counterexamples.py --ig --build > data/homological-implications/quantum-ig-self-orthogonality-build-verification.json
uv run python experiments/homological-implications/quantum_full_rank_counterexamples.py --ig > data/homological-implications/quantum-ig-self-orthogonality-verification.json
```

Both completed successfully. The existing B and Gamma full-rank
verification also passed after extracting the common base construction:

```bash
uv run python experiments/homological-implications/quantum_full_rank_counterexamples.py
```

## Certificate and checked scope

- Frozen input certificate:
  complete quiver, rational relations and L matrices, field and parameter
  choices, provenance and expected finite invariants.
- Build verification.
- Frozen-input verification.

Each verification output includes the modules and matrices of the complete
minimal projective resolutions of the indecomposable injectives over B
and its engine-constructed opposite. Their projective dimensions are
0 and 2 on both sides. The nonprojective injective has dimension vector
(2,2) and projective terms (4,2), (4,2), (2,2); the final differential
has zero kernel. Thus injective dimension two is an exact finite result.

Writing X=Ω²L, the finite Ext checks give:

| Pair | Degree 1 | Degree 2 | Degrees 3–12 |
|---|---:|---:|---:|
| (L,L) | 0 | 0 | all 0 |
| (L,B) | 0 | 1 | all 0 |
| (X,X) | 1 | 0 | all 0 |
| (X,B) | 0 | 0 | all 0 |

The first twelve syzygies of each of L and X have dimension vector (2,1)
and are nonprojective. The proof supplies the formula for every syzygy,
the all-degree Ext calculation, and the general field/parameter scope.
The [independent mathematical audit](../../threads/homological-implications/notes/2026-09-11-110423-iwanaga-gorenstein-independent-audit.md)
does not depend on the computation.

## Forward-citation records

The commands were:

```bash
uv run python tools/reference_citations.py 2301.13498 --json
uv run python tools/reference_citations.py 2303.10433 --json
```

The second command was repeated after an HTTP 429. Preserved outputs:

- Enomoto source: complete provider pagination, seven citing works.
- Marczinzik source: initial incomplete attempt.
- Marczinzik source: complete retry, one citing work.

The proof note records the inspection of these leads and the exact
conjecture match. Complete provider pagination is not exhaustive scholarly
coverage and does not certify publication novelty. These six data files
are ignored research artifacts and are named here for handoff.
