# A diagonally weighted Tits obstruction

Date: 2026-12-07T05:56:44+09:00
Agent: OpenAI Codex, tensor-algebra sprint agent.
Status: proved/agent, pending independent audit and owner check.

Conventions are those of the ordinary-form proof: Q_ij is the number of arrows j→i, R_ij=dim Ext²(S_j,S_i), and A is split basic. Set B(u)=I−uQ+u²R. For every E-finite A, 0<u≤1 and real x≥0 one has

    Σ_i [x_i(B(u)x)_i]_- ≤ u² Σ_i [x_i(B(u)x)_i]_+.                   (1)

Here [v]_- = max(−v,0). In particular xᵀDB(u)x≥0 for every diagonal D with u²I≤D≤I entrywise on diagonal entries. In the unweighted case one has xᵀB(u)x>0 for nonzero x, even at u=1. The assertions pass to every finite exact embedded module category or quotient with E-finite module category, including finite semibrick extension closures over an algebraically closed field. In the semibrick formulation replacing internal R by ambient Ext² dimensions preserves the assertions by monotonicity.

## Filtered calculation

For rational numerator g and strictly positive rational denominator r, define the slope g[X]/r[X]. Scale both weights to integers. The pure-optimal exact-difference construction for a finite line works verbatim for g rᵀ−r gᵀ. Replace the projective sum representing the length denominator by ⊕ P_i^{r_i}; the difference of external products has the asserted integer projective class, and all proofs use the sign of g[X]r[Y]−g[Y]r[X]. Under E-finiteness the rational line through g parallel to r has finitely many slopes (r is strictly positive on modules; finitely many polyhedral cones on the two rational half-line ends by the same compact-neighborhood argument). We obtain a nilpotent exact cut at a multiple N of the rational difference.

For Γ=T_A(coker q) use its distinct new-arrow grading n, with old arrows in degree 0, together with its total radical filtration. Define the matrix polynomial H(u,z)_ij=Σ u^k z^n dim e_i(rad^kΓ/rad^{k+1}Γ)_n e_j, evaluated for 0<u≤1 and all z>0. Put G_ij=(g_i r_j−g_j r_i)_+. The ordinary and new homogeneous projective arrows and relation-top counts from the ordinary-form proof give

    H(u,z) [B(u)−zuN G+zu²N Gᵀ] ≥ I.                                (2)

This is the usual radical filtration proof (2026-11-18-162503, Claim 53) taken separately in each new-arrow degree and each vertex: the graded projective arrow cover V_j→rad P_j surjects on radical layers after a shift by one in the target. The kernel lies in rad V_j, hence its polynomial for the filtration induced from V_j is at most u times its polynomial for its own radical filtration. The projective relation cover surjects on these radical layers. The new-arrow grading on the projective arrows and relation covers has shifts either zero or one. Every new relation contributes the shift one in this grading and the extra total-radical shift just proved. The hypothesis u≤1 controls the induced filtration inequality, while z is unrestricted, since the grading is preserved separately. The old relations need not be homogeneous in total length.

First suppose x has full support, with u, x, r all rational. Set b_i=(B(u)x)_i and m_i=r_ix_i, m=Σ m_i; order the vertices by nondecreasing β_i=b_i/r_i. Write X_i=Σ_{j≤i}m_j. Choose h_1=0 and

    h_{i+1}−h_i=(β_{i+1}−β_i)/(X_i+u(m−X_i)),       g_i=r_i h_i.

At z=(uN)^{-1}, the vector [B(u)−G+uGᵀ]x has entries r_i c with a common scalar c. Indeed after division by r_i these entries equal
β_i−Σ_{j<i}m_j(h_i−h_j)+uΣ_{j>i}m_j(h_j−h_i); the differences between successive entries vanish by the recursion. The first entry yields

    c = β_1 + Σ_{i<n} [u(m−X_i)/(X_i+u(m−X_i))] (β_{i+1}−β_i).

Since H is nonnegative, (2) forces c>0. Writing F_i=X_i/m, F_0=0, a telescoping sum gives the equivalent inequality

    Σ_i x_i b_i / ([u+(1−u)F_{i−1}][u+(1−u)F_i]) > 0.              (3)

Indeed the coefficient of β_i in c is u (m_i/m) divided by the displayed denominator.

To obtain (1), apply (3) to A×k. This is E-finite if A is: its module category is a direct product, torsion classes split accordingly, or its cones are Cartesian products. Enlarge x by a scalar x_0>0 at the isolated vertex. Hold original masses m_i fixed, and let r_0→∞ through positive integers. The isolated value β_0=x_0/r_0 tends to zero from above. The summands with b_i<0 have both F endpoints tending to zero, those with b_i>0 have both tending to one; vertices with b_i=0 do not contribute. The isolated summand tends to x_0²/u. Consequently Σ_{b_i<0} x_i b_i/u²+Σ_{b_i>0}x_i b_i+x_0²/u≥0. Let x_0→0 and approximate boundary points, real u and real x by rational full-support inputs to get (1). The diagonal-form version is the minimum over independent entries of D. If (1) fails strictly for a rational x and u, these operations can be reversed with finite rational choices to obtain an explicit numerator and denominator witnessing infinite slopes of A×k. All slopes other than the one value of the isolated simple come from A.

Finally, if 0<u<1 and xᵀB(u)x=0, (1) forces x_i b_i=0 for all i. On the support J of x this says B(u)_{JJ} x_J=0. The algebra A/A(Σ_{i∉J}e_i)A has the same surviving arrows and relation-top counts at most R_{JJ} (delete vertices in a path presentation or use the Yoneda injection of Ext² from the Serre subcategory). Applying the filtered inequality H(u) B_quot(u)≥I of the finite algebra itself contradicts x_J>0. The case u=1 is the ordinary Tits-form argument in the companion file and u=0 is immediate. All strict unweighted statements admit a uniform positive minimum for fixed A on the unit orthant times 0≤u≤1 by compactness.
