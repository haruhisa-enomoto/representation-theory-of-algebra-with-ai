# Finite gentle rank-four Boolean decomposition certificates

Date: 2026-09-11T13:24:10.480225+09:00
Agent: /root
Status: verified-computationally over F5

Every wide lattice of the complete 268-presentation finite gentle four-vertex
catalog over F5 has a symmetric Boolean decomposition. Presentations are
considered up to vertex permutation and opposite. The
[proof and scope](../../threads/brick-conjectures/notes/2026-09-11-132410-symmetric-boolean-decompositions-in-rank-four.md) explain why this is a finite theorem and
does not settle the general conjecture.

Inputs are `data/brick-conjectures/gentle-rank-four-completion.json` and, for
generation only, `data/g-fan-classification/rank-four-finite-gentle-gf5.json`.
The [completion manifest](gentle-rank-four-completion.md) and its input
manifest give their regeneration commands. Algebra computations in those
catalogs used qpa-rust 0.1.0, F5, right modules and traversal-order relations.
This calculation adds only finite-poset operations and SAT, using Python
3.12.11 and Z3. Its exact Z3 version is recorded in the certificate.

Generation from the repository root:

```sh
PYTHONPATH=. uv run python experiments/brick-conjectures/find_gentle_rank_four_boolean.py
```

Verification without rerunning the solver:

```sh
PYTHONPATH=. uv run python experiments/brick-conjectures/verify_gentle_rank_four_boolean.py
```

The original complete search was run as
`PYTHONPATH=. uv run python .research-scratch/brick-conjectures/boolean/probe.py`.
Its generator was preserved at the maintained experiment path above; the
witnesses were imported once and verified independently. The verifier checks
partition, Boolean covers and rank offsets, using the reconstructed wide
posets rather than trusting the stored search status. Expected totals:
268 verified cases; 268 B₄, 2,929 B₂ and 1,574 B₀ blocks. A block's list is
ordered by the subset bitmask of its Boolean lattice; entries index the
reconstructed wide list. Search choices may produce other valid decompositions.

Local untracked outputs:

- `data/brick-conjectures/gentle-rank-four-boolean.certificate.json`
- `data/brick-conjectures/gentle-rank-four-boolean.verification.json`

No higher-rank or other-field claim is asserted. This strengthens the
[previous strong Sperner result](gentle-rank-four-sperner.md).
