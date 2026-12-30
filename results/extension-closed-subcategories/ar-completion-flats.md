# Completion flats: full D₃ middle-term reconstruction

Date: 2026-09-16T09:42:22+09:00
Agent: /root
Status: verified-computationally for the graph calculations and QPA oracle
scopes below; the necessary completion criterion is proved/agent.

This report assumes familiarity with AR quivers and short exact sequences.
The [proof](../../threads/extension-closed-subcategories/notes/2026-09-16-093138-completion-flats-detect-saturated-defect-ranks.md)
shows that an exact sequence `0→U→E→V→0` has two further exact sequences:

```text
0→E→V⊕I(U)→ΣU→0,            0→ΩV→U⊕P(V)→E→0.
```

Here I(U) is the injective envelope, ΣU its cokernel, P(V) the projective
cover and ΩV its kernel. Their defect zero sets must pass the previously
proved AR quotient-flat test. Their defects equal the complements of the
original defect in its Ext and stable-Hom bounds. This tests positive
defect ranks and requires neither standardness nor self-injectivity.

## Complete calculation on the D₃ graph

The AR-only calculation covers all 48²=2,304 ordered pairs of
indecomposable end terms. It enumerates the complete bounded necessary
middle-term candidate set, applies the original flat test, and applies
both completion tests to every candidate in an ambiguous flat.

| Stage | Result |
|---|---:|
| Necessary Hom/Ext and quotient-hammock candidates | 4,984 |
| Candidates rejected because the original zero set is not flat | 70 |
| Original flat zero sets | 4,909 |
| Flats initially having two candidates | 5 |
| Additional candidates rejected by completion tests | 5 |
| Flats still ambiguous | 0 |

All 4,909 flats have positive counting polynomial at q=4. Consequently
the support-existence theorem and the singleton test certify exactly
4,909 ordered (U,V,E) entries over F₄, including 2,304 split entries.
The sum of the extension-class counts is 16,074. These are counts with
fixed endpoints, not numbers of middle modules across different pairs
or automorphism orbits.

Every flat also occurs over any infinite split-field realization of this
same marked graph, giving the same 4,909 middle entries there. This is
a conclusion for this particular graph using the agent-proved criterion;
it is not a general completeness theorem for completion tests.

The five ambiguous pairs are (11,16), (12,17), (16,18), (17,11), and
(18,12), in the catalog indexing below. Each has Ext¹(V,U) of dimension
4 and both self-Ext dimensions equal to 2. Thus rigidity does not settle
these cases. For (12,17), the two candidates P₀⊕M₄₂ and P₀⊕M₁₅ have
the same defect support, but the first violates the positive completion's
flat condition. The proof note states the explicit quotient-dimension
equality that certifies impossibility. The surviving flat has counting
polynomial `q²(q−1)(q−2)`, hence 96 classes over F₄.

## Algebra inputs and independent pair calculation

Use right modules, row-action matrices and traversal-order path products.
The vertices are 0,1,2, with a loop a at 0 and arrows
`b₀:0→1`, `b₁:1→2`, `b₂:2→0`.

The standard D(3)' presentation has relations

```text
a²=b₀b₁b₂,       b₂b₀=0,       b₁b₂ab₀b₁=0.
```

The nonstandard D(3) presentation in characteristic 2 has relations

```text
a²=b₀b₁b₂,       b₂b₀=b₂ab₀,
b₀b₁b₂ab₀=0,    b₁b₂ab₀b₁=0,    b₂ab₀b₁b₂=0.
```

Both have dimension 18. The definitions and nonstandard designation are
from Holm–Skowroński, *Derived equivalence classification of symmetric
algebras of domestic type*, arXiv math/0511227v1, §5; local source
`references/items/arxiv/math-0511227v1/source/arxiv-source.tex`, lines
1143–1155 and 1207–1224. The designation is that of the algebraically
closed realization; the oracle uses the displayed split F₄ forms.

QPA knitting exhausts 48 indecomposables for each form. Actual almost
split sequences supply the marked theta/tau matrices; the two graphs and
all QPA Hom dimensions agree under the deterministic knitting labels.
For the single prescribed pair U=M₁₂, V=M₁₇, QPA independently builds
every extension class by pushing out the syzygy sequence and decomposes
the resulting middle. It enumerates 85 nonzero projective-coordinate
representatives, weighting each by 3, plus the split class. Multiplying
an extension class by a nonzero scalar preserves its middle isomorphism
class. Thus this checks all 256 classes, yielding nine middle types,
including the split type, in each form. The complete class-count tables
for this pair agree with the AR prediction.

**Verification scope:** the AR calculation is complete for all 2,304
pairs. The independent direct QPA extension enumeration covers only
(12,17), in both presentations; a full QPA extension table for every
D₃ pair was not computed.

## Reproduction and manifest

The backend is the source-faithful QPA Rust port, Python package qpa-rust
0.1.0. The qpa preflight passed. QPA handles the algebra and module
operations; prediction uses exact integers and the finite AR library only.

Generate both input graphs and the prescribed-pair oracles:

```bash
uv run python experiments/extension-closed-subcategories/d3_completion_input.py
```

The input is `data/extension-closed-subcategories/d3-completion-input.json`,
SHA-256 `3251bbf74c4d90cc97aa0bfe17185f025d213b763c49eeb271d1eb061190774f`.
The saved input was first generated during exploration; the finalized
generator reproduced it exactly after sorting the oracle middle records.

Run the complete prediction:

```bash
uv run python experiments/extension-closed-subcategories/ar_defect_flats.py --input data/extension-closed-subcategories/d3-completion-input.json --out data/extension-closed-subcategories/ar-completion-flats.json --completions --prediction-only --candidate-flats --checkpoint .research-scratch/extension-closed-subcategories/2026-09-16-higher-ranks/candidate-checkpoint.json
```

The output is `data/extension-closed-subcategories/ar-completion-flats.json`,
SHA-256 `ae13ffe22767e274364b5dd9aaebea8ecbb882382a92b3746191a962b0a9ca1d`.
Its finite-field counts sum to q^(dim Ext) for every pair. Prediction
reconstructs H from AR ladders, checks HB=I, and compares H with the
saved QPA values. It takes only theta/tau as categorical input, and q
for finite-field counts. QPA modules and oracle middles enter only the
subsequent checks.

The candidate-flat option is complete: every realized flat has a middle
in the necessary candidate universe. Over an infinite split realization
these are all flats; over a finite field any omitted flat has count zero,
so the same descending counting recurrence remains exact on the retained
poset. The proof note supplies this justification. For 768 pairs completed
by the separate NextClosure enumeration, the two methods agreed on all
flats, polynomials, candidates and rejections. Both versions also reproduce
the complete earlier D₂ oracle tables over F₂ and F₄.

Verify the explicit obstruction without searching the pair space:

```bash
uv run python experiments/extension-closed-subcategories/verify_completion_witness.py
```

This verifies both forms' ladder Hom values, the envelope and cokernel,
the common original zero set, the completion's flat violation, and its
agreement with the saved QPA pair counts. It passed. The graph verifier
and direct pushout oracle are different mathematical constructions using
the same source-faithful QPA backend for module operations; no independent
QPA implementation is asserted.

Quotient caches are bounded, and the prediction checkpoints each completed
source row. The resumed final computation used about 50 MB before output
serialization. General AR-only reconstruction outside the decided graphs
and prior rigid/approximation criteria remains open.
