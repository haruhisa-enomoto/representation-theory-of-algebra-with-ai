# A fixed counterexample to the even-global-dimension QF-1 criterion

Date: 2026-09-27T12:20:35+09:00
Agent: /root/fresh_candidates (construction and computation); /root (manifest)

The constructing agent's exact QPA calculation verifies a single connected
21-dimensional algebra over F_3 with global and dominant dimension 4,
pd tau_4(DA)=3, and an indecomposable module X with dominant and codominant
dimension zero. Morita's criterion implies that the algebra is not QF-1.
This refutes Cruz–Marczinzik Conjecture 4.8, equivalently the implication
(3)=>(1) in Conjecture 4.1, arXiv:2502.08422v2.

The [symbolic proof](../../threads/homological-implications/notes/2026-09-27-122035-counterexample-to-even-dimensional-qf1-conjecture.md) gives the same counterexample over every
field. This broader scope comes from that argument, not from the F_3 run.
Status: proved/agent for the argument, verified-computationally for the
single F_3 instance. No independent mathematical audit or lead proof recheck
was performed, and no owner checking or publication priority is claimed.

## Specification and expected invariants

Modules are finite-dimensional right modules. Paths multiply in traversal
order. The algebra has five vertices and arrows

    u:1->5, v,w:2->4, x:3->2, y:4->1, z:4->3, t:5->2,

with relations

    vy=wz=xv=tw=utv=wyu=0, zx=yut.

The obstruction X has dimension vector (1,0,0,0,1), identity action on u
and zero action on every other arrow. Inputs are fixed and deterministic;
there is no random seed or search range. The verifier checks this witness
only and does not repeat the discovery search.

| Invariant | Expected value |
|---|---|
| Algebra dimension | 21 |
| Global dimension | 4 |
| Dominant dimension | 4 |
| Simple projective dimensions | (3,3,3,4,4) |
| Projective-injective right projectives | P_3, P_4, P_5 |
| Nonzero higher translates of injectives | tau_4 I_4=S_1, tau_4 I_5=S_2 |
| Projective dimension of tau_4(DA) | 3 |
| Endomorphism-ring dimension of X | 1 |
| Projective and injective dimensions of X | 4, 4 |
| Dominant and codominant dimensions of X | 0, 0 |

The JSON additionally records the dimension vectors and finite resolution
multiplicity tables for all simples and projectives, the nonprojective
injectives' resolutions, and each injective's higher translate. The program
compares those tables and module invariants with the certificate.

## Reproduction manifest

- Program: [cruz_marczinzik_qf1_counterexample.py](../../experiments/homological-implications/cruz_marczinzik_qf1_counterexample.py).
- Local certificate: `data/homological-implications/cruz-marczinzik-qf1-counterexample.json`.
- SHA-256: `78587c6d30e94cd01b771a6b2dc999987c2902c9e687830b7c295656bef8dea4`.
- Engine: source-faithful QPA Rust Python, distribution `qpa-rust` 0.1.0.
- Python: 3.12.11.
- System: Linux-6.18.33.2-microsoft-standard-WSL2-x86_64-with-glibc2.35.
- Exact coefficient field: F_3.
- Successful run: 2026-09-27 by /root/fresh_candidates.

From the repository root, generate the certificate with:

```sh
uv run python experiments/homological-implications/cruz_marczinzik_qf1_counterexample.py --write data/homological-implications/cruz-marczinzik-qf1-counterexample.json
```

Check the saved certificate with:

```sh
uv run python experiments/homological-implications/cruz_marczinzik_qf1_counterexample.py data/homological-implications/cruz-marczinzik-qf1-counterexample.json
```

The constructing agent reports the successful check:

```text
PASS: fixed GF(3) witness has dimension 21, global=dominant=4, pd tau_4(DA)=3,
and a brick with dominant=codominant=0 (projective=injective dimension 4).
All recorded finite resolution and translate tables match the certificate.
```

All algebra and module operations use the selected QPA engine. The finite
certificate check is part of construction, not independent verification of
the symbolic proof. Data files are local and untracked; the program and this
manifest permit regeneration from a fresh checkout.

## Source eligibility record

`data/homological-implications/cruz-marczinzik-qf1-citations.json` preserves
the completed two-provider forward-citation query. Semantic Scholar returned
three works and OpenAlex none; the merged works are arXiv:2604.19582,
2508.18398 and 2508.19079. The constructing agent screened their relevant
source passages and found no settlement. Both providers paginated to
completion, which does not guarantee exhaustive citation coverage.
The official arXiv page still listed v2 as latest on 2026-09-27.
The proof note preserves the internal allocation check and source locators.
