# Closure-projector incidence-context audit

Date: 2026-07-15T17:37:15+09:00
Command: `uv run python experiments/op-invariance/closure_projector_incidence_context.py`
Conventions: right-module OP coordinates; zero-based indecomposable bitmasks; F_K={R:jR=K} ordered by subset inclusion and graded by popcount; c,d are the exact quotient/submodule coordinate closures reconstructed from their Boolean extreme-point cells; all matrix ranks are exact over Q
Scope: the fixed loop core 1991 and mixed hereditary-D5 core 519186, reconstructed from the exact Boolean closure cells in the cited fixed-sandwich artifact. This is a mechanism discriminator, not a census.

| case/core | raw states | relative c/d | rank profile | upper zeta c/d | lower zeta c/d | lower Mobius c/d |
|---|---:|---:|---|---:|---:|---:|
| `loop_two_exits`/1991 | 144 | 7/7 | 5:1, 6:3, 7:3 | 0/0 | 2/1 | 0/0 |
| `D5_hereditary`/519186 | 720 | 41/41 | 4:1, 5:5, 6:10, 7:12, 8:9, 9:4 | 0/0 | 8/8 | 8/8 |

The upper-zeta operator is filtered for the descending rank filtration, but both cross corners vanish formally. The lower zeta and its Mobius inverse are external, nonfiltered incidence operators; their displayed exact ranks are still strictly below 7 and 41 on both mandatory controls. Thus none supplies the partial inverse needed for a weak, much less filtered graded, Morita context between the relative closure projectors.

The full exact matrices are stored in the JSON. Their deficiency does not rule out a representation-labelled higher-channel operator; it rules out the canonical unlabelled zeta/Mobius choices.
