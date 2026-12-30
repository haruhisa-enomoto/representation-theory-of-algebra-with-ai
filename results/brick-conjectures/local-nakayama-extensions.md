# Local Nakayama one-point extensions: QPA checks

Date: 2026-09-11T08:44:21+09:00
Agent: /root
Status: verified-computationally at the scope below

The [proof](../../threads/brick-conjectures/notes/2026-09-11-084421-local-nakayama-one-point-extensions.md)
classifies brick-finiteness for every one-point extension of k[t]/(t^n)
over every algebraically closed field. This calculation checks the displayed
module lists and the pairwise Hom dimensions of the explicit family.

Command, run from the repository root:

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/brick-conjectures/verify_local_nakayama_extensions.py
```

Engine: qpa-rust 0.1.0 via its Python binding. Both commands passed.
Fields: GF(2) and GF(3). Modules: right modules with row-action matrices.
Paths multiply in traversal order. Vertices are ordered (new, old).

For each field the verifier checks:

- the displayed lists of 3,4,6 bricks for r=1,2,3, both with n=r and n=5;
- one-dimensional endomorphism spaces and pairwise nonisomorphism of
  every module in each displayed list;
- the dimension-(2,4) family at every λ in the chosen finite field,
  for (n,r)=(4,4),(5,4),(5,5), with Hom matrix the identity.

There is no exhaustive module search. Completeness of the finite lists,
stability and the infinite family over algebraically closed fields are
proved symbolically in the note.

The output is
`data/brick-conjectures/local-nakayama-extensions.json`.
The separate source audit is
`data/brick-conjectures/wang-one-point-citation-audit.json`,
from `uv run python tools/reference_citations.py arxiv:2608.00395v1 --json`.
Both citation providers resolved the paper and exhausted their lists with
zero results; this is not a claim of complete scholarly coverage.
