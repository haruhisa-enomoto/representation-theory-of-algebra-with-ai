# A single integral weight decreases on all Auslander–Reiten steps with a monic presentation and no maps to the regular module

Date: 2026-12-07T03:34:52+09:00
Agent: OpenAI Codex, Auslander–Reiten discovery agent.
Status: proved/agent, pending independent audit and owner check.

Let A be a basic finite-dimensional E-finite algebra over any field and let C_ij=dim_k e_iAe_j. Put d(X)_i=dim_k e_iX, including nonsplit simples with their actual k-dimensions. There are an integral weight w, a constant c>0 and an integer L with these properties:

* If a nonzero finite module X has pd_A X≤1 and Hom_A(X,A)=0, then
      w·(d(X)−d(τX)) ≥ c dim_k X .
* Every sequence X, τX, …, τ^{s−1}X consisting entirely of nonzero modules satisfying these two conditions has s≤L. No rigidity or indecomposability is required.
* The constants c,L and an upper bound on the norm of w can be chosen uniformly among basic E-finite algebras of dimension at most D, even when the field varies.

Define the closed rational polyhedral cone K by g·d(S)≤0 on submodules S of A, and g·d(Q)≥0 on quotients Q of DA. Only finitely many vectors occur. This cone is pointed: the vectors d(S) of successive submodules in a composition series of A span all coordinate directions by differences. In particular the linear functional l(g)=−Σ_S g·d(S), summed over these chain submodules, is strictly positive on every nonzero g in K. When K=0 there is nothing to prove.

For integral g in K take its two-term presilting U with projective class g, M=H⁰U and N=H⁻¹νU. The support formulas give
    hom(M,A)=max_{S⊂A} g·d(S)=0,
    hom(DA,N)=max_{Q quotient of DA} −g·d(Q)=0.
The latter means that the differential of U is injective. Indeed the Nakayama equivalence identifies its kernel after applying Hom(DA,−) to νU with its original kernel after applying Hom(A,−). In particular there are no shifted projective summands in a minimal representative. The former vanishing gives surjectivity of the differential of νU, by dualizing Hom_A(U,A). Consequently d(M)=Cg, d(N)=−Cᵗg. Its ordinary projective Euler pairing q(g)=gᵗCg equals dim_k End_A(M) since M is rigid and U is its resolution. The quadratic homotopy-endomorphism bound of Claim 16 (Nov 27 17:16:47 note), applied to this resolution, gives q(g)≥a_D||g||². By homogeneity and rational density this holds on every point of K. No nonsplit residue-degree factor is omitted: g counts copies of the primitive projectives, whereas C and d count vector-space dimensions over k.

The compact convex slice H={g∈K:l(g)=1} therefore has a strictly positive minimum μ of q. At a minimizer z the right derivative along the segment towards any x∈H is nonnegative. Thus
    zᵗ(C+Cᵗ)x ≥ 2μ.
Compactness permits replacing z by a nearby rational vector and then multiplying by its positive common denominator, to get an integral w and η>0 such that wᵗ(C+Cᵗ)x≥η||x|| for every x∈K.

For an arbitrary module X of the stated kind take its minimal presentation of class g. The ordinary presentation identity g·d(Z)=hom(X,Z)−hom(Z,τX) and Hom(X,A)=0 give g·d(S)≤0 for every S⊂A. Since pd X≤1, Hom(DA,τX)=0 by the same Nakayama argument; hence g·d(Q)≥0 for every Q quotient of DA. We have g∈K and d(X)=Cg, d(τX)=−Cᵗg. In particular |X|≤c'_D||g||, proving the first conclusion. Its dual holds for inverse Auslander–Reiten steps of modules Y of id≤1 with Hom(DA,Y)=0.

For consecutive good steps the classes satisfy Cg_{i+1}=−Cᵗg_i. It follows without any nonsingularity assumption on C that q(g_i)=q(g_{i+1}), using g_{i+1}ᵗCg_{i+1}=−g_iᵗCg_{i+1}=g_iᵗCᵗg_i. Denote this common positive value by h. On K we have a_D||g_i||²≤h≤||C|| ||g_i||². Thus each step decreases w·d(X_i) by at least η√(h/||C||). Both endpoint weights w·d(X_0),w·d(τX_{s−1}) have absolute values ≤||w|| ||C||√(h/a_D), using the formulas with the first and last class, respectively. Telescoping bounds s as claimed. Uniformity follows from the finite set of integer matrices C and of lists of submodule and quotient vectors bounded coordinatewise by D, which give only finitely many possible cones K and forms q. One can choose the same certificate (w,η) for each such pair (C,K).

