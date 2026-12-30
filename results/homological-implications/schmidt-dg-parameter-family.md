# Schmidt compact-DG-module family: integer certificate

Date: 2026-09-27T14:49:43+09:00
Agent: /root, recording construction and computation by /root/paper_candidates

The [constructing-agent proof](../../threads/homological-implications/notes/2026-09-27-144943-counterexample-to-schmidt-compact-dg-finiteness.md)
refutes Schmidt Conjecture 6.1, arXiv:0801.0651v1, over C. For
A=C[x]/(x³), |x|=2, d_A=0, some integer 1≤n≤64 has uncountably
many indecomposable compact right dg modules with
f(M)=dim_C H*RHom_A(M,C)=n, even modulo suspension. Its compact
category has uncountably many Auslander–Reiten components.

The proof is symbolic. The constructing agent's finite computation uses
Python 3.12.11 standard-library exact integer arithmetic to check one
fixed multiplicity vector, the generator counts, parameter blocks and
dimension sums. It performs no algebra/module operations, numerical
approximation or discovery search, and uses no QPA backend.

## Reproduction and finite scope

Program:
[schmidt_dg_parameter_family.py](../../experiments/homological-implications/schmidt_dg_parameter_family.py).

From the repository root:

```bash
uv run python experiments/homological-implications/schmidt_dg_parameter_family.py --write-certificate
uv run python experiments/homological-implications/schmidt_dg_parameter_family.py
```

The author ran generation and checking successfully, passing 19 checks.
The input is the multiplicity word (3,0,0,3,1,0,1) repeated four times.
It gives 64 graded free generators, 105 parameter dimensions after the
specified gauge quotient, and 101 dimensions for the remaining symmetry
group. The mathematical meaning of these integers, derived isomorphism
classification and uncountability conclusion come from the symbolic
proof, not the certificate.

Certificate:
`data/homological-implications/schmidt-dg-parameter-family/certificate.json`.
SHA256: `0a0f151a6bbd949fc251eebabb0084acb3b82d09b19a14df22f173144832090b`.

The exact integer n≤64 is existential; the proof does not give a normal
form for individual indecomposable witnesses. No independent audit,
lead mathematical recheck or owner check was performed.

## Literature outputs

Separate complete provider queries for the original thesis and its
published follow-up are stored at:

- `data/homological-implications/schmidt-compact-dg/citations-thesis.json`
- `data/homological-implications/schmidt-compact-dg/citations-journal.json`

Refresh commands, whose outputs may change as the providers update:

```bash
uv run python tools/reference_citations.py arxiv:0801.0651 --json
uv run python tools/reference_citations.py doi:10.1007/s00209-008-0451-1 --json
```

The thesis query retrieved SS22/22 and OA9/9, merged19; the journal
query retrieved SS8/8 and OA9/9, merged8. The proof note records primary
source screening and its limits. No matching earlier resolution was
found; publication priority is not certified. All data files remain local
and ignored by Git. This manifest and the fixed-vector program are tracked.
