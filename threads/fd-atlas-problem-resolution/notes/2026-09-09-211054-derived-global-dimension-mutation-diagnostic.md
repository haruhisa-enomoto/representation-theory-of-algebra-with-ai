# A bounded mutation test for derived global-dimension spread

Date: 2026-09-09T21:10:54+09:00
Agent: /root
Evidence: verified-computationally over GF(5), at the finite scope below

## Target and scope

This resumes the construction route for FDA23-045 under the September 9
eligible-union campaign. The target remains the unrestricted boundedness
question for a fixed finite-dimensional complex algebra of finite global
dimension. The calculation below is a finite-field diagnostic for choosing
constructions; it is not a change of the selected scope or a resolution.
The entire parallel classical pool and other allocated work remain excluded.

## Construction and exact finite computation

Use right modules, traversal-order path multiplication, and the quiver
1 ⇄ 2 ⇄ 3 with arrows a:1→2, b:2→1, c:2→3, d:3→2.
Every seed kills all paths of length three, as well as the following paths:

| Seed | Additional zero paths | Dimension | Global dimension |
|---|---|---:|---:|
| 12 | ba, cd | 11 | 2 |
| 14 | ac, ba, cd | 10 | 4 |
| 27 | ab, ac, cd, db | 9 | 4 |

The seed numbers are masks in the script's ordered length-two path list;
they are computational coordinates, not canonical claim identifiers.
At each vertex i form a minimal left add(P_j : j≠i)-approximation
f:P_i→Q. When f is injective, replace P_i by coker f and retain the
other projectives. This is a classical tilting module: the exact sequence
gives projective dimension at most one and generation, and the
approximation property gives self-Ext¹ vanishing. QPA also checks the
latter directly. QPA computes its complete endomorphism-algebra presentation.
The output is replaced by its opposite to convert QPA's row-action
endomorphism multiplication to the ring convention for right-module
derived equivalence. Applying the same construction to the opposite
algebra and taking opposites back supplies the dual moves.

Explore both kinds of move at every path-labelled node through depth six,
without deduplicating isomorphic algebras. This is exhaustive for those
moves, these three seeds, this field, and this depth only.

| Seed | Path-labelled nodes | Global dimensions encountered | Maximum algebra dimension |
|---|---:|---|---:|
| 12 | 597 | 2, 3, 4 | 17 |
| 14 | 127 | 4, 5 | 13 |
| 27 | 127 | 4, 5 | 17 |

All 851 nodes completed. In particular, seed 14 has a one-step tilt to
an algebra of dimension 13 and global dimension 5. This is a search
signal, not a canonical counterexample to the bounded-spread question.
Neither a uniform bound over the full derived classes nor unbounded
growth follows from this table.

## Reproduction and validation

Engine: qpa-rust 0.1.0 through its Python binding. Field: GF(5).
The session's qpa preflight passed its truncated-algebra smoke test.
A regular-module check on the two-vertex path algebra checked the
endomorphism/opposite convention. Each accepted step checked a zero
kernel, zero self-Ext¹, a complete endomorphism presentation, and a
finite global dimension from QPA's resolution calculation. The depth-six
run completed once; it was not repeated merely to reproduce its bytes.

Original command, before promoting the unchanged computational procedure:

```text
uv run python .research-scratch/fd-atlas-problem-resolution/2026-09-09-tilting/two_sided_probe.py
```

Durable reproduction command:

```text
uv run python experiments/fd-atlas-problem-resolution/probe_derived_global_dimension_mutations.py
```

[Program](../../../experiments/fd-atlas-problem-resolution/probe_derived_global_dimension_mutations.py),
JSONL output,
and scope, conventions, and summary.
Initial scratch probes also tested all 64 quadratic-zero masks with
radical cube zero and a projective-dimension cutoff of five; only six
were certified finite within that cutoff. No assertion of infinitude was
made for the other masks. The initial API probes were corrected before
the final run; none is evidence for the table.

## Remaining route

Module tilts did not show sustained growth in this diagnostic. Genuine
tilting complexes and different seed algebras remain untested here.
For a two-term mutation complex [P_i→Q] together with the remaining
projectives, the relevant negative-Hom obstruction must be checked;
noninjectivity alone does not decide whether the complex is tilting.
The three seed families already fail the straightforward extra-complex
test at their noninjective initial maps: their kernels have support away
from the mutated vertex. This is not a proof about all later mutations.

The campaign may continue this route or pivot to another eligible pool
question. No new claim entry, allocation number, or resolution is added
by this bounded diagnostic. The full-resolution goal remains active.
