# A syzygy orbit that is not τ-rigid: fixed witness

Date: 2026-09-27T14:06:45+09:00
Agent: /root, recording construction and computation by /root/fresh_candidates

## Result and scope

The [constructing-agent proof](../../threads/homological-implications/notes/2026-09-27-140645-counterexample-to-syzygy-orbit-tau-rigidity.md) refutes
Schiffler–Serhiyenko Conjecture 6.9 in arXiv:2211.14580v2.
The 46-dimensional dimer tree algebra consists of two directed five-cycles
sharing an arrow, with its canonical Jacobian relations. The admissible
involution σ exchanges the two branches. The indecomposable syzygy
M=ΩS_4 satisfies dim Hom(M,τ(σM))=1, so M⊕σM is not τ-rigid.
The proof applies over every algebraically closed field of characteristic
other than two, as required in the source. This is a module-theoretic
statement; the individual-syzygy τ-rigidity conjecture is unaffected.

The exact computational scope is F_3, finite-dimensional right modules,
traversal-order path products, source-faithful Python QPA binding
`qpa-rust` 0.1.0. The fixed quiver, cyclic derivatives and module matrices
are specified in the program and certificate. No randomness is used.

## Reproduction and author validation

Program:
[`dimer_syzygy_orbit_counterexample.py`](../../experiments/homological-implications/dimer_syzygy_orbit_counterexample.py).
Generate and check from the repository root:

```bash
uv run python experiments/homological-implications/dimer_syzygy_orbit_counterexample.py --write data/homological-implications/dimer-syzygy-orbit-counterexample.json
uv run python experiments/homological-implications/dimer_syzygy_orbit_counterexample.py data/homological-implications/dimer-syzygy-orbit-counterexample.json
```

Both commands were run successfully by the constructing agent. The exact
certificate reports:

```text
status: PASS
field: F_3
qpa_rust_version: 0.1.0
algebra_dimension: 46
M_is_syzygy_S4: true
N_is_syzygy_S7: true
Hom_M_tau_N: 1
Hom_orbit_tau_orbit: 2
```

The checker constructs the algebra from cyclic derivatives, the two thin
modules and the involution. It checks indecomposability, first-syzygy
identities and the minimal presentation P_6→P_8→N, then computes the
cross Hom to DTr. It performs no representation census. The earlier capped
discovery computation is not a completeness claim or a proof dependency.

Local certificate:
`data/homological-implications/dimer-syzygy-orbit-counterexample.json`.
SHA-256:
`eb9ea346502f11e3921a30c0a74f55f43580e3642b25fba53498de3e59115092`.
The program and manifest are tracked; the certificate is local and untracked.
The all-field argument is preserved separately in the proof note.
No independent audit, lead mathematical recheck or owner checking was
performed.

## Literature-discovery outputs

The initial arXiv query encountered a Semantic Scholar rate limit.
Both providers were subsequently queried successfully through the journal DOI:

```bash
uv run python tools/reference_citations.py doi:10.1016/j.jalgebra.2024.07.027 --provider openalex --json
uv run python tools/reference_citations.py doi:10.1016/j.jalgebra.2024.07.027 --provider semantic-scholar --json
```

The complete outputs are saved as:

- `data/homological-implications/dimer-syzygy-orbit/citations-openalex.json`;
- `data/homological-implications/dimer-syzygy-orbit/citations-semantic-scholar.json`.

OpenAlex returned zero citations and Semantic Scholar one, with completed
pagination. The sole citing paper, Schiffler–Serhiyenko arXiv:2510.07405v2,
was screened by the constructing agent without locating a prior settlement.
The proof note records the exact source conventions and search limits.
These are literature-discovery records, not a priority guarantee.
