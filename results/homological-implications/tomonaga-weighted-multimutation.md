# Simultaneous mutation on five weighted-Beilinson states

Date: 2026-09-11T16:30:56+09:00
Agent: /root
Status: verified-computationally at the exact F₂ scope below.

All 13 tested simultaneous mutations outside Tomonaga's pd S<2 sufficient
hypothesis have injective approximation maps. Their two-term silting
complexes are therefore tilting modules. This yields no counterexample.
The calculation does not itself verify 2-representation infiniteness of
their endomorphism algebras, which requires all inverse Serre powers.

## Scope

Start with the 24-dimensional weighted Beilinson algebra for weights
(1,1,2), with vertices 0,1,2,3. In traversal convention the arrows are
x_i,y_i:i+1→i (i=0,1,2) and z_i:i+2→i (i=0,1), with relations

    x_(i+1)y_i − y_(i+1)x_i = 0   (i=0,1),
    z_1 x_0 − x_2 z_0 = 0,
    z_1 y_0 − y_2 z_0 = 0.

The five ordered states are this algebra, its left mutation at vertex 0,
and the latter's left mutations at each of vertices 0,1,2. States are
counted with multiplicity, not up to algebra isomorphism. Positions after
each endomorphism construction use QPA's returned vertex order. Host maps
are injective and their basic endomorphism presentations are complete.
QPA's row-composition endomorphism algebra is replaced by its opposite
to restore ordinary composition. All modules are right modules.

For each state, all subsets of sizes two and three are considered: 50
subset-state pairs in total. If P is the chosen projective sum, Q its
complement, and S=top P, Tomonaga's criterion is

    μ_P^−(A) is 2-silting  iff  Ext_A²(S,Q)=0.

QPA computes the full Ext²(S_i,P_j) table and terminal simple resolutions
(all projective dimensions at most two). Eighteen pairs pass the criterion.
Five have pd S<2 and are covered by the source theorem, so no new
approximation is needed. For the other 13, QPA computes a minimal left
add(Q)-approximation f:P→Q₀, its kernel K, cokernel C, and

    dim Hom(C,K) + dim Hom(Q,K).

This is dim Hom(T,T[−1]) for the projective two-term mutation complex T:
its chain maps factor through C⊕Q→K and there are no homotopies in that
degree. Every K is zero.

| Ordered state | Algebra dimension | New tests | Source cases skipped |
|---|---:|---:|---:|
| weighted_112 | 24 | 2 | 1 |
| weighted_112_mut0 | 23 | 3 | 1 |
| weighted_112_mut0_0 | 24 | 2 | 1 |
| weighted_112_mut0_1 | 23 | 3 | 1 |
| weighted_112_mut0_2 | 23 | 3 | 1 |

The source is Ryu Tomonaga, *On silting mutations preserving global
dimension*, [arXiv:2510.26206v2](https://arxiv.org/abs/2510.26206v2),
`source/On_silting_mutations_preserving_global_dimension.tex`,
lines 539–547 and 874–906. The first mutated host has dimension 23;
its simple at position 2 has projective dimension two, Ext² to its own
projective one-dimensional, and Ext² to complementary projectives zero,
matching the earlier symbolic weighted-projective calculation.

## Manifest

Program: `experiments/homological-implications/tomonaga_weighted_multimutation.py`.
Output: `data/homological-implications/tomonaga-weighted-multimutation.jsonl`.
Engine: qpa-rust 0.1.0 through its Python binding.
Python: 3.12.11. Coefficients: F₂. Modules: finite right modules.
Paths: traversal order. No random input or coverage cap is used inside
this explicitly finite stratum.

Regenerate from the repository root:

    env PYTHONPATH=. uv run python experiments/homological-implications/tomonaga_weighted_multimutation.py > data/homological-implications/tomonaga-weighted-multimutation.jsonl

The successful original invocation used the identical calculation body at
`.research-scratch/homological-implications/2026-09-11-fixed-pool-next/multimutation_probe.py`,
with the same `env PYTHONPATH=. uv run python` prefix, and wrote
`multimutation-probe.jsonl` in that scratch directory. It exited zero.
Promotion added only an engine header and completion marker; the algebra
calculation was not repeated merely to add those records. An initial
invocation without PYTHONPATH failed before importing the module helper;
it supplied no mathematical output. A first metadata-packaging attempt
used the import name qpa as a distribution name and failed; the actual
distribution is qpa-rust, as recorded here.

QPA preflight passed before the calculation. Checks include the initial
algebra dimension, terminal simple resolutions, injectivity of host maps,
complete endomorphism presentations and exact final counts. This is one
engine calculation, not independent implementation agreement.

No new claim is promoted from this diagnostic. The separate symbolic
mutation-component theorem is claim 158; Tomonaga's full conjecture and
the freely pivoting resolution goal remain open.
