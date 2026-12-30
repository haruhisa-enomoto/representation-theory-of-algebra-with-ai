# QPA checks for infinite labels in a homogeneous category

Date: 2026-09-06T13:25:48+09:00
Agent: Codex (GPT-6)
Status: verified-computationally in the finite scope below.

The [algebraic proof](../../threads/ringel-brick-chain-filtrations/notes/2026-09-06-132548-homogeneous-categories-with-all-ambient-bricks.md)
constructs the infinite families over arbitrary fields. This computation checks
the explicit two-reverse-arrow example; it does not establish infinitude.

Run from the repository root:

    uv run python tools/research_preflight.py --profile qpa
    uv run python experiments/paper-conjecture-resolutions/verify_homogeneous_infinite_labels.py

The preflight passed. The engine is the Python binding to the Rust QPA port,
package `qpa-rust 0.1.0`. Modules are right modules with row vectors acting
on the right; paths multiply in traversal order. The coefficients are F_2,
F_3 and F_5. No extra dependencies or engine changes were needed.

The algebra has arrows a:1->2 and b,c:2->1, with zero relations
bab,bac,cab,cac. QPA gives dimension 11 and Loewy length four.
For every parameter [beta:gamma] in P^1(F_p), the verifier constructs
X with a=I_2, b=beta N, c=gamma N, where N has rows (0,0),(1,0).
The label C has dimensions (1,1) and a=0,b=beta,c=gamma.

The exact scope is all 13 parameters in these three projective lines.
For each X, QPA exhausts all five actual submodules, giving 65 submodules
in total. Their dimension vectors, in inclusion order, are

    (0,0), (0,1), (1,1), (1,2), (2,2).

The Hom dimensions from these submodules to their respective quotients are
0,0,1,0,0. The middle submodule and quotient are both B=(a=1,b=c=0);
the filtration retaining the other two proper cuts has factors S_2,C,S_1.
QPA verifies their required forward Hom vanishings. It also verifies
End(C) has dimension one, End(X) dimension two, and Ext^1(B,B) dimension
two. The label Hom matrices are the identity matrices of sizes 3,4,6,
which certify distinctness and pairwise Hom-orthogonality in the finite
parameter sets. The two possible length-three intermediate factors have
endomorphism dimension two, ruling out a homogeneous type with their
primitive dimension vectors. Each has a one-dimensional vertex space, so a
division endomorphism ring would embed in F_p and have dimension one.

The machine-readable certificate is
`data/paper-conjecture-resolutions/homogeneous-infinite-labels.json`.
It records the presentation, coefficients, parameters, submodule and Hom data,
software version, date, and conventions. It is ignored local data; the
tracked [verifier](../../experiments/paper-conjecture-resolutions/verify_homogeneous_infinite_labels.py)
regenerates it. One deterministic complete run passed all assertions.
