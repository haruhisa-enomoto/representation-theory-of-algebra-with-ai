# Simple-family updates on preserved cover tables

Date: 2026-10-09T23:01:58+09:00
Agent: Codex /root
Status: verified-computationally for the finite inputs below.

The [mathematical note](../../threads/extension-closed-subcategories/notes/2026-10-09-230158-simple-exchange-and-symmetric-cover-labels.md)
proves the update from cuts incident to the added block, the protection of
short old simples, and the D₄ counterexample to an equivariant single-simple
label. Its proof of the D₄ witness is valid over algebraically closed fields;
the numerical checks here are not an extrapolation to those fields.

For every one of the 2,841 preserved covers, the incident-cut update agrees
with recomputing the full upper simple family from actual indecomposable
middle entries. Every shortest added module is upper-simple, and every old
simple that disappears has length greater than the minimum added length.

| Input | Field | Covers | One shortest label | Two shortest labels | Largest number of lost old simples |
| --- | --- | ---: | ---: | ---: | ---: |
| k[x]/(x⁴) | F₅ | 2 | 2 | 0 | 1 |
| inward A₃ | F₅ | 76 | 76 | 0 | 2 |
| two-cycle, all length-three paths zero | F₅ | 60 | 60 | 0 | 2 |
| inward D₄ | F₂ | 1167 | 1164 | 3 | 4 |
| standard D₂ | F₂ | 384 | 384 | 0 | 5 |
| nonstandard D₂ | F₂ | 384 | 384 | 0 | 5 |
| standard D₂ | F₄ | 384 | 384 | 0 | 5 |
| nonstandard D₂ | F₄ | 384 | 384 | 0 | 5 |

## Reproduction and evidence scope

Run from repository root:

```text
uv run python experiments/extension-closed-subcategories/cover_simple_exchange.py
uv run python experiments/extension-closed-subcategories/verify_d4_cover_labels.py
```

Backend: Python 3.12.11 integer/set postprocessing, with no new QPA module
operation. Inputs are the complete actual-extension tables and the complete
cover lists documented in the [SCC mutation report](cover-mutation-scc.md).
All inputs are deterministic; there is no cutoff or random seed. Input
SHA-256 hashes, the Python version, every lower and upper support, lost and
added simple masks, minimum length and shortest-label list are in the output.

Input paths:

- `data/enomoto-questions/eno011-extension-check.json`;
- `data/extension-closed-subcategories/d2-extension-tables.json`;
- `data/extension-closed-subcategories/cover-mutation-scc.json`.

Output: `data/extension-closed-subcategories/cover-simple-exchange.json`.
This is local and untracked. The tracked programs and expected counts here
give the regeneration contract if it is unavailable. The input reports
preserve their own generation commands and original backend conventions.

The small verifier checks only the selected D₄ witness: lower mask 716,
upper mask 4076, shortest labels 10 and 11, in the original zero-based
module indexing. These are the modules T_ac and T_ab in the proof. It
checks that both supports are closed, that each of the four added objects
generates the upper support over the lower one, and that the two shortest
objects have no actual binary cut inside the upper support. It performs
four closures on the preserved table, not a new search through supports.
This is finite certificate validation, not an independent module backend.
