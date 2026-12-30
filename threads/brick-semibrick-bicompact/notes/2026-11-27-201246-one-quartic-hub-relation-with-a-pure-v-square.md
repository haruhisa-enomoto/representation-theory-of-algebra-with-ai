# A quartic relation with nonzero V² coefficient

Date: 2026-11-27T20:12:46+09:00
Agent: OpenAI Codex, boundary discovery agent

Status: proved/agent over algebraically closed fields of characteristic zero. Let A be any finite-dimensional quotient on the doubled line a:x→y, b:y→x, c:y→z, d:z→y with db=0, and put U=ba,V=cd. If

    U²=α UV+β V²,   β≠0,

then Démonet holds for A, with arbitrary additional relations. If αβ(α²+β)≠0, the universal algebra with just db=0 and this quartic relation is already brick-finite. The result also holds when β=0, α≠0 and Z²=(dc)²=0.

First suppose αβ≠0. Rescale V to obtain U²=UV+λV² with λ=β/α². Multiplication by d gives dV²=0. In particular V³=0. Multiplication on the right by U gives U³=0 because VU=0, and on the right by V gives U²V=UV². Multiplication on the left by U now gives (1+λ)UV²=0. Thus at λ≠−1 the universal algebra has the monic rules

    db=0,   dV²=0,   UV²=0,   U²=UV+λV².

They form a convergent rewriting system over Z[λ]: rewriting the last term strictly reduces the number of b letters even on the same length level, and the other rules are zero reductions. Directly reducing every overlap and inclusion gives the same normal form. There are 30 normal paths, independently of λ. Their multiplication tables have degree at most one in λ. The associated exact rational covering refinement has 27 rays, 50 cones and 177 ordered tangent pairs. For every pair the maximal minors evaluated at a finite list of differentials have gcd of degree zero over Q[λ]. Thus all 30-dimensional fibers are brick-finite, as are their quotients. The family is defined by these four rules also at 0 and −1, where the original presentation may be larger.

When λ=−1, the original universal algebra has dimension 34. The joint left and right kernels of the arrow actions on its rational path basis give the unique two-sided socle line k aU²Vc. In characteristic zero this remains its full bimodule socle after scalar extension. The universal algebra misses (0,−1,1): the integral tangent pencil has codimension one, target dimension six, and interpolation degree one. Its quotient by the socle has a complete fan of 29 rays, 54 chambers and 191 certified tangent pairs. Every nonzero ideal contains the socle line, so every proper quotient is brick-finite. This treats the resonance without any imposed endpoint nilpotency order.

When α=0 the pure-power relation gives a central nilpotent diagonal with components X²,U²,βZ² at x,y,z. The equality at y transports it across a,b and c,d. On every brick its action vanishes. Since β≠0 all bricks factor through the quotient X²=Z²=0, where the full implication is established in [faithful projective at the start of the surviving turn](2026-11-27-201246-faithful-projective-at-the-start-of-the-surviving-turn.md).

Finally if β=0,α≠0, normalize α=1 and suppose Z²=0. The relations imply U²=UV and U²b=0, hence X³=0. This is precisely the 27-path seed at λ=0 in [no faithful endpoint brick in linear overlap pencil](2026-11-27-201246-no-faithful-endpoint-brick-in-linear-overlap-pencil.md). More generally when Z²=0 at the resonance, the 29-path universal algebra has a certified complete fan with 25 rays and 46 cones. The proofs reproduce using [certify_quartic_hub_relation.py](../../../experiments/brick-semibrick-bicompact/multiplicative-basis-hunt/certify_quartic_hub_relation.py), which imports the rational table cross-check from [certify_residual_endpoint_tables.py](../../../experiments/brick-semibrick-bicompact/multiplicative-basis-hunt/certify_residual_endpoint_tables.py) for the 34-dimensional case. For the parameter family the verifier checks all symbolic rewriting overlaps, compares Cartan matrices with QPA at three coefficients, checks the sphere covering, and verifies the required polynomial minors.

The [computation manifest](../../../results/brick-semibrick-bicompact/one-turn-doubled-line.md) gives commands, versions, output counts and checksums.
