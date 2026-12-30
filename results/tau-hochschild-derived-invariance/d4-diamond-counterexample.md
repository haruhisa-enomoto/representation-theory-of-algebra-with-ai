# Computation: D4--diamond tau-Hochschild counterexample

Date: 2026-08-06T01:15:03+09:00
Agent: codex
Status: verified-computationally

## Question and scope

This computation verifies the explicit tilting pair used to answer negatively
the finite-global-dimension derived-invariance question for tau-Hochschild
cohomology. It checks the witness over `GF(2)` and `Q`. The extension from
those fields to every field is proved separately in the thread note by
field-independent exact sequences and dimension counts.

## Conventions and encoding

- `H` is the path algebra of `2->1`, `2->3`, `2->4`.
- Modules are right modules, with dimension vectors ordered `1,2,3,4`.
- QPA multiplies paths left-to-right and stores adjacency matrices with sources
  as rows and targets as columns.
- QPA's projective dimension-vector row `i` records
  `dim e_i A e_j` in column `j`.
- Cibils--Lanzilotta--Marcos--Solotar use the opposite path-product notation.
  The verifier performs this convention conversion explicitly when evaluating
  their Corollary 4.10.

## Implementation

- Program: `experiments/tau-hochschild-derived-invariance/verify_counterexample.py`
- Backend: `qpa` Python binding to the source-faithful Rust QPA port,
  package `qpa-rust` version `0.1.0`
- Python: `3.12.11`
- Coefficient fields: `GF(2)` and `Q`
- Nondeterminism: none
- Preflight:
  `UV_CACHE_DIR=/tmp/homological-uv-cache uv run python tools/research_preflight.py --profile qpa`
- Exact verification command:
  `UV_CACHE_DIR=/tmp/homological-uv-cache uv run python experiments/tau-hochschild-derived-invariance/verify_counterexample.py --output data/tau-hochschild-derived-invariance/counterexample.json`

## Output

- Local machine-readable certificate:
  `data/tau-hochschild-derived-invariance/counterexample.json`
- Tracked verifier:
  `experiments/tau-hochschild-derived-invariance/verify_counterexample.py`
- Expected decisive invariants in both fields:
  - `dim H=7`, summand projective dimensions `(0,1,1,1)`;
  - the `4 by 4` matrix `dim Ext^1_H(X_i,X_j)` is zero;
  - `dim End_H(T)=9`, with the four-arrow diamond quiver and one relation;
  - `gldim End_H(T)=2` and its center has dimension one;
  - `dim HH_tau^1(H)=0`, `dim HH_tau^1(End_H(T))=1`.
- The relation is the sum of the two diamond paths over `GF(2)` and their
  difference over `Q`, as expected for a commutativity relation.

## Result

All checks pass in both coefficient fields. The computation verifies the
finite presentations and homological calculations supporting the all-fields
proof; it does not by itself claim scope beyond `GF(2)` and `Q`.

## Canonical implications

The verified witness supports Claim 1 in
`threads/tau-hochschild-derived-invariance/CLAIMS.md`.
