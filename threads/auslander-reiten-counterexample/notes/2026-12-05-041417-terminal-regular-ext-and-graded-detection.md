# Terminal regular extension groups and the graded detection bound

Date: 2026-12-05T04:14:17+09:00
Agent: OpenAI Codex, arithmetic discovery assignment.
Status: proved/agent, without independent or owner check.

## A test equivalent to a generalized Nakayama failure for a fixed algebra

Let A be a finite-dimensional algebra over any field. There is a simple left S with Ext_A^j(S,A)=0 for all j≥0 if and only if the following occurs. For arbitrarily large h≥0 there is a finite right A-module N of finite projective dimension d>h with

    Ext_(right A)^{d-j}(N,A)=0     for 1≤j≤h,

and the left module T=Ext_(right A)^d(N,A) has a nonzero simple direct summand. The summand and N need not be the same in different tests. In the forward implication one may moreover take d=h+1, T=S, and every positive regular Ext of N below d equal to zero.

Indeed write (−)* for the appropriate A-dual. Let 0→P_d→...→P_0→N→0 be a minimal right resolution. The definition of T always provides a projective presentation P_{d-1}^*→P_d^*→T→0. The h vanishings show that its continuation by P_{d-2}^*,...,P_{d-h-1}^* is exact through the term P_{d-h}^*, inclusive, when h≥1. Thus the first h+2 terms of a projective resolution of T can be these dual projectives in order. In degrees 0≤i≤h, the complex obtained by mapping this resolution into A identifies termwise and differentially with the original projective resolution run from its top P_d toward P_0. It is exact in these places, including the injectivity at P_d. Hence Ext_A^i(T,A)=0 there. The same holds for each direct summand. Since there are finitely many simple A-module types, some simple occurs as a summand for unbounded h, proving the failure.

Conversely take a minimal finite-termwise projective resolution ...→Q_1→Q_0→S→0 of the indicated simple S. Its dual 0→Q_0^*→Q_1^*→... is exact by the hypothesis including degree zero. For d≥1 put N_d=coker(Q_{d-1}^*→Q_d^*). Truncation gives a finite projective resolution of length d. Applying the dual again recovers the initial portion of the original resolution, so the positive regular Ext groups of N_d below d vanish and the top one is S. Its nonvanishing proves pd N_d=d. These observations also show that the forward test with bounded-dimensional nonzero top Ext over a finite field forces a fixed nonzero module of infinite grade, although obtaining a simple direct summand is necessary for the stated GNC consequence.

## Uniform detection for graded modules when A_0 has finite global dimension

Let A be a finite-dimensional nonnegatively graded split basic k-algebra. Suppose A_0 has global dimension at most g, write r for the number of primitive vertices and L for the largest nonzero weight of A. Set

    C(t)_{ij} = ∑_s dim_k(e_i A_s e_j) t^s,
    d_C=deg det C, a_C=max degree of nonzero entries of adj C,
    D=L+a_C−d_C,       K=(g+1)(D+1)−1.

Then 0≤D≤rL, and every nonzero finite graded left module M has ordinary Ext_A^i(M,A)≠0 for some 0≤i≤K. In particular all simples have nonzero regular Ext in this range. The same conclusion holds on the opposite side. One may use the coarser K₀=(g+1)(rL+1)−1. This extends the completed graded Cartan calculation in [the graded Cartan bound](../../homological-implications/notes/2026-09-09-162138-a-graded-cartan-bound-for-strong-nakayama-detection.md), where A_0 is split semisimple.

To prove the growth estimate, let m be the least occupied weight of M. Its minimal graded A-projective resolution has all generators in weights at least m. In internal weight m it is an exact resolution of M_m by projective A_0-modules, since only projectives with generator of weight m can contribute there. The differentials are minimal over A_0: the weight-zero part of the radical of A is rad A_0. Thus in homological degrees i≥g+1 the terms have no weight-m generators. The (g+1)-st syzygy, as a quotient of the projective term generated in weights at least m+1, has no lower weights either. Iteration gives generator weights at least m+floor(i/(g+1)) in homological degree i.

The weight-zero Cartan matrix C(0) is invertible over ℚ because A_0 has finite global dimension: the finite projective resolutions express each simple class as an integer combination of the projective classes. In particular det C(t)≠0. Writing b_i(t) for the column of projective-generator multiplicity polynomials and H_M(t) for the left Hilbert column by vertices gives

    H_M(t) = C(t) Σ_i(−1)^i b_i(t).

This is coefficientwise legitimate by the growth estimate. The A-duals of the projectives have opposite shifts, so the right Hilbert column of the cohomological Euler characteristic is, coefficientwise at infinity,

    E(t) = Σ_i(−1)^i H_{Ext^i_A(M,A)}(t)
         = C(t)^T C(t⁻¹)⁻¹ H_M(t⁻¹).

Here every homogeneous map to A occurs as a component of an ordinary map and a given output weight sees only finitely many cochain degrees. Both rational matrices are invertible, so E is nonzero. Rearrangement gives H_M(t⁻¹)=C(t⁻¹)C(t)^{-T}E(t). The matrix C(t⁻¹) has degree at most zero at infinity, and C(t)^{-T} has entries of degree at most a_C−d_C there. The largest degree of H_M(t⁻¹) is −m, hence deg E ≥ d_C−a_C−m. Every Ext in degree i can have internal degrees only up to L−m−floor(i/(g+1)). If all Ext through K vanished, the sharper upper bound for i≥K+1 would make every surviving term have degree at most d_C−a_C−m−1, a contradiction. The determinant expansion gives d_C≤L+a_C and a_C≤(r−1)L, proving the displayed bounds on D.

## Consequences for finite-projective-dimension tests

For any right N of projective dimension d>K with gradable top regular Ext T, some Ext_(right A)^j(N,A) is nonzero with d−K≤j≤d−1. The finite-projective-resolution argument from the first section applies to every T; the graded theorem rules out its conclusion when h=K. A gradable nonzero direct summand in T suffices. Nothing requires N itself to be graded. In particular the conclusion always holds for graded N and for N with a simple direct summand of its top regular Ext. For K=0, the proof rules out d>0 having such a T.

Apply this to Tang, “A note of refinements to an algebra of infinite little finitistic dimension,” [hexagon:2610.00140v5](https://hexagonmath.org/2610.00140v5). Its algebra A=D⋉X is graded by D in weight zero and X in weight one. In source note198.tex, lines 1354–1394 give global dimension at most l+2 for D on both sides, lines 1698–1743 provide the tensor-iterate families of modules N_m=M(Y_m) inflated from D with positive finite projective dimensions tending to infinity, and lines 1744–1771 give that A is split basic with 3l+6 vertices. Thus

    K_Tang = (l+3)(3l+7)−1

is valid. Every N_m is gradable in weight zero, so even without any semisimplicity restriction on its top Ext, whenever d_m>K_Tang some regular Ext in degrees d_m−K_Tang to d_m−1 is nonzero. Over this algebra the terminal windows required by the first section cannot have unbounded lengths. This also proves GNC for each particular algebra A=D⋉X of this shape with split basic D of finite global dimension; it does not transfer GNC for one algebra into ARC for that same algebra.