In particular any sequence of arbitrarily long finite segments of nonzero translates satisfying the two homological conditions certifies E-infinitude. A quotient-minimal E-finite counterexample has both ends faithful on every sufficiently large τ-rigid pair as in Claim 132 and its cofinite-faithfulness refinements. Therefore these large rays cannot propagate through arbitrarily many further τ-rigid steps. At an exit where the next module still has no maps to A, its projective dimension must be at least two if it continues in the good region as far as the stopping bound would permit. The estimate does not itself force such long strings.

## Uniform proportional failures on arbitrary Auslander–Reiten segments

For every D there exist ε_D>0 and a positive integer s_D such that every segment M_0,...,M_{s_D−1} of nonzero consecutive indecomposable Auslander–Reiten translates in mod A, for any E-finite basic A of dimension at most D, has an index i with
    dim Ω²M_i + dim Hom_A(M_i,A) ≥ ε_D dim M_i.
Dually for the inverse translation one uses the second cosyzygy and Hom_A(DA,M_i). The claim concerns both nonperiodic and periodic components.

In fact use g_i for the minimal projective index of M_i, k_i=d(Ω² M_i), and l_i for the dimension vector of D Hom_A(M_i,A). In general including the last member, one has
    d(M_i)=Cg_i+k_i,              d(τM_i)=−Cᵗg_i+l_i,
where τ of a projective summand is zero. On a submodule S⊂A the positive part of g_i·d(S) is at most hom(M_i,A). On a quotient Q of DA the negative part of g_i·d(Q) is at most hom(DA,τM_i)=dim Ω²M_i, by the Nakayama equivalence on the terms. Also the dimensions of τM_i and M_i are comparable by constants depending only on D as long as both are consecutive nonzero indecomposables: the two-term construction bounds |τM|≤D²|M| (the terms of the projective presentation have multiplicities at most |M| and D|M|), and similarly for τ⁻, using τ⁻τM≅M for nonprojective indecomposables.

Otherwise for a segment of some fixed length s let the maximum relative defect tend to zero in a sequence of examples. Fix the rank, C and K after taking a subsequence; fixing the actual two finite lists defining K as well is possible by the dimension bound. Divide the indices by |M_0|. The elementary two-term estimates bound them, and the dimensions of M_i/|M_0| are bounded away from zero for each fixed i in the segment. After taking limits we get x_i∈K with Cx_i≠0 and Cx_{i+1}=−Cᵗx_i. The quadratic invariance and telescoping proof above bounds the number of such real vectors by the same L_D. Taking s_D>L_D yields the desired uniform relative defect threshold by contradiction.

An alternative global bound holds even without requiring consecutive modules. Distance from g to the fixed polyhedral K is at most a constant times the positive violations of its finite defining inequalities (Hoffman's error bound for linear inequalities). Thus the same fixed w and constants c,C give
    w·(d(M)−d(τM)) ≥ c |M| − C (dim Ω²M + dim Hom_A(M,A))
for every finite M. Indeed project g to K, apply the linear descent there, and absorb the projection error and the two displayed dimension-vector corrections. This yields a lower bound on total defects over any finite string by summing and retaining the two endpoint weights.

## A direct certificate independent of E-finiteness

The regular and coregular module tests determine a finite rational quadratic test for this obstruction, applicable without assuming E-finiteness. For any nonzero covered integral g∈K the presentation is monic and q(g)=dim End_A(M_g)>0 by the proof above. If q fails strict positivity anywhere on K off zero, some nonzero integral g∈K has q(g)≤0, hence is a missing weight. Indeed a negative point gives a rational one by density. If q is nonnegative on K and vanishes at x≠0, take the minimal face F of K containing x. In the rational linear span W of F the form is nonnegative on a neighborhood of x; differentiating at x shows that x is in the radical of the restriction q|W. This radical is defined over the rationals, and its intersection with the relative interior of F contains a nonzero rational point. Scaling gives the asserted weight.

If q is strictly positive on K off zero, it already has a positive lower bound times ||g||² on K by compactness, and the stopping weight, finite numerical chain bound and all defect estimates above follow for every module without any E-finiteness hypothesis. Thus any algebra admitting arbitrarily long Auslander–Reiten strings with uniformly vanishing relative errors in the sense above admits an integral hole directly from its Cartan matrix and the regular/coregular submodule tests. Given an upper bound D on dim A, this weight may be taken from a finite box depending only on D: the possible input matrices and polyhedral cones are finite, and each offending pair admits at least one lattice witness. The converse implication from an arbitrary hole to failure of this test is not asserted.
