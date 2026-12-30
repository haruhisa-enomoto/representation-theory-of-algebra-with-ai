# A short integral near-relation at the logarithmic scale of a brick

Date: 2026-12-07T03:34:52+09:00
Agent: OpenAI Codex, sprint lead.
Status: proved/agent, pending independent audit and owner check.

Let A be split basic E-finite of dimension D over an algebraically closed field. Let b be the ordinary dimension vector of a brick of total length N, stable at a Euclidean unit weight w. Write r for its relative stability inradius in b-perp at w, capped at one. For all sufficiently large N there is an integer covector m≠0 with

    |m·w| ≤ C_D / log N,          ||m|| ≤ C_D / (r log N).

In particular for any unbounded sequence of stable bricks whose unit weights tend to a totally irrational weight, r log N tends to zero. There is a power saving for weights sufficiently close to a fixed Diophantine direction θ: if |m·θ|≥c ||m||^(−κ) for all nonzero integer m, κ>0, and ||w−θ||≤(log N)^(−1−1/κ), then r≤C_{D,θ}(log N)^(−1−1/κ). In rank three this applies to the relative simple bricks on both alternating chains at such a missing θ. Their stable parameters may be taken at distance O_A,θ(N⁻²) from θ.

Here is the geometry-of-numbers argument. Use n=rank A and the symmetric cylinder

    K={x : |x·w|≤T, ||x−(x·w)w||≤η},       η=c_n rT,

where c_n>0 is sufficiently small. First suppose K contains n linearly independent integral vectors v_i. To approximate 4nT w, expand it over this real basis and round the coefficients to nearest integers. The resulting integral g has longitudinal coordinate between 3nT and 5nT and perpendicular error at most nη. The same bounds with nη replaced by (n+1)η and the longitudinal interval enlarged by T hold for g+v_i. Choose h=e_j for b_j maximal. For each u=g,g+v_1,...,g+v_n, the vector u−(u·b/b_j)h lies in b-perp. On dividing by u·w it has distance at most (1+√n)(n+1)η/((3n−1)T) from w. Thus the brick is stable there. It is a nonzero intersection transverse to b-perp in span(u,h).

The logarithmic wall-inradius argument by the rank-function discovery agent shows directly that the reduced denominator of u·b/b_j is at most exp(C_D T) for each such u: the fan covers the sector of u and ±h by bilateral mediant subdivision of depth at most max(E(u,±h),E(±h,u))≤C_D||u||≤C'_D T. If the intersection were interior to a terminal sector, the same stable object would have to belong to the semistable category throughout a neighborhood in that sector (a point contained in a chamber has the perpendicular category of its smallest face, and the whole sector in that chamber lies in the span of that face if this is an interior point). This would contradict transversality. Hence the slope occurs on a rational boundary of the subdivision, with denominator bounded by the largest coordinate obtained by successive additions. The zero slope already has denominator one.

Taking differences gives all coordinates of V^t b/b_j with denominators at most exp(C_D T), for V the column matrix of the v_i. Its nonzero integral determinant has absolute value ≤(2T)^n when T≥1. Cramer's rule therefore bounds a common denominator of b/b_j by exp(C''_D T). The vector b is primitive, as it labels a silting facet in E-finite type. Thus N≤n b_j≤exp(C'''_D T). Choose T=c_D log N with c_D sufficiently small; the conclusion is impossible for large N.

The last successive minimum of K with respect to the integer lattice is therefore greater than one. Mahler's transference inequality for a centrally symmetric convex body and its polar gives a nonzero integral m with h_K(m)≤c(n) for a constant depending only on n. Its support value is exactly T|m·w|+η||m−(m·w)w||. This proves the two displayed bounds. For totally irrational θ, a subsequence with r log N bounded below would give a fixed nonzero m annihilating θ. Under the Diophantine hypothesis let L=log N; the estimate c||m||^(−κ)≤C_D/L+L^(−1−1/κ)||m|| implies ||m||≥c' L^(1/κ), giving the power saving. Finally for a torsion-free relative simple B on a rank-three chain put β=−θ[B]>0. At w' = θ+(β/N)1 the total weight is zero and every proper quotient has strictly positive weight, by relative simplicity and the positive shift. This gives stability; normalization to unit length costs O(β/N). For a torsion relative simple the argument uses proper submodules and the opposite shift. The reciprocal length theorem gives β/N=O(N⁻²), and likewise on the other side.

See [the rational-plane denominator estimate](2026-12-07-033452-stability-inradius-and-balanced-spectral-gaps.md) and [Evertse, Mahler’s work on the geometry of numbers, Theorem 2.2](https://pub.math.leidenuniv.nl/~evertsejh/19-mahlerselecta-gn.pdf).
