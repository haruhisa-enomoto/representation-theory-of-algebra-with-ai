# Endomorphisms and the ranks of the maps in a projective presentation

Date: 2026-11-27T04:00:24+09:00

Agent: Codex, lead

Status: proved/agent, pending independent audit and owner check.

Work with a nonzero finite-dimensional basic algebra A over any field k and finite left modules. Write a_j(M)=dim_k e_jM for its vertex dimensions and N=dim_k M. Let P₁→P₀→M→0 be minimal, let p_i be the multiplicity vector of P_i, and put g=p₀−p₁. Use I_j=D(e_jA) and set

    h_j(x)=max{x·a(L) : L⊆I_j},        q(x)=x·h(x).

These are defined using just finitely many possible submodule vectors, even over finite or imperfect fields. Write δ=a(M)−h(g). For D≥dim_k A there exists c_D>0 valid for all E-finite basic A over all fields such that

    dim_k End_A(M) + Σ_j p₁ⱼ δ_j ≥ c_D N².                    (1)

The dual version uses the minimal injective copresentation and A^op. Here δ_j is exactly the increase in the k-rank at vertex j from the given differential to a map of largest rank between the same two projectives. One differential over k attains all the maxima simultaneously. In particular 0≤δ_j≤a_j(Ω²M). Both the location of the lost rank and the multiplicity of the corresponding projective in P₁ matter in (1).

For any module and any presentation with these terms, the projective pairing gives g·a(L)≤dim Hom(M,L)≤dim Hom(M,I_j) for L⊆I_j. This proves h(g)≤a(M). Since h_j(g)≥g·a(I_j)=a_j(P₀)−a_j(P₁), exactness bounds δ_j by a_j(Ω²M). When A is E-finite, unimodularity gives a two-term presilting complex with class g. Its minimal projective terms are the positive and negative parts of g. Add identity complexes to obtain a map between the original P₁ and P₀. For its cokernel T the trace-of-images formula gives a(T)=h(g) and dim End T=q(g). See [the arbitrary-field positivity and trace formulas](2026-11-27-031433-rigid-modules-in-shrinking-torsion-intervals-over-every-field.md), §5. Since the preceding inequality applies to every map of these projectives, this proves maximality over k without an infinite-field assumption.

Here is a numerical proof of (1). It only needs positivity of q(x) wherever x has a positive coordinate. The cited result establishes this condition under E-finiteness by rational polyhedrality. The ordinary pairing applied to M gives

    dim End M + p₁·δ ≥ q(g) + p₀·δ.                          (2)

When x has all coordinates nonpositive, h(x)=0 and q(x)=0. Otherwise q(x)>0. In particular the two terms on the right are nonnegative.

Fix a positive integer D bounding dim A. We have ‖g‖∞≤DN and N/D≤Σ p₀ⱼ≤N from the projective cover and its kernel. Moreover a_j(M)≥p₀ⱼ, including in the nonsplit case by taking the top at that vertex. Thus p₀·a(M)≥Σ p₀ⱼ²≥N²/D³, since there are at most D simples. Set α=1/(2D³). If ‖h(g)‖₁≤αN, then

    p₀·δ ≥ p₀·a(M)−N‖h(g)‖₁ ≥ αN².

Otherwise put x=g/N. This lies in the compact set given by ‖x‖∞≤D and ‖h(x)‖₁≥α. Every point of that set has some coordinate positive, so q has a positive minimum there when the set is nonempty. Hence q(g)≥cN². For bounded D only finitely many possible functions h occur: n≤D, and each of the finitely many defining vectors for a coordinate belongs to {0,…,D}ⁿ. Taking the least positive constant over all the choices satisfying the positivity condition proves uniformity in the algebra and field.

One may effectively choose a rational c_D solely from D. Enumerate all the possible lists of subsets of the finite boxes (including the zero submodule), and retain only choices for which q is positive whenever some coordinate is positive. This is a semialgebraic decision over the reals. On the finitely many nonempty compact sets above, test successively smaller positive dyadic bounds for q, again by real quantifier elimination. Finiteness and strict positivity prove termination. No assertion about the efficiency of this enumeration is required.

There is a concrete consequence for the one-simple projective generators forced by a hypothetical counterexample. For the modules Y=P_B of [the cut construction](2026-11-27-032122-rigid-modules-free-over-their-endomorphism-rings-at-a-torsion-cut.md), dim End Y≤dim Y. Thus, for N sufficiently large, some vertex j has both p₁ⱼ and δ_j at least a fixed positive multiple of N (depending only on D). In fact a product p₁ⱼδ_j≥c_D N²/(2D) occurs, and p₁ⱼ≤DN, δ_j≤N. The same holds for the dual copresentation at a possibly different vertex. Merely having a nonzero second syzygy is weaker: the estimate requires linear rank loss at a vertex carrying a linear number of first relation generators. Along a subsequence both vertices are fixed. This applies equally to any sequence with dim End(M)=o(N²), including large bricks over an algebraically closed field.

Consequently an algebra satisfies Demonet if for its indecomposable ordinary rigid modules free over their endomorphism rings with dim End(Y)≤dim Y and arbitrarily large dimension, the smaller of the projective and dual sums in (1) is o((dim Y)²). In this criterion either sum may be replaced by its upper bound using a(Ω²Y) or the dual cosyzygy. The assertion also applies if no such modules occur in arbitrarily large dimension. The test does not show that either sum is small in general.
